"""Build the public GitHub views and the self-contained Pages document."""
from pathlib import Path
import argparse
import json
import re
import subprocess
from html import escape
from itertools import groupby
from urllib.parse import quote
from figures import PEOPLE, ME, graph, masthead, contour

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
DOCS = ROOT / 'docs'
GH = "https://github.com/sarthak-hep"
MAIN = GH + "/sarthak-hep/blob/main/docs/"
RAW = "https://raw.githubusercontent.com/sarthak-hep/sarthak-hep/main/docs/"
PHD = GH + "/PhD-Upgrade/"
INDEX = MAIN + "publications.md"
WORKS = sorted(json.loads((HERE / 'works.json').read_text()), key=lambda w: -w['year'])
assert len({w['id'] for w in WORKS}) == len(WORKS)
assert all(ME in w['authors'] and len(w['authors'])==len(set(w['authors'])) for w in WORKS)
def name(a):
    return PEOPLE[a][0]

def join_names(words):
    return ', '.join(words[:-1])+' and '+words[-1] if len(words)>1 else words[0]

def resources(w):
    links={}
    if 'doi' in w:
        links['DOI']='https://doi.org/'+quote(w['doi'])
    if 'arxiv' in w:
        links['arXiv:'+w['arxiv']]='https://arxiv.org/abs/'+w['arxiv']
    if 'notebooks' in w:
        links['Companion notebooks']=w['notebooks']
    if 'url' in w:
        links['Read article']=w['url']
    return links

def years():
    return [(y,list(ws)) for y,ws in groupby(WORKS,key=lambda w:w['year'])]

def picture(alt,large,small=None):
    narrow=f'<source media="(max-width: 620px)" srcset="{RAW}{small}.svg">' if small else ''
    return f'<picture>{narrow}<img src="{RAW}{large}.svg" alt="{alt}" width="100%"></picture>'

def native(page_url):
    single=picture(f"Sarthak Talukdar and {len(PEOPLE)-1} co-authors. See the author index for all names and titles.",'network','network-mobile')
    graphic=f'<a href="{page_url+"#collaborations" if page_url else INDEX+"#co-author-index"}">{single}</a>'
    site=f'[Interactive author map]({page_url}#collaborations)' if page_url else f'[Download the interactive page (HTML)]({GH}/sarthak-hep/raw/refs/heads/main/docs/index.html)'
    intro=f'{graphic}\n\nST is Sarthak Talukdar. Lines connect authors who share a publication. A filled circle marks two works with me and an open circle marks one.'
    links=f'[Co-author index]({INDEX}#co-author-index) · {site}'
    listed=[]
    legacy={'Book preprint':'preprints','Journal article':'journal-articles','Expository article':'expository-articles'}
    for year,group in years():
        if group[0]['kind'] in legacy:
            listed.append('<a name="'+legacy.pop(group[0]['kind'])+'"></a>\n')
        listed.append('### '+str(year)+'\n')
        for w in group:
            lead=next(iter(resources(w).values()))
            authors=join_names(['**'+name(a)+'**' if a==ME else name(a) for a in w['authors']])
            venue=f"*{w['journal']}* **{w['issue'].split(',')[0]}**, {w['issue'].split(', ')[1]} ({year})" if 'doi' in w else (f"*{w['journal']}*, {w['issue']}" if 'journal' in w else f"{w['kind']} ({year})")
            line=' · '.join([venue]+[f'[{k}]({v})' for k,v in resources(w).items() if k not in ['Read article']])
            listed.append(f"**[{w['title']}]({lead})**<br>\n{authors}<br>\n{line}\n")
    listing='\n'.join(listed).rstrip()+'\n'
    directory=['| Co-author | Joint works |','| :-- | :-- |']
    for a in sorted(set(PEOPLE)-{ME}):
        refs=' · '.join(f'[{w["short"]} ({w["year"]})](#{w["year"]})' for w in WORKS if a in w['authors'])
        label=f'[{name(a)}]({page_url}#author-{a})' if page_url else name(a)
        directory.append(f'| {label} | {refs} |')
    header=f'# Publications and collaborations\n\n[Sarthak Talukdar]({GH}) · [Research portfolio]({PHD}blob/main/PORTFOLIO.md) · [INSPIRE](https://inspirehep.net/authors/2750926) · [Google Scholar](https://scholar.google.com/citations?user=TLcUncMAAAAJ&hl=en)\n\n'
    (DOCS/'publications.md').write_text(header+site+' · [All works by year](#all-publications-and-preprints)\n\n'+intro+'\n\n## Co-author index\n\n'+'\n'.join(directory)+'\n\n## All publications and preprints\n\n'+listing)
    return '## All publications and preprints\n\n'+links+'\n\n'+intro+'\n\n'+listing

