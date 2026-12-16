#!/usr/bin/env python3
"""build-album-page.py <tracks.json> <album.json> [<suno-songs.json>]: writes site/album/index.html.

tracks.json: output of `soundcloud-session.py get '/me/tracks?limit=200'`.
album.json:  output of `soundcloud-session.py get /playlists/2337114186`.
suno-songs.json (optional): https://suno.platform.sovereignweb.site/data/songs.json, for song page links.
Each episode's songs are listed in EPISODES below, in running order; add a line when a new episode goes up.
Lyrics are taken from the "Lyrics" part of each SoundCloud description, so the page and SoundCloud agree.
"""
import html, json, re, sys, unicodedata

EPISODES = {
    1: ["Sixteen Hundred, Samba", "Out by the Fourth", "One Song, One Download", "The Shout Is No Guarantee", "Midnight, Nothing Trashed"],
    2: ["A Man at Last", "Not Chicago", "Twenty Back In", "The Band Gets to the End", "Sixty Untouched"],
    3: ["Cut Off Before the", "End It with a Shout", "Ten Thousand", "Five for the Radio", "Four Questions Waiting"],
    4: ["Remove Twenty, Add Twenty", "The Wrong Take", "Zero Out of Five", "Eight Songs in the Bin", "Waiting on Your Word"],
    5: ["Nasal, Strident, Monotone", "Cite the Memo by Its Id", "Ten Credits Gone", "Too Sensual for the Show", "Twenty Downloads, Fifteen Left"],
    6: ["Heave Away at Forty-Seven", "Two Hundred and Two", "The Tie Rule", "Zero Plays", "Speech Ain't Free"],
    7: ["Two Takes", "The Hand-Over Patter", "Take B", "No Delete Button", "Lament for a Missing Heading"],
    8: ["Thirty-Four in the Sack", "Keep the Liked Ones", "Tell Us Which Ones", "Two More to Go", "Episode Eight"],
    9: ["One for Nine", "Two for Nine", "Three for Nine", "Ninety-Six in the Cupboard", "Eighteen Under"],
    10: ["One for Ten", "Two for Ten", "Three for Ten", "Four for Ten", "Episode Ten"],
    11: ["The Five-Hour Nap", "Five Minutes at Gmail", "Colder Than London", "Every Person Brings a Conductor", "A, B, P (The Policy Says)"],
    12: ["Jingle Bells (Portuguese Guitar and Bossa)", "Silent Night (Fado Guitar)", "Natal de Elvas (Guitarra Portuguesa)", "Pastorinhos do Deserto (Guitarra Portuguesa)", "Charola do Ano Bom"],
    13: ["The Bandeja (Padel Lesson 1)", "The Lob (Padel Lesson 2)", "Off the Back Wall (Padel Lesson 3)", "The Serve (Padel Lesson 4)", "The Volley (Padel Lesson 5)"],
    14: ["O Menino da Cartolinha (Miranda do Douro)", "Pedra sobre Pedra (Mértola, cante alentejano)", "O Rio do Esquecimento (Ponte de Lima)", "O Cerco de Monsanto (Monsanto, adufeiras)", "Os Baleeiros do Pico (Lajes do Pico, Açores)"],
    15: ["A Fonte das Lágrimas (Coimbra, fado de Coimbra)", "Machim e Ana (Machico, Madeira)", "O Bom Sucesso (Olhão, corridinho)", "Alfama de Pedra", "Os Marcos do Douro"],
}
SUNO = 'https://suno.platform.sovereignweb.site/songs/'
e = lambda s: html.escape(s or '', quote=True)
url = lambda t: (t.get('permalink_url') or '').split('?')[0]
slugify = lambda s: re.sub(r'[^a-z0-9]+', '-', unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower()).strip('-')

tracks = {t['title']: t for t in json.load(open(sys.argv[1]))}
album = json.load(open(sys.argv[2]))
suno = {}
if len(sys.argv) > 3:
    for s in json.load(open(sys.argv[3]))['songs']:
        for v in json.dumps(s).split('"'):
            if re.fullmatch(r'[0-9a-f]{8}-[0-9a-f-]{27}', v): suno[v] = s['slug']

def parts(desc):
    """Split a description into (summary, about, lyrics), the order the descriptions are written in."""
    head, _, lyr = (desc or '').partition('\n\nLyrics\n\n')
    head, _, about = head.partition('\n\nAbout the song\n')
    about = about.split('\n\nSong page:')[0]
    head = head.split('\n\nSong page:')[0]
    return head.strip(), about.strip(), lyr.strip()

def song(n, i, title):
    t = tracks.get(title)
    if not t: return f'<li><strong>{e(title)}</strong> (not found on SoundCloud)</li>'
    summary, about, lyr = parts(t.get('description'))
    sid = re.search(r'Suno song ([0-9a-f-]{36})', summary)
    summary = re.sub(r'\s*Suno song [0-9a-f-]{36}\.?', '', summary)
    links = [f'<a href="{e(url(t))}">Listen on SoundCloud</a>']
    if sid and sid.group(1) in suno: links.append(f'<a href="{SUNO}{suno[sid.group(1)]}/">Song page</a>')
    out = [f'<li class="song" id="{slugify(title)}"><h3>{i}. {e(title)}</h3>',
           f'<p class="meta">{e(t.get("genre") or "")} · {round(t["duration"] / 60000, 1)} min</p>',
           f'<p>{e(about or summary)}</p>']
    if about: out.append(f'<p class="small">{e(summary)}</p>')
    out.append('<p class="links">' + ' · '.join(links) + '</p>')
    if lyr: out.append(f'<details><summary>Lyrics</summary><pre>{e(lyr)}</pre></details>')
    return '\n'.join(out) + '</li>'

body = []
for t in album['tracks']:
    m = re.match(r'Fresh From the Blocks, episode (\d+)(?::\s*(.*))?', t['title'])
    if not m: continue
    n = int(m.group(1)); theme = m.group(2) or ''
    body.append(f'<section class="episode" id="episode-{n}"><h2>Episode {n}: {e(theme)}</h2>')
    body.append(f'<p class="meta">{round(t["duration"] / 60000)} min · <a href="{e(url(t))}">Listen to the whole episode</a></p>')
    songs = EPISODES.get(n, [])
    body.append('<ol class="songs">' + '\n'.join(song(n, i, s) for i, s in enumerate(songs, 1)) + '</ol></section>' if songs
                else '<p>Song list to come.</p></section>')
toc = ' · '.join(f'<a href="#episode-{n}">{n}</a>' for n in sorted(EPISODES))

DESC = 'Fresh From the Blocks, episode by episode: every song with its style, what it is about, its lyrics and where to listen.'
page = open(__file__.rsplit('/', 1)[0] + '/album-page.template.html').read()
page = page.replace('{{DESC}}', DESC).replace('{{ALBUM}}', e(url(album))).replace('{{TOC}}', toc).replace('{{BODY}}', '\n'.join(body))
open('site/album/index.html', 'w').write(page)
print('site/album/index.html', len(page))
