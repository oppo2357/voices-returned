import html, re, json, urllib.request as web, xml.etree.ElementTree as ET
from pathlib import Path
from datetime import datetime,timezone
from email.utils import parsedate_to_datetime
from hashlib import sha256
from time import sleep

def read(url):
    req=web.Request(url,headers={'User-Agent':'VoicesReturned/1.0 (+https://github.com/oppo2357/voices-returned)'})
    with web.urlopen(req,timeout=18) as r:
        if not r.url.startswith('https://librivox.org/'): raise ValueError('Unexpected source')
        return r.read(1500000).decode()
def clean(s):
    return ' '.join(html.unescape(re.sub('<[^>]*>', ' ', s)).split())
def parse(url,date):
    page=read(url)
    def match(pattern):
        return re.search(pattern,page,re.S|re.I).group(1)
    title=clean(match(r'<h1>(.*?)</h1>'))
    authors=re.findall(r'<a [^>]*>([^<]+)',match(r'<p class="book-page-author">(.*?)</p>').split('<br')[0])
    author=', '.join(clean(a) for a in authors[:2])
    lang=clean(match(r'Language:</span>(.*?)</p>'))
    runtime=clean(match(r'Running Time:</dt>\s*<dd>(.*?)</dd>'))
    names=list(dict.fromkeys(clean(x) for x in re.findall(r'<td>\s*<a href="https://librivox.org/reader/\d+/?">([^<]+)</a>',page)))
    h,m,s=map(int,runtime.split(':'))
    if not (names and 0<len(title)<210 and 0<len(lang)<44 and 0<h*3600+m*60+s<604800 and 0<=m<60 and 0<=s<60): raise ValueError('Incomplete record')
    return dict(id=sha256(url.encode()).hexdigest()[:12],url=url,date=date,title=title,author=author,lang=lang,runtime=runtime,voices=names[:3],count=len(names))
if __name__=='__main__':
    cache=Path('books.json')
    rows=json.loads(cache.read_text(encoding='utf8')) if cache.exists() else []
    known={i['url'] for i in rows}
    feed=ET.fromstring(read('https://librivox.org/rss/latest_releases'))
    for item in feed.findall('./channel/item')[:10]:
        url=item.findtext('link','').strip()
        if url in known or not re.fullmatch(r'https://librivox\.org/[a-zA-Z0-9_%-]+/?',url):continue
        try:
            sleep(.6)
            date=parsedate_to_datetime(item.findtext('pubDate')).astimezone(timezone.utc)
            if date>datetime.now(timezone.utc):continue
            row=parse(url,date.isoformat())
            rows.append(row);known.add(url)
            print(row['lang'],row['runtime'],row['title'][:28])
        except Exception as e: print(type(e).__name__,url[:85])
    if not rows: raise RuntimeError('No verified records')
    cache.write_text(json.dumps(sorted(rows,key=lambda b:b['date'],reverse=True)[:60],indent=2,ensure_ascii=False)+'\n',encoding='utf8')
