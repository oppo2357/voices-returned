from build import books, art, root, E, label
from playwright.sync_api import sync_playwright
import sys
with sync_playwright() as p:
    browser=p.chromium.launch(channel='msedge' if sys.platform=='win32' else None)
    page=browser.new_page(viewport={'width':1200,'height':630})
    for i,b in enumerate([None]+books):
        title=E(b['title']) if b else 'A new life for old books.'
        caption=label(b)+' · '+E(b['lang']) if b else 'Free audiobooks · Volunteer voices'
        page.set_content(f"""<!doctype html><meta charset="utf-8"><style>
        body{{margin:44px 62px;color:#172e30;background:#faf5e7;font:700 26px monospace}}
        header{{font:bold italic 60px Georgia,serif;padding-bottom:18px;border-bottom:5px double}}
        main{{display:flex;align-items:center;gap:20px;height:380px}}
        div{{width:596px}}svg{{width:460px}}h1{{font:80px/1.02 Georgia,serif;letter-spacing:-.04em;margin:0;overflow-wrap:anywhere}}
        footer{{border-top:2px solid;padding-top:20px;display:flex;justify-content:space-between}}
        span{{color:#ad361b}}</style><header>Voices Returned</header><main><div><h1>{title}</h1></div>{art(max(i-1,0))}</main><footer>{caption}<span>poidh / Base #1627</span></footer>""")
        page.evaluate("()=>{let h=document.querySelector('h1'),s=80;while(h.offsetHeight>355&&s>20)h.style.fontSize=(--s)+'px'}")
        page.screenshot(path=str(root/((b['id'] if b else 'cover')+'.png')))
    browser.close()