def update(path,block,page_url):
    present=path.read_text()
    top=present.split('## All publications and preprints\n')[0]
    if not top or top==present:
        raise ValueError("Missing bibliography in "+str(path))
    mast=picture("Sarthak Talukdar · Conformal field theory, holography and AI for science",'masthead')
    top=top.replace('# Sarthak Talukdar\n',f'<a name="sarthak-talukdar"></a>\n\n# {mast}\n')
    nav=f'[Publications]({page_url or "#all-publications-and-preprints"})'
    mast_link=f'<a href="{page_url}#research">{mast}</a>' if page_url else mast
    top=re.sub(r'(?m)^# (?:<a href="[^"]+">)?'+re.escape(mast)+r'(?:</a>)?$','# '+mast_link,top)
    target=(page_url+'#collaborations') if page_url else INDEX
    top=re.sub(r'\[Publications\]\([^)]+\)(?: · \[Collaborations\]\([^)]+\))?',nav+f' · [Collaborations]({target})',top,count=1)
    path.write_text(top.rstrip()+'\n\n'+block)

def web_list():
    out=[]
    for year,group in years():
        out.append(f'<section class="year"><h3>{year}</h3><div>')
        for w in group:
            links=resources(w)
            title=escape(w['title'])
            out.append(f'<article id="{w["id"]}" data-by="{" ".join(w["authors"])}"><h4><a href="{next(iter(links.values()))}">{title}</a></h4>')
            authors=join_names([f'<strong>{name(a)}</strong>' if a==ME else f'<a class="by" href="#author-{a}" data-author="{a}">{name(a)}</a>' for a in w['authors']])
            out.append(f'<p class="authors">{authors}</p>')
            venue=(f'<cite>{escape(w["journal"])}</cite> {w["issue"]}' if 'journal' in w else w['kind'])
            out.append(f'<p class="venue">{venue}</p>')
            out.append('<p class="resources">'+' '.join(f'<a href="{v}">{k}</a>' for k,v in links.items())+'</p></article>')
        out.append('</div></section>')
    return '\n'.join(out)

def research(phd,group):
    # Reuse the long-form portfolio. Preserve TeX as semantic MathML.
    src=(phd/'PORTFOLIO.md').read_text().split('## All publications and preprints\n')[0]
    body=src[src.index('I work on supersymmetric defects'):]
    # Basic indices stay readable in older browsers without a MathML renderer.
    body=body.replace(r'$\gamma_{2,4}$','<i>γ</i><sub>2,4</sub>').replace(r'$2\times10^{-37}$','2 × 10<sup>−37</sup>').replace('$(2,0)$','(2,0)')
    html=subprocess.run(['pandoc','--from=gfm+tex_math_dollars','--to=html5','--mathml','--wrap=none'],
                        input=body,capture_output=True,text=True,check=True).stdout
    def link(m):
        path=m[1]
        action='tree' if path.split('#')[0].endswith('/') else 'blob'
        return f'href="{PHD}{action}/main/{path}"'
    html=re.sub(r'href="(?!https?://|#)([^"]+)"',link,html)
    files={'hopf.svg': DOCS/'hopf.svg','triangle.svg':group/'docs/triangle.svg',
           'channels.svg':phd/'docs/channels.svg','gain.svg':phd/'verification/selection/gain.svg'}
    def figure(m):
        key=m[1].rsplit('/',1)[-1]
        data=files[key].read_text().strip()
        for ident in re.findall(r'\bid="([^"]+)"',data):
            data=re.sub(r'(?<![\w-])'+re.escape(ident)+r'(?![\w-])(?=[ "\)])',key[:-4]+'-'+ident,data)
        return data
    html = re.sub(r'<p>(?=(?:<a [^>]*>)?<img )', '<p class="figure">',html)
    return re.sub(r'<img src="([^"]+)"[^>]*>',figure,html)

def build(phd,group,url):
    (DOCS/'masthead.svg').write_text(masthead())
    (DOCS/'network.svg').write_text(graph(WORKS,static=True))
    (DOCS/'network-mobile.svg').write_text(graph(WORKS,narrow=True,static=True))
    block=native(url)
    texts={'SCRIPT':(HERE/'network.js').read_text(),'MARK':contour(),'DESKTOP':graph(WORKS),'MOBILE':graph(WORKS,True),
           'WORKS':web_list(),'RESEARCH':research(phd,group),
           'AUTHORS':'\n'.join(f'<option value="{a}">{name(a)}</option>' for a in sorted(set(PEOPLE)-{ME})),
           'COUNT':str(len(WORKS)), 'PEOPLE':str(len(PEOPLE)-1)}
    output=(HERE/'page.html').read_text()
    for token,data in texts.items():
        output=output.replace('{{'+token+'}}',data)
    assert '{{' not in output
    (DOCS/'index.html').write_text(output)
    update(ROOT/'README.md',block,url)
    update(phd/'PORTFOLIO.md',block,url)

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--phd',type=Path,default=ROOT.parent/'PhD-Upgrade')
    parser.add_argument('--group',type=Path,default=ROOT.parent/'Group-Theory-by-Mathematica-')
    parser.add_argument('--url',default='https://sarthak-hep.github.io/sarthak-hep/',help='Base URL of a live Pages deployment, with trailing slash')
    args=parser.parse_args()
    build(args.phd,args.group,args.url)
