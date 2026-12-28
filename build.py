from pathlib import Path
import json,math,html,datetime
E=html.escape
root=Path('docs');root.mkdir(exist_ok=True)
base='https://oppo2357.github.io/voices-returned/'
books=json.loads(Path('books.json').read_text(encoding='utf8'))
def art(i):
    c=['#db4628','#006962','#315a99','#994371'][i%4]
    waves=''.join(f'<path d="M{x} 142v-{int(9+86*math.sin((x-101)/190*math.pi)**2*(.52+.48*math.cos(1.6*x+i)))}" />' for x in range(106,300,8))
    pages=''.join(f'<path d="M200 232 Q150 {160-j} 43 {185-j} L43 {171-j} Q130 {138-j} 200 202Z" fill="#fff8df" stroke="#172e30" stroke-width="2.4"/>' for j in range(0,50,10))
    return f"""<svg viewBox="0 0 400 263" aria-hidden="true"><circle cx="200" cy="134" r="111" fill="{c}"/><g fill="none" stroke="#fff8df" stroke-linecap="round" stroke-width="4">{waves}</g><g fill="#172e30"><path d="M200 231Q89 168 24 198L24 210Q125 188 200 248Q275 188 376 210L376 198Q311 168 200 231"/><path d="M54 39l4 20 17 5-17 5-4 20-4-20-17-5 17-5zm285 45 3 14 13 4-13 4-3 14-3-14-13-4 13-4z"/></g>{pages}<g transform="translate(400 0) scale(-1 1)">{pages}</g></svg>"""
def duration(b):
    h,m,s=map(int,b['runtime'].split(':'))
    return ' '.join(f'{v}{u}' for v,u in zip((h,m,s),'hms') if v)
def story(b):
    names=[E(n) for n in b['voices']]
    credit=(' and '.join(names) if len(names)<3 else ', '.join(names[:-1])+' and '+names[-1])
    if b['count']>3:credit+=' with fellow volunteers'
    note='A Parisian returns to the countryside in search of a first love. ' if b['id']=='de0972b0a566' else ''
    return note+E(b['author'])+' · Read by '+credit+'.'
def label(b):
    return datetime.date.fromisoformat(b['date'][:10]).strftime('%d %b %Y')
def row(b,i):
    return f"""<a class="row" data-lang="{E(b['lang'])}" data-team="{int(b['count']>1)}" href="{b['id']}.html"><span class="num">{i+1:02}</span><div><small>{label(b)} · {E(b['lang'])} · {duration(b)}</small><h3>{E(b['title'])}</h3><p>{story(b)}</p></div><span class="arrow">↗</span></a>"""
def render(b,i,home=False):
    file='index.html' if home else b['id']+'.html'
    title='Voices Returned' if home else E(b['title'])+' — Voices Returned'
    desc='Good news from the people turning books into free audiobooks.' if home else story(b)
    feed=''
    if home:
        options=''.join(f'<option>{E(x)}</option>' for x in sorted({x['lang'] for x in books[1:]}))
        feed=f"""<section id="shelf"><div class="bar"><h2>More free audiobooks</h2><select aria-label="Language"><option value="">All languages</option>{options}</select><label><input type="checkbox"> Group reads</label></div><output aria-live="polite"></output>{''.join(row(x,j) for j,x in enumerate(books[1:]))}</section>
<script>const s=document.querySelector('select'),c=document.querySelector('input'),o=document.querySelector('output');function filter(){{let n=0;for(const a of document.querySelectorAll('.row')){{a.hidden=!!((s.value&&a.dataset.lang!==s.value)||(c.checked&&a.dataset.team==='0'));if(!a.hidden)n++}}o.textContent=n===1?'1 other release shown':n?n+' other releases shown':'No other releases match. Try another language.'}}s.onchange=c.onchange=filter;filter()</script>"""
    action=f'<a class="cta" href="{E(b["url"])}">Listen at LibriVox ↗</a>'
    second=f'<a href="{b["id"]}.html">Reading notes →</a>' if home else '<a href="index.html#shelf">All releases →</a>'
    (root/file).write_text(f"""<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title}</title><meta name="description" content="{desc}"><meta property="og:title" content="{title}"><meta property="og:type" content="article"><meta property="og:url" content="{base+file}"><meta property="og:description" content="{desc}"><meta property="og:image" content="{base}{'cover' if home else b['id']}.png"><meta name="twitter:card" content="summary_large_image"><link rel="stylesheet" href="press.css">
<body><header><a class="mast" href="index.html">Voices Returned</a><a href="#about">How it works</a></header><main><aside>Volunteers give their time. The world gets a free library. &nbsp; <a href="https://librivox.org/pages/volunteer-for-librivox/">Join a recording ↗</a></aside><div class="lead"><div><small>{'New free audiobook' if home else 'Free audiobook'} · {label(b)}</small><h1>{E(b['title'])}</h1><p>{story(b)}</p><div class="actions">{action}{second}</div></div><figure>{art(i)}<figcaption>{E(b['lang'])} &nbsp; / &nbsp; {duration(b)}</figcaption></figure></div>{feed}
<section id="about"><h2>Behind every recording</h2><p>Volunteers read, proof-listen and assemble books for the free LibriVox library. This independent bulletin checks the <a href="https://librivox.org/rss/latest_releases">new releases feed</a> twice daily. Each item needs a dated release, reader credit, language and running time on the original catalog page. Dates are UTC. We report the work of recording, not the views in the books.</p><p><a href="https://librivox.org/pages/thank-a-reader/">Thank a reader ↗</a> &nbsp; <a href="https://librivox.org/pages/volunteer-for-librivox/">Volunteer ↗</a></p></section></main><footer><a href="https://poidh.xyz/base/bounty/1627">poidh · Base #1627</a><a href="https://github.com/oppo2357/voices-returned">Source & corrections ↗</a></footer></body></html>""",encoding='utf8')
render(books[0],0,True)
for i,b in enumerate(books):render(b,i)
