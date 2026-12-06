from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit

dist=Path(__file__).resolve().parent/'dist'
pages=list(dist.rglob('*.html'))
assert len(pages)==11

class Check(HTMLParser):
    def handle_starttag(self, tag, attrs):
        a=dict(attrs)
        for key in ('src','href'):
            url=urlsplit(a.get(key) or '')
            if url.scheme or url.netloc or not url.path: continue
            assert (self.page.parent/url.path).is_file(), (self.page,url.path)
            if url.path.endswith('.pdf'):
                assert self.page.name=='about.html'
                self.resume=True
        if tag=='h1': self.headings+=1

for page in pages:
    checker=Check()
    checker.page=page
    checker.headings=0
    checker.resume=False
    checker.feed(page.read_text())
    assert checker.headings==1
    assert checker.resume == (page.name=='about.html')
assert len(list((dist/'projects').glob('*.html')))==7
print('Verified 11 documents, local links and assets, project routes, and résumé placement.')
