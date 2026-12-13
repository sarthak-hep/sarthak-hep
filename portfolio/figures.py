"""Draw the wordmark and the co-author graph as portable SVGs."""
from collections import Counter
from itertools import combinations
from math import cos, sin, pi
from html import escape

# Name, wide and narrow label positions, side of node on which to place label.
PEOPLE = {
    "ananthanarayan": ("B. Ananthanarayan", (306, 48), (155, 36), -1),
    "bera": ("Souvik Bera", (548, 51), (232, 62), 1),
    "chakrabarty": ("Subhasish Chakrabarty", (609, 227), (243, 226), 1),
    "das": ("Souradeep Das", (215, 161), (118, 136), -1),
    "lahiri": ("Amitabha Lahiri", (324, 268), (132, 261), -1),
    "sheikh": ("Suhas Sheikh", (488, 292), (210, 301), 1),
    "krishnan": ("Chethan Krishnan", (718, 137), (265, 137), 1),
    "talukdar": ("Sarthak Talukdar", (449, 153), (184, 166), 0)
}
ME = "talukdar"
PINE, BERRY, BRANCH = "#27363F", "#6B212C", "#685652"
SNOW, MIST, SILVER = "#DCE0E8", "#8EA1AE", "#BEB3AC"
SANS = "Arial, Helvetica, DejaVu Sans, sans-serif"
SERIF = "Georgia, Times New Roman, DejaVu Serif, serif"

def contour():
    # Project a family of rotated ellipses into the plane.
    return "".join(
        f'<ellipse cx="0" cy="0" rx="125" ry="57" transform="rotate({i*5-48}) translate({i*1.5-13} 0)" '
        f'stroke="{BERRY if i in (2,3,4) else PINE}" stroke-width="{1.65 if 2<=i<=4 else 1.05}"/>'
        for i in range(20)
    )

def masthead():
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 172" width="1080" height="172" role="img" aria-labelledby="name">
<title id="name">Sarthak Talukdar · Conformal field theory, holography and AI for science</title>
<rect width="1080" height="172" fill="{SNOW}"/>
<g transform="translate(879 75) skewX(-21) scale(1.27 .75)" fill="none">{contour()}</g>
<text x="43" y="90" font-family="{SERIF}" font-size="65" fill="{PINE}" letter-spacing="-1.3">Sarthak Talukdar</text>
<text x="46" y="132" font-family="{SANS}" font-size="21" letter-spacing=".5" fill="{BERRY}">Conformal field theory  ·  Holography  ·  AI for science</text>
</svg>
'''

def graph(works, narrow=False, static=False):
    w,h = (360,340) if narrow else (960,340)
    counts = Counter(a for work in works for a in work['authors'])
    pairs = Counter(pair for work in works for pair in combinations(sorted(work['authors']),2))
    if set(PEOPLE) != set(counts):
        raise ValueError("Set an explicit position for each author in PEOPLE.")
    places = {a:p[2 if narrow else 1] for a,p in PEOPLE.items()}
    out=[f'<svg xmlns="http://www.w3.org/2000/svg" class="graph {"narrow" if narrow else "wide"}" '
         f'width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="{"img" if static else "group"}" aria-label="Sarthak Talukdar and {len(counts)-1} co-authors">',
         '<title>Co-authorship across the works listed below</title>',
         '<desc>Lines connect authors of the same work. Larger filled circles indicate two joint works, smaller open circles one. ST is Sarthak Talukdar.</desc>',
         f'<rect width="{w}" height="{h}" fill="{SNOW}"/>']
    for (a,b),n in sorted(pairs.items(),key=lambda item:item[1]):
        (x,y),(u,v)=places[a],places[b]
        out.append(f'<line data-pair="{a} {b}" x1="{x}" y1="{y}" x2="{u}" y2="{v}" stroke="{PINE if n>1 else BRANCH}" stroke-width="{1.9 if n>1 else 1.1}" stroke-opacity="{.58 if n>1 else .39}"/>')
    for a,(name,_,__,side) in PEOPLE.items():
        x,y=places[a]
        r= (19 if narrow else 25) if not side else ((10 if narrow else 14) if counts[a]>1 else (7 if narrow else 10))
        desc="Show all works" if not side else f"{name}, {counts[a]} joint work"+("s" if counts[a]!=1 else "")
        attrs='' if static else f' role="button" tabindex="0" aria-label="{desc}" aria-pressed="false"'
        out.append(f'<g class="person" data-person="{a}" transform="translate({x} {y})"{attrs}>')
        out.append(f'<circle class="halo" r="{r+6}" stroke="{BERRY}" fill="none" stroke-width="1.8" opacity="{.62 if not side else 0}"/>')
        out.append(f'<circle r="{max(r+3,21)}" fill="#DCE0E8" fill-opacity="0" pointer-events="all"/>')
        if not side:
            out.append(f'<circle r="{r}" fill="{BERRY}"/><text y="6" text-anchor="middle" font-family="{SERIF}" font-size="{17 if narrow else 21}" fill="#FFFFFF">ST</text>')
        else:
            out.append(f'<circle class="dot" r="{r}" fill="{PINE if counts[a]>1 else SNOW}" stroke="{PINE if counts[a]>1 else BRANCH}" stroke-width="2.3"/>')
            label=name.split(" ",1) if narrow else [name]
            tx=(r+(7 if narrow else 12))*side
            out.append(f'<text class="author" font-family="{SANS}" font-size="{13 if narrow else 19}" fill="{PINE}" text-anchor="{"start" if side>0 else "end"}">')
            for i,part in enumerate(label):
                out.append(f'<tspan x="{tx}" y="{(i*16-3) if narrow else 6}">{escape(part)}</tspan>')
            out.append('</text>')
        out.append('</g>')
    out.append('</svg>')
    return '\n'.join(out)+'\n'
