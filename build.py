#!/usr/bin/env python3
"""Debug Digital Centre (Pvt) Ltd site builder. Run `python build.py` to regenerate every page
from assets/data/products.json + categories.json (edit those, then rebuild)."""
import os, re, json, csv, html, sys, shutil
ROOT = os.path.dirname(os.path.abspath(__file__)); os.chdir(ROOT)
SITE = "https://www.example.com"  # <-- change to your real domain before launch
SEED = '''
#eco-solvent-printers|Eco Solvent Printers|Printer|
GZ Thunderjet AQ1802S - 6 Feet - Single Head
GZ Thunderjet AQ1802S - 6 Feet - Double Head
ARMYJET AJ-1802iE - 6 Feet - Single Head
ARMYJET AJ-1801iE - 6 Feet - TX800 - Single Head Carriage Without Print Head
GZ Thunderjet AQ3204S - 10 Feet - Single Head
GZ Thunderjet AQ3204S - 10 Feet - Double Head
ARMYJET AJ-3204iE - 10 Feet - Single Head
GZ Thunderjet AQ3202S - 10 Feet - Single Head
GZ Thunderjet AQ3202S - 10 Feet - Double Head
#sublimation-printers|Sublimation Printers|Printer|
Apsaras G2 - Single Head
Apsaras G2 - Double Heads
Apsaras G2 - Single Head With NeoStamper
Apsaras G2 - Double Heads with Fluorescent
Apsaras G4L - Four Heads (Entry Level)
Apsaras G4 - Four Heads
Apsaras G4 - Two Heads
Apsaras G4P - Four Heads
Apsaras G4 With Fluorescent Colours - C,M,Y,K + LcLmFyFm (4 Heads)
Apsaras G5 With 8 Heads
#uv-printers-rtr|UV Printers RTR|Printer|
GZM32KM PRO - 10 Feet RTR
Armyjet 1.8m UV with Single Head
Armyjet 1.8m UV with Double Head
HB18UV Hybrid 1.8 With Single Head
HB18UV Hybrid 1.8 With Double Head
HB18UV Hybrid 1.8 With Four Head
AQ3202UV Double Head
AQ3202UV Four Head
#uv-flatbed-printers|UV Flatbed Printers|Printer|
GZ H0906Ei with Two Heads
KGT YW-2513 (3 Nos Ricoh Gen-6 Print Heads)
T2513GN (5 Nos Ricoh Gen-6 Print Heads)
#uv-hybrid-printers|UV Hybrid Printers|Printer|
HB18UV PRO Hybrid Printer 1.8m (I3200-U1 Head - 3 Nos Printheads)
HB18UV PRO Hybrid Printer 1.8m (I3200-U1 Head - 2 Nos Printheads)
GZF2008D (GEN-5 with 03 Print Heads with Extension Table)
GZF3208D (GEN-6 with 03 Print Heads with Extension Table)
#uv-a3-dtf-printers|UV A3 & DTF Printers|Printer|Fedar
UV A3 Inkjet Printer - Fedar (With UV Film Fedar)
30cm DTF Printer for Textile - Fedar - Single Head
30cm Double Head DTF Printer for Textile - Fedar
60cm DTF Printer for Textile - Fedar Double Head
#armyjet-accessories|ARMYJET UV Accessories|Accessory|ARMYJET
UV Lamp
Chiller
#gz-accessories|GZ Accessories|Accessory|GZ
DQ & AQ UV Lamp
DQ & AQ UV Lamp Controller
#kingt-accessories|KingT Accessories|Accessory|KingT
UV Lamp DYS80 (1016 Printer)
#fedar-accessories|Fedar Accessories|Accessory|Fedar
I3200U1 HD Print Head (Six Channel)
#laser-cutters|Laser Cutters|Laser Cutter|
CMA6040
CMH1309-B-A
CMH1309-B-A Single Head (Honeycomb Up & Down Table)
CMH1309-B-A Double Head (Honeycomb Up & Down Table)
CMA1325C-B-A CO2 Laser (With 130W Tube)
CMA1325C-B-A CO2 Laser (With 150W Tube)
CMA1325C-G-B CO2 Laser (With 130-300W Tube) Ball Screw Structure
CMH1810C-F-A Single Head (130W Laser Tube, 50.8mm Focus Lens, Steel Chain Conveyor)
CMH1810C-F-A Double Head (130W Laser Tube, 50.8mm Focus Lens, Steel Chain Conveyor)
CMH1814C-DFT-A (Dual Beam Four Head Automatic Feeding Fabric Cutter with Large Format Camera)
Medium Power Fiber Laser (NAET3015-E) 3000W
#heat-transfer-roll-press|Heat Transfer Roll Press|Heat Transfer|
JC-26B-21Lite Basic Version (Drum 210mm, Single Phase)
JC-26B Standard Edition (Drum 320mm, Three Phase)
JC-26B High Configuration (Drum 320mm, Three Phase)
#heat-transfer-double-station|Heat Transfer Double Station|Heat Transfer|
JC-8A-2-100X120
JC-8A2 100X150
#heat-transfer-single-station|Heat Transfer Single Station|Heat Transfer|
JC-5BB
JC-5C
JC-5CD
JC-5HB
#sign-cutters|Sign Cutters|Cutter|
MC1200 with HD Screen
#laminators|Laminators (DMAIS)|Finishing|DMAIS
DMS-1680A
DMS-1680C
#banner-eyelet-machines|Banner Rings (Eyelet) Machines|Finishing|
Semi Auto Machine
#cnc-routers|CNC Routers|CNC Router|
Single Phase Clamp Bed - YNCNC1325 - 4.5 Motor with Dust Collector
Single Phase Clamp Bed - YNCNC1325 - 3.0 Motor with Dust Collector
Three Phase Vacuum Bed - YNCNC1325 - 4.5 Motor with Dust Collector
#print-heads|Print Heads|Print Head|
Genuine Epson DX5 Print Head
Genuine Epson I3200 Print Head E-1
Genuine Epson I3200 Print Head A-1
Genuine Epson I3200 Print Head U-1
Genuine Epson F1080 (Fedar)
Seiko 508GS Print Head
Ricoh GH2200 Head
'''
CD = "Contact Us for Details"
e = lambda s: html.escape(str(s), True)
slug = lambda s: re.sub(r'-+', '-', re.sub(r'[^a-z0-9]+', '-', s.lower().replace('&', 'and'))).strip('-')[:80].strip('-')
BR = [('armyjet','ARMYJET'),('gz','GZ'),('apsaras','Apsaras'),('kgt','KGT'),('fedar','Fedar'),('pengda','Pengda'),('jc-','JC'),('seiko','Seiko'),('ricoh','Ricoh')]
def brand(n, fb):
    l = n.lower()
    if 'epson' in l: return 'Epson'
    for k, v in BR:
        if l.startswith(k): return v
    return fb
def cfg(n):
    if ' - ' in n: return n.split(' - ', 1)[1]
    return n[n.index('('):] if '(' in n else ''

os.makedirs('assets/data', exist_ok=True)
if os.path.exists('assets/data/products.json') and os.path.exists('assets/data/categories.json'):
    CATS = json.load(open('assets/data/categories.json', encoding='utf-8'))
    PRODS = json.load(open('assets/data/products.json', encoding='utf-8'))
else:
    CATS, PRODS, used, cur = [], [], set(), None
    for l in SEED.strip().splitlines():
        l = l.strip()
        if l.startswith('#'):
            s, t, ty, b = l[1:].split('|'); cur = dict(slug=s, title=t, type=ty, brand=b, published=True); CATS.append(cur)
        elif l:
            s = slug(l); n = 2
            while s in used: s = slug(l)[:75] + '-' + str(n); n += 1
            used.add(s)
            PRODS.append(dict(slug=s, name=l, model=l.split(' - ')[0] if ' - ' in l else l, category=cur['slug'], brand=brand(l, cur['brand']),
                              type=cur['type'], config=cfg(l), description='', price='', image='assets/images/products/%s.png' % s, featured=False, published=True))
    for c in CATS:  # first product of the main machine categories is featured by default
        if c['type'] in ('Printer', 'Laser Cutter', 'CNC Router', 'Heat Transfer'):
            next(p for p in PRODS if p['category'] == c['slug'])['featured'] = True
    json.dump(CATS, open('assets/data/categories.json', 'w', encoding='utf-8'), indent=1)
    json.dump(PRODS, open('assets/data/products.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
CAT = {c['slug']: c for c in CATS}
PUB = [p for p in PRODS if p.get('published', True)]
COLS = ['slug','name','model','category','brand','type','config','description','price','image','featured','published']
with open('assets/data/products.csv', 'w', newline='', encoding='utf-8-sig') as f:
    w = csv.DictWriter(f, COLS, extrasaction='ignore'); w.writeheader(); w.writerows(PRODS)
os.makedirs('assets/js',exist_ok=True);open('assets/js/products.js', 'w', encoding='utf-8').write('/* generated by build.py - do not edit; edit assets/data/products.json */\nwindow.DDC_PRODUCTS=%s;\nwindow.DDC_CATEGORIES=%s;\n' % (json.dumps(PRODS, ensure_ascii=False), json.dumps(CATS)))

from bs4 import BeautifulSoup, Comment
RAW = {}

# ---------- header search, footer, extra CSS/JS (added later; applied to every page by w()) ----------
SEARCH_LI = ('<li class="nav-search"><button class="ns-btn" type="button" aria-label="Search products" aria-expanded="false">'
  '<svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true"><g fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><circle cx="10.5" cy="10.5" r="6.5"/><path d="M15.5 15.5 21 21"/></g></svg></button>'
  '<div class="ns-box" role="search"><input class="ns-in" type="search" placeholder="Search products, models, categories" aria-label="Search the site" autocomplete="off">'
  '<button class="ns-x" type="button" aria-label="Clear and close search">&times;</button></div></li>')
_cfg = open('assets/js/config.js', encoding='utf-8').read()
def _cv(k):
    m = re.search(k + r':\s*"([^"]*)"', _cfg); return m.group(1) if m else ''
def site_footer(root):
    lk = lambda c: '<li><a href="%scategories/%s.html">%s</a></li>' % (root, c['slug'], html.escape(c['title']))
    comp = ''.join('<li><a href="%s%s">%s</a></li>' % (root, u, t) for t, u in [('About us','about.html'),('Services &amp; support','services.html'),('Brands','brands.html'),('Gallery','gallery.html'),('Contact','contact.html'),('Request a quotation','enquiry.html')])
    return ('<footer class="foot">\n<div class="wrap fgrid"><div><h3>Debug Digital Centre (Pvt) Ltd</h3>'
      '<p>Digital printing machinery, laser cutters, heat transfer machines, CNC routers, spare parts and print heads.</p>'
      '<p>Tel: <span data-cfg="phone">%s</span><br>Fax: <span data-cfg="fax">%s</span><br>Email: <span data-cfg="email">%s</span><br>Address: <span data-cfg="address">%s</span></p>'
      '<a class="maplink" data-map href="#" target="_blank" rel="noopener">View on map</a></div>'
      '<div><h4>Machinery</h4><ul>%s</ul></div><div><h4>More products</h4><ul>%s</ul></div><div><h4>Company</h4><ul>%s</ul></div></div>\n'
      '<div class="wrap copy">&copy; 2027 Debug Digital Centre (Pvt) Ltd. All rights reserved. Powered By Lakshitha Edirisingha</div>\n</footer>') % (
      html.escape(_cv('phone')), html.escape(_cv('fax')), html.escape(_cv('email')), html.escape(_cv('address')),
      ''.join(lk(c) for c in CATS[:9]), ''.join(lk(c) for c in CATS[9:]), comp)
def add_extras(txt, path):
    root = '../' * path.count('/')
    if '<header' in txt and 'nav-search' not in txt:
        a = txt.index('<header'); b = txt.index('</header>'); hd = txt[a:b]
        m = list(re.finditer(r'</ul>\s*</nav>', hd))[-1]
        txt = txt[:a] + hd[:m.start()] + SEARCH_LI + hd[m.start():] + txt[b:]
    txt = re.sub(r'<footer class="foot">.*?</footer>', lambda m: site_footer(root), txt, flags=re.S)
    if 'typeahead.js' not in txt:
        txt = re.sub(r'(<script src="[^"]*assets/js/products\.js"></script>)', r'\1<script src="%sassets/js/typeahead.js"></script>' % root, txt, 1)
        txt = txt.replace('</body>', '<script src="%sassets/js/motion.js"></script></body>' % root, 1)
    return txt
EXTRAS_LINK = '<link rel="stylesheet" href="%sassets/css/extras.css">'
def pretty(txt):
    """Indent the generated HTML and label its sections so the files are easy to read and edit by hand."""
    soup = BeautifulSoup(txt, 'html.parser')
    for tag, label in (('header', 'SITE HEADER & NAVIGATION'), ('main', 'PAGE CONTENT'), ('footer', 'SITE FOOTER')):
        for t in soup.find_all(tag): t.insert_before(Comment(' ' + label + ' '))
    for sct in soup.select('section.sec, section.hero, section.hero2, section.phero'):
        h = sct.find(['h1', 'h2']); sct.insert_before(Comment(' SECTION: %s ' % (h.get_text(' ', strip=True)[:60].replace('--', '-') if h else 'content')))
    return soup.prettify(formatter='minimal')
def w(path, txt):
    if path == 'index.html': txt = txt.replace('<body>', '<body class="home">', 1)  # lets CSS add the homepage wallpaper
    if path.endswith('.html'): txt = add_extras(txt, path)
    RAW[path] = txt
    if path.endswith('.html'): txt = pretty(txt)
    os.makedirs(os.path.dirname(path) or '.', exist_ok=True); open(path, 'w', encoding='utf-8').write(txt)

def ensure(path):
    """If an image file is missing (e.g. a new product), copy the generic 'photo coming soon' PNG there."""
    if not os.path.exists(path):
        os.makedirs(os.path.dirname(path), exist_ok=True); shutil.copy('assets/images/placeholder.png', path)
# ---------- placeholder images (clearly labelled, never presented as real photos) ----------
HUES = {'Printer': '#1E6BFF', 'Accessory': '#00B8D4', 'Laser Cutter': '#FF7A1A', 'Heat Transfer': '#E8453C', 'Cutter': '#7C4DFF', 'Finishing': '#2E9E6B', 'CNC Router': '#C98A00', 'Print Head': '#0097A7'}
def svg(label, sub, col):
    label = e(label[:38]); return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 480"><rect width="640" height="480" fill="#EAF0F9"/>'
      '<rect x="110" y="150" width="420" height="120" rx="10" fill="#0A1A33"/><rect x="110" y="150" width="420" height="22" rx="10" fill="%s"/>'
      '<rect x="150" y="280" width="340" height="10" fill="#9FB0C9"/><rect x="140" y="290" width="14" height="70" fill="#0A1A33"/><rect x="486" y="290" width="14" height="70" fill="#0A1A33"/>'
      '<rect x="270" y="195" width="100" height="50" rx="4" fill="%s" opacity=".85"/>'
      '<text x="320" y="405" text-anchor="middle" font-family="Arial" font-size="22" font-weight="700" fill="#0A1A33">%s</text>'
      '<text x="320" y="436" text-anchor="middle" font-family="Arial" font-size="16" fill="#5A6B85">%s</text></svg>') % (col, col, label, e(sub))
for c in CATS: ensure('assets/images/machinery/%s.png' % c['slug'])
for p in PRODS: ensure(p['image'])

# ---------- layout ----------
ICON_FB = '<svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true"><path fill="currentColor" d="M24 12.073c0-6.627-5.373-12-12-12s-12 5.373-12 12c0 5.99 4.388 10.954 10.125 11.854v-8.385H7.078v-3.47h3.047V9.43c0-3.007 1.792-4.669 4.533-4.669 1.312 0 2.686.235 2.686.235v2.953H15.83c-1.491 0-1.956.925-1.956 1.874v2.25h3.328l-.532 3.47h-2.796v8.385C19.612 23.027 24 18.062 24 12.073z"/></svg>'
ICON_YT = '<svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true"><path fill="currentColor" d="M23.498 6.186a3.016 3.016 0 0 0-2.122-2.136C19.505 3.545 12 3.545 12 3.545s-7.505 0-9.377.505A3.017 3.017 0 0 0 .502 6.186C0 8.07 0 12 0 12s0 3.93.502 5.814a3.016 3.016 0 0 0 2.122 2.136c1.871.505 9.376.505 9.376.505s7.505 0 9.377-.505a3.015 3.015 0 0 0 2.122-2.136C24 15.93 24 12 24 12s0-3.93-.502-5.814zM9.545 15.568V8.432L15.818 12l-6.273 3.568z"/></svg>'
ICON_MAIL = '<svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true"><path fill="currentColor" d="M3 5h18a1 1 0 0 1 1 1v.4l-10 6.3L2 6.400V6a1 1 0 0 1 1-1zm19 3.100V18a1 1 0 0 1-1 1H3a1 1 0 0 1-1-1V8.100l9.500 6a1 1 0 0 0 1 0z"/></svg>'
LOGO = re.sub(r'<!--.*?-->\s*', '', open('templates/logo.html', encoding='utf-8').read(), flags=re.S).strip()  # editable: templates/logo.html
GROUPS = [('eco-solvent', 'Eco Solvent Printers', ['eco-solvent-printers']), ('sublimation', 'Sublimation Printers', ['sublimation-printers']),
          ('uv-printers', 'UV Printers', ['uv-printers-rtr', 'uv-flatbed-printers', 'uv-hybrid-printers', 'uv-a3-dtf-printers']), ('laser', 'Laser Cutters', ['laser-cutters']),
          ('heat-transfer', 'Heat Transfer Machines', ['heat-transfer-roll-press', 'heat-transfer-double-station', 'heat-transfer-single-station']),
          ('cutting-finishing', 'Cutting & Finishing', ['sign-cutters', 'laminators', 'banner-eyelet-machines']), ('cnc', 'CNC Routers', ['cnc-routers']),
          ('accessories', 'Consumables', ['ink', 'printing-materials', 'spare-parts']), ('print-heads', 'Print Heads', ['print-heads'])]
GROUPS = [(g, t, [x for x in sl if x in CAT]) for g, t, sl in GROUPS]
def ddmenu(root):
    out = ''
    for g, t, sl in GROUPS:
        lk = lambda x: '<a href="%scategories/%s.html">%s</a>' % (root, x, e(CAT[x]['title']))
        if len(sl) == 1: out += '<li>%s</li>' % lk(sl[0])
        else: out += '<li class="sub"><a href="%sproducts.html#%s">%s</a><button class="mtog" aria-label="Open %s">+</button><ul class="fly">%s</ul></li>' % (root, g, e(t), e(t), ''.join('<li>%s</li>' % lk(x) for x in sl))
    return out
NAV = [('Home', 'index.html'), ('About', 'about.html'), ('Products', 'products.html'), ('Services', 'services.html'), ("Let's Talk", 'contact.html')]
def cfgspan(k, d): return '<span data-cfg="%s">%s</span>' % (k, d)
def page(path, title, desc, body, root='', jsonld='', og='assets/images/logo/logo.png', crumbs=None):
    mega = ddmenu(root)
    nav = ''
    for n, f in NAV:
        if n == 'Products': nav += '<li class="has-mega"><a href="%s%s">Products</a><button class="mtog" aria-label="Open product menu">+</button><ul class="dd">%s</ul></li>' % (root, f, mega)
        else: nav += '<li><a href="%s%s">%s</a></li>' % (root, f, n)
    bc = ''
    if crumbs: bc = '<nav class="crumbs wrap" aria-label="Breadcrumb"><a href="%sindex.html">Home</a>%s</nav>' % (root, ''.join(' / <a href="%s">%s</a>' % (u, e(t)) if u else ' / <span>%s</span>' % e(t) for t, u in crumbs))
    bc += ('<a class="soc2" data-social="facebook" href="#" aria-label="Facebook" target="_blank" rel="noopener">' + ICON_FB + '</a>'
           '<a class="soc2" data-social="youtube" href="#" aria-label="YouTube" target="_blank" rel="noopener">' + ICON_YT + '</a>'
           '<a class="soc2" data-mail href="#" aria-label="Email us">' + ICON_MAIL + '</a>'
           '<a class="qfab" href="' + root + 'enquiry.html">Request a Quote</a>')  # floating icons under WhatsApp
    foot = ''.join('<li><a href="%scategories/%s.html">%s</a></li>' % (root, c['slug'], e(c['title'])) for c in CATS[:10])
    foot2 = ''.join('<li><a href="%scategories/%s.html">%s</a></li>' % (root, c['slug'], e(c['title'])) for c in CATS[10:])
    h = ('<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>%s</title>'
         '<meta name="description" content="%s"><meta property="og:title" content="%s"><meta property="og:description" content="%s"><meta property="og:type" content="website">'
         '<meta property="og:image" content="%s/%s"><link rel="canonical" href="%s/%s"><link rel="icon" href="%sassets/images/logo/favicon.png">'
         '<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&amp;family=Montserrat:wght@600;700;800&amp;family=Space+Grotesk:wght@500;600;700&amp;display=swap" rel="stylesheet">'
         '<link rel="stylesheet" href="%sassets/css/variables.css"><link rel="stylesheet" href="%sassets/css/style.css"><link rel="stylesheet" href="%sassets/css/animations.css"><link rel="stylesheet" href="%sassets/css/responsive.css"><link rel="stylesheet" href="%sassets/css/backgrounds.css">%s</head><body>'
         '<header class="top" id="top"><div class="wrap bar">%s'
         '<button class="burger" aria-label="Menu" aria-expanded="false">Menu</button><nav class="nav" aria-label="Main"><ul>%s</ul></nav></div></header>'
         '%s<main>%s</main>'
         '<footer class="foot"><div class="wrap fgrid"><div><h3>Debug Digital Centre (Pvt) Ltd</h3><p>Digital printing machinery, laser cutters, heat transfer machines, CNC routers, spare parts and print heads.</p>'
         '<p>Tel: %s<br>Email: %s<br>%s</p><a class="maplink" data-map href="#" target="_blank" rel="noopener">View on map</a></div><div><h4>Machinery</h4><ul>%s</ul></div><div><h4>More products</h4><ul>%s</ul></div>'
         '<div><h4>Company</h4><ul><li><a href="%sabout.html">About us</a></li><li><a href="%sservices.html">Services &amp; support</a></li><li><a href="%sbrands.html">Brands</a></li><li><a href="%sgallery.html">Gallery</a></li><li><a href="%scontact.html">Contact</a></li><li><a href="%senquiry.html">Request a quotation</a></li></ul></div></div>'
         '<div class="wrap copy">&copy; 2027 Debug Digital Centre (Pvt) Ltd. All rights reserved. Powered By Lakshitha Edirisingha</div></footer>'
         '<a class="wa" href="#" data-wa="" aria-label="WhatsApp enquiry"><svg viewBox="0 0 24 24" width="30" height="30"><path fill="#fff" d="M12 2a10 10 0 0 0-8.6 15L2 22l5.200-1.400A10 10 0 1 0 12 2zm4.800 13.600c-.2.600-1.200 1.100-1.700 1.200-.4.100-1 .1-1.600-.1-2.700-1-4.500-3.800-4.600-4-.1-.2-1.100-1.500-1.100-2.800s.7-2 1-2.300c.2-.3.500-.3.700-.3h.5c.2 0 .4 0 .6.500l.8 1.900c.1.200.1.300 0 .5l-.4.600c-.1.200-.3.300-.1.600.6 1 1.400 1.800 2.500 2.300.3.100.4.100.6-.1l.7-.9c.2-.2.300-.2.600-.1l1.800.9c.3.100.4.200.5.300.1.200.1.800-.1 1.400z"/></svg></a>'
         '<button class="totop" aria-label="Back to top">Top</button><script src="%sassets/js/config.js"></script><script src="%sassets/js/products.js"></script><script src="%sassets/js/main.js"></script>%s</body></html>')
    ex = '<script src="%sassets/js/search.js"></script>' % root if 'data-grid' in body else ''
    if 'data-video' in body: ex += '<script src="%sassets/js/video.js"></script>' % root
    if 'data-form' in body: ex += '<script src="%sassets/js/countries.js"></script><script src="%sassets/js/suggest.js"></script>' % (root, root)
    return h % (e(title), e(desc), e(title), e(desc), SITE, og, SITE, path, root, root, root, root, root, root, jsonld and '<script type="application/ld+json">%s</script>' % jsonld,
                LOGO.replace('{{root}}', root), nav, bc, body, cfgspan('phone', '+XX XXX XXX XXXX'), cfgspan('email', 'info@your-domain.com'), cfgspan('address', 'Your business address'), foot, foot2,
                root, root, root, root, root, root, root, root, root, ex)
h2 = lambda t, s='': '<div class="sh"><h2>%s</h2>%s</div>' % (t, '<p>%s</p>' % s if s else '')
def card(p, root):
    c = CAT[p['category']]
    spec = '<li>%s</li><li>%s</li>%s' % (e(p['brand'] or 'Brand: ' + CD), e(c['title']), '<li>%s</li>' % e(p['config'][:70]) if p['config'] else '')
    return ('<article class="card" data-name="%s" data-cat="%s" data-brand="%s" data-type="%s"><a class="ci" href="%sproducts/%s.html"><img src="%s%s" alt="%s - image placeholder" loading="lazy" width="640" height="480"></a>'
            '<div class="cb"><h3><a href="%sproducts/%s.html">%s</a></h3><ul class="chips">%s</ul><div class="acts"><a class="btn sm" href="%sproducts/%s.html">View Details</a>'
            '<a class="btn sm ghost" href="#" data-wa="%s">Enquire</a></div></div></article>') % (
        e(p['name'].lower()), p['category'], e(p['brand'] or 'Other'), e(p['type']), root, p['slug'], root, p['image'], e(p['name']), root, p['slug'], e(p['name']), spec, root, p['slug'], e(p['name']))
def toolbar(cats=True):
    br = sorted({p['brand'] or 'Other' for p in PUB}); ty = sorted({p['type'] for p in PUB})
    opt = lambda l: ''.join('<option>%s</option>' % e(x) for x in l)
    co = ''.join('<option value="%s">%s</option>' % (c['slug'], e(c['title'])) for c in CATS)
    return ('<div class="tools"><input type="search" id="q" placeholder="Search by product or model number" aria-label="Search products">%s<select id="fb" aria-label="Brand"><option value="">All brands</option>%s</select>'
            '<select id="ft" aria-label="Machine type"><option value="">All machine types</option>%s</select><select id="so" aria-label="Sort"><option value="">Default order</option><option value="az">Name A-Z</option><option value="za">Name Z-A</option></select></div>') % (
        '<select id="fc" aria-label="Category"><option value="">All categories</option>%s</select>' % co if cats else '', opt(br), opt(ty))
def grid(ps, root): return '<div class="grid" data-grid>%s</div><p class="none" hidden>No products match. Try another search or <a href="%scontact.html">contact us</a>.</p><div class="more"><button class="btn ghost" id="more">Load more</button></div>' % (''.join(card(p, root) for p in ps), root)
FORM = ('<form class="form" data-form novalidate><div class="fg"><label>Customer name*<input name="name" required autocomplete="name"></label><label>Company name<input name="company" autocomplete="organization"></label>'
        '<label>Phone number*<input name="phone" type="tel" required autocomplete="tel"></label><label>Email address*<input name="email" type="email" required autocomplete="email"></label>'
        '<label>Country*<input name="country" required autocomplete="country-name"></label><label>Interested product<input name="product" value="%s"></label><label>Quantity<input name="quantity" type="number" min="1" value="1"></label></div>'
        '<label>Message<textarea name="message" rows="4"></textarea></label><button class="btn hot" type="submit">Send enquiry</button><p class="msg" role="status" aria-live="polite"></p></form>')
def catcards(cs, root): return '<div class="cgrid">%s</div>' % ''.join('<a class="ccard" href="%scategories/%s.html"><img src="%sassets/images/machinery/%s.png" alt="%s" loading="lazy" width="320" height="240"><span>%s</span><small>%d models</small></a>' % (root, c['slug'], root, c['slug'], e(c['title']), e(c['title']), len([p for p in PUB if p['category'] == c['slug']])) for c in cs)
hero = lambda t, s: '<section class="phero"><div class="wrap"><h1>%s</h1><p>%s</p></div></section>' % (t, s)
sec = lambda b, cls='': '<section class="sec %s"><div class="wrap">%s</div></section>' % (cls, b)

# ---------- main pages ----------
MACH = [c for c in CATS if c['type'] not in ('Accessory',) and c['slug'] != 'print-heads']
ACC = [c for c in CATS if c['type'] == 'Accessory']
brands = sorted({p['brand'] for p in PUB if p['brand']})
why = [('Quality machinery', 'A wide range of printing, cutting and finishing machines.'), ('Genuine print heads', 'Epson, Seiko and Ricoh heads listed for your machines.'), ('Competitive pricing', 'Ask for a quotation tailored to your needs.'),
       ('Technical assistance', 'Talk to our team about setup and day-to-day use.'), ('Spare parts availability', 'Lamps, chillers, controllers and print heads.'), ('Professional customer support', 'Quick replies by WhatsApp, phone and email.')]
apps = ['Signage and outdoor advertising', 'Textile and garment printing', 'Sublimation and soft signage', 'Promotional and gift items', 'Packaging and acrylic', 'Wood, MDF and sheet cutting']
HERO_OLD = ('<section class="hero"><div class="swath" aria-hidden="true"><i></i><i></i><i></i><i></i></div><div class="wrap"><p class="kick">Digital printing &amp; industrial machinery</p>'
        '<h1>POWERING YOUR BUSINESS WITH ADVANCED PRINTING &amp; INDUSTRIAL MACHINERY</h1><p class="lead">Explore world-class digital printing machines, UV printers, laser cutters, heat transfer equipment, CNC routers and genuine spare parts from Debug Digital Centre (Pvt) Ltd.</p>'
        '<div class="hb"><a class="btn hot" href="machinery.html">Explore Our Machinery</a><a class="btn ghost light" href="enquiry.html">Request a Quotation</a></div></div></section>')
HERO_NEW = """<section class="hero2"><div class="wrap h2g"><div><p class="eyebrow"><i></i>Sri Lanka &middot; Printing technology</p><h1>Power your <em>printing</em> business.</h1>
<p class="lead">Advanced digital printing technology, professional machinery, quality consumables and dependable technical support &mdash; helping businesses create without limits.</p>
<div class="hb"><a class="btn hot" href="machinery.html">Explore Our Machinery</a><a class="btn ghost" href="enquiry.html">Request a Quotation</a></div></div>
<div class="art"><svg viewBox="0 0 480 480" role="img" aria-label="Illustration of a wide-format printer"><defs><linearGradient id="rb" x1="0" x2="1"><stop offset="0" stop-color="#FF4D8D"/><stop offset=".35" stop-color="#FFC845"/><stop offset=".65" stop-color="#2EE6A6"/><stop offset="1" stop-color="#22B8F0"/></linearGradient>
<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#E8EEFB"/><stop offset="1" stop-color="#D3DEF4"/></linearGradient><pattern id="g" width="30" height="30" patternUnits="userSpaceOnUse"><path d="M30 0H0V30" fill="none" stroke="#fff" stroke-opacity=".55"/></pattern><filter id="bl"><feGaussianBlur stdDeviation="22"/></filter></defs>
<rect width="480" height="480" fill="url(#bg)"/><rect width="480" height="480" fill="url(#g)"/><circle cx="385" cy="110" r="70" fill="#C6FF2D" opacity=".8" filter="url(#bl)"/>
<path d="M40 110C110 85 160 135 230 110S350 80 440 120" fill="none" stroke="url(#rb)" stroke-width="5" stroke-linecap="round"/><path d="M40 138C110 118 170 160 240 138S350 118 440 146" fill="none" stroke="url(#rb)" stroke-width="3" opacity=".45"/>
<ellipse cx="260" cy="412" rx="160" ry="16" fill="#9FB0D6" opacity=".45"/><rect x="372" y="330" width="9" height="78" fill="#8D9BD0"/><path d="M140 292H340L420 372H80Z" fill="url(#rb)" opacity=".92"/>
<rect x="85" y="165" width="310" height="124" rx="14" fill="#F4F6FD" stroke="#8D9BD0" stroke-width="2"/><rect x="100" y="182" width="280" height="62" rx="8" fill="#0B1220"/><rect x="115" y="203" width="250" height="4" rx="2" fill="#C6FF2D"/>
<rect x="215" y="194" width="36" height="19" rx="4" fill="#9BB0D6"/><rect x="226" y="213" width="12" height="5" fill="#22B8F0"/><circle cx="114" cy="266" r="5" fill="#C6FF2D"/><rect x="130" y="262" width="38" height="8" rx="4" fill="#0B1220"/></svg>
<div class="fcard"><i></i><div><b>Professional printing solutions</b><small>Printers &middot; Cutters &middot; Inks &middot; Support</small></div></div></div></div></section>"""
home = (HERO_NEW
        + sec('<div class="split"><div class="txt"><h2>About Debug Digital Centre (Pvt) Ltd</h2><p>Machinery and spare parts for printing companies, advertising agencies, garment makers and industrial businesses.</p><p>Debug Digital Centre (Pvt) Ltd supplies digital printers, UV and sublimation systems, laser cutters, heat transfer presses, CNC routers and print heads.</p><p><a class="btn" href="about.html">Read more about us</a></p></div><img class="pic" src="assets/images/sections/about.png" alt="Illustration of a wide-format printer with ink bottles" loading="lazy" width="640" height="480"></div>')
        + sec(h2('Machine Categories') + catcards(CATS, ''), 'alt') + sec(h2('Featured Products') + '<div class="grid">%s</div>' % ''.join(card(p, '') for p in PUB if p.get('featured')) + '<p class="c"><a class="btn" href="products.html">View all products</a></p>')
        + sec(h2('Our Brands') + '<ul class="pills">%s</ul>' % ''.join('<li>%s</li>' % e(b) for b in brands), 'alt')
        + sec(h2('Why Choose Debug Digital Centre (Pvt) Ltd?') + '<div class="why">%s</div>' % ''.join('<div><h3>%s</h3><p>%s</p></div>' % x for x in why))
        + sec(h2('Machinery Applications') + '<ul class="pills">%s</ul>' % ''.join('<li>%s</li>' % a for a in apps), 'alt')
        + sec('<div class="split"><img class="pic" src="assets/images/sections/support.png" alt="Illustration of spare parts: print head, UV lamp and gear" loading="lazy" width="640" height="480"><div class="txt"><h2>Technical Support &amp; Spare Parts</h2><p>UV lamps, chillers, controllers and genuine print heads for the machines we supply.</p><p><a class="btn" href="services.html">Services &amp; support</a> <a class="btn ghost" href="print-heads.html">Print heads</a></p></div></div>', 'alt')
        + sec('<div class="split"><img class="pic" src="assets/images/sections/enquiry.png" alt="Illustration of a quotation and chat messages" loading="lazy" width="640" height="480"><div><h2>Send Us an Enquiry</h2>' + FORM % '' + '</div></div>')
        + sec(h2('Contact Information') + '<p class="c">Tel: %s &nbsp; Email: %s &nbsp; WhatsApp: <a href="#" data-wa="">Chat now</a></p>' % (cfgspan('phone', '+XX XXX XXX XXXX'), cfgspan('email', 'info@your-domain.com')), 'alt'))
w('index.html', page('index.html', 'Digital Printing Machines, UV Printers & Laser Cutters | Debug Digital Centre (Pvt) Ltd', 'Debug Digital Centre (Pvt) Ltd supplies digital printing machines, UV printers, laser cutters, heat transfer machines, CNC routers and genuine print heads.', home))
ABOUT_HTML = open('templates/about-content.html', encoding='utf-8').read()  # editable: templates/about-content.html
w('about.html', page('about.html', 'About Debug Digital Centre (Pvt) Ltd', 'About Debug Digital Centre (Pvt) Ltd, supplier of digital printing and industrial machinery.', ABOUT_HTML, crumbs=[('About', None)]))
w('products.html', page('products.html', 'All Products | Debug Digital Centre (Pvt) Ltd', 'Browse every digital printer, laser cutter, heat transfer machine, CNC router, accessory and print head.', hero('All Products', 'Choose a category to see every model.') + sec(''.join('<h2 id="%s" class=\"gh\">%s</h2>%s' % (g, e(t), catcards([CAT[x] for x in sl], '')) for g, t, sl in GROUPS)), crumbs=[('Products', None)]))
w('machinery.html', page('machinery.html', 'Machine Categories | Debug Digital Centre (Pvt) Ltd', 'Digital printers, laser cutters, heat transfer machines, sign cutters, laminators and CNC routers.', hero('Machine Categories', 'Printers, cutters, presses and finishing machines.') + sec(catcards(MACH, '')), crumbs=[('Machinery', None)]))
w('accessories.html', page('accessories.html', 'Consumables | Debug Digital Centre (Pvt) Ltd', 'Ink, printing materials and spare parts.', hero('Consumables', 'Ink, printing materials and spare parts.') + sec(catcards(ACC, '')), crumbs=[('Consumables', None)]))
ph = [p for p in PUB if p['category'] == 'print-heads']
w('print-heads.html', page('print-heads.html', 'Genuine Epson, Seiko & Ricoh Print Heads | Debug Digital Centre (Pvt) Ltd', 'Genuine Epson DX5, I3200 and F1080, Seiko 508GS and Ricoh GH2200 print heads.', hero('Print Heads', 'Genuine Epson, Seiko and Ricoh print heads.') + sec(grid(ph, '')), crumbs=[('Print Heads', None)]))
w('brands.html', page('brands.html', 'Our Brands | Debug Digital Centre (Pvt) Ltd', 'Brands listed at Debug Digital Centre (Pvt) Ltd.', hero('Our Brands', 'Brands of the machines and parts we list. Brand names belong to their owners; no manufacturer partnership is implied.') + sec('<ul class="pills">%s</ul>' % ''.join('<li>%s</li>' % e(b) for b in brands)), crumbs=[('Brands', None)]))
w('services.html', page('services.html', 'Services & Technical Support | Debug Digital Centre (Pvt) Ltd', 'Technical support, spare parts and print heads from Debug Digital Centre (Pvt) Ltd.', hero('Services & Technical Support', 'Help before and after you buy.') + sec('<div class="why">%s</div><p class="c"><a class="btn hot" href="enquiry.html">Ask our team</a></p>' % ''.join('<div><h3>%s</h3><p>%s</p></div>' % x for x in [('Machine selection', 'Tell us your application and we will suggest suitable machines.'), ('Technical assistance', 'Questions on setup and operation.'), ('Spare parts', 'UV lamps, chillers, controllers and more.'), ('Print heads', 'Genuine Epson, Seiko and Ricoh heads.')])), crumbs=[('Services', None)]))
w('gallery.html', page('gallery.html', 'Machinery Gallery | Debug Digital Centre (Pvt) Ltd', 'Machinery gallery.', hero('Machinery Gallery', 'Placeholders for now. Replace them with your own photos.') + sec('<div class="cgrid">%s</div>' % ''.join('<a class="ccard" href="categories/%s.html"><img src="assets/images/machinery/%s.png" alt="%s placeholder" loading="lazy"><span>%s</span></a>' % (c['slug'], c['slug'], e(c['title']), e(c['title'])) for c in CATS)), crumbs=[('Gallery', None)]))
w('contact.html', page('contact.html', 'Contact Us | Debug Digital Centre (Pvt) Ltd', 'Contact Debug Digital Centre (Pvt) Ltd by phone, WhatsApp, email or enquiry form.', hero('Contact Us', 'Talk to our sales team.') + sec('<div class="two"><div><h3>Debug Digital Centre (Pvt) Ltd</h3><p>Address: %s<br>Telephone: %s<br>WhatsApp: <a href="#" data-wa="">Chat now</a><br>Email: %s<br>Business hours: %s</p>'
    '<a class="map mapl" data-map href="#" target="_blank" rel="noopener">View our location on Google Maps</a></div><div>%s</div></div>' % (cfgspan('address', 'Your business address'), cfgspan('phone', '+XX XXX XXX XXXX'), cfgspan('email', 'info@your-domain.com'), cfgspan('hours', 'Add business hours'), FORM % '')), crumbs=[('Contact', None)]))
w('enquiry.html', page('enquiry.html', 'Request a Quotation | Debug Digital Centre (Pvt) Ltd', 'Request a quotation for printing and industrial machinery.', hero('Request a Quotation', 'Tell us what you need and we will reply with price and availability.') + sec('<div class="narrow">%s</div>' % (FORM % '')), crumbs=[('Request a Quote', None)]))
w('404.html', page('404.html', 'Page not found', 'Page not found', hero('Page not found', 'That page does not exist.') + sec('<p class="c"><a class="btn" href="index.html">Go to homepage</a></p>')))

# ---------- category + product pages ----------
for c in CATS:
    ps = [p for p in PUB if p['category'] == c['slug']]
    w('categories/%s.html' % c['slug'], page('categories/%s.html' % c['slug'], '%s | Debug Digital Centre (Pvt) Ltd' % c['title'], '%s available from Debug Digital Centre (Pvt) Ltd. Models, specifications and quotations on request.' % c['title'],
        hero(e(c['title']), '%s from Debug Digital Centre (Pvt) Ltd. Contact us for specifications, pricing and availability.' % e(c['title'])) + sec(grid(ps, '../')), '../',
        crumbs=[('Products', '../products.html'), (c['title'], None)], og='assets/images/machinery/%s.png' % c['slug']))
for p in PRODS:
    if not p.get('published', True): continue
    c = CAT[p['category']]; rel = [q for q in PUB if q['category'] == p['category'] and q['slug'] != p['slug']][:4]
    isP = c['type'] == 'Printer'
    rows = [('Product name', p['name']), ('Model number', p['model']), ('Category', c['title']), ('Brand', p['brand'] or CD), ('Machine type', p['type']), ('Configuration', p['config'] or CD),
            ('Print head configuration', (p['config'] or CD) if isP else 'Not applicable / ' + CD), ('Machine dimensions', CD), ('Price', p['price'] or CD), ('Availability', CD)]
    if p.get('specs'):
        rows = rows[:6] + [tuple(x) for x in p['specs']] + rows[8:]
    ld = json.dumps({'@context': 'https://schema.org', '@type': 'Product', 'name': p['name'], 'sku': p['model'], 'category': c['title'], **({'brand': {'@type': 'Brand', 'name': p['brand']}} if p['brand'] else {}), 'image': '%s/%s' % (SITE, p['image'])})
    body = ('<section class="sec"><div class="wrap pd"><div class="gal"><div class="zoom"><img id="mainimg" src="../%s" alt="%s - image placeholder" width="640" height="480"></div>'
            '<div class="thumbs">%s</div><p class="note">Placeholder image. A confirmed photo of this model will be added by the administrator.</p></div>'
            '<div><h1>%s</h1><p class="meta">Model: %s &middot; Brand: %s &middot; Category: <a href="../categories/%s.html">%s</a></p><h2>Product overview</h2><p>%s</p>'
            '<div class="acts big"><a class="btn hot" href="#" data-wa="%s">WhatsApp Enquiry</a><a class="btn" href="../enquiry.html?product=%s">Get a Quotation</a><a class="btn ghost" href="../enquiry.html?product=%s">Request Price</a><a class="btn ghost" href="../contact.html">Contact Sales Team</a></div></div></div>'
            '<div class="wrap"><h2>Technical specifications</h2><table class="spec">%s</table><h2>Applications</h2><p>%s</p><h2>Available accessories</h2><p><a href="../accessories.html">See ink, materials and spare parts</a> or ask our team.</p>'
            '<h2>Related products</h2><div class="grid">%s</div></div></section>') % (
        p['image'], e(p['name']), ''.join('<img src="../%s" alt="" loading="lazy" width="96" height="72">' % p['image'] for _ in range(3)), e(p['name']), e(p['model']), e(p['brand'] or CD), p['category'], e(c['title']),
        e(p['description'] or 'Contact us for details, specifications, pricing and availability of the %s.' % p['name']), e(p['name']), '%s', '%s', ''.join('<tr><th>%s</th><td>%s</td></tr>' % (e(a), e(b)) for a, b in rows), CD, ''.join(card(q, '../') for q in rel))
    if p.get('brochure'):
        body = body.replace(' - image placeholder', '').replace('<p class="note">Placeholder image. A confirmed photo of this model will be added by the administrator.</p>', '')
        body = body.replace('<h2>Applications</h2>', '<h2>Brochure</h2><p><a href="../%s" target="_blank" rel="noopener"><img src="../%s" alt="%s brochure" loading="lazy" style="max-width:100%%;height:auto"></a></p><h2>Applications</h2>' % (p['brochure'], p['brochure'], e(p['name'])))
    body = body.replace('%s', 'X')  # placeholders replaced below
    body = body.replace('enquiry.html?product=X', 'enquiry.html?product=' + html.escape(re.sub(r' ', '%20', p['name'])))
    w('products/%s.html' % p['slug'], page('products/%s.html' % p['slug'], '%s | %s | Debug Digital Centre (Pvt) Ltd' % (p['name'], c['title']), 'Enquire about the %s (%s). Specifications, price and availability on request.' % (p['name'], c['title']),
        body, '../', ld, p['image'], [('Products', '../products.html'), (c['title'], '../categories/%s.html' % c['slug']), (p['model'], None)]))

# ---------- sitemap / robots ----------
urls = [n for _, n in NAV] + ['enquiry.html'] + ['categories/%s.html' % c['slug'] for c in CATS] + ['products/%s.html' % p['slug'] for p in PUB]
w('sitemap.xml', '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n%s\n</urlset>' % '\n'.join('<url><loc>%s/%s</loc></url>' % (SITE, u) for u in urls))
w('robots.txt', 'User-agent: *\nAllow: /\nDisallow: /admin/\nSitemap: %s/sitemap.xml\n' % SITE)
print('Built %d categories, %d products (%d published pages)' % (len(CATS), len(PRODS), len(PUB)))

# ---------- design variants ----------
THEMES = [('lime', 'Lime Modern', 'Pale background, navy type and a lime accent with a printer illustration hero (matches your reference).'), ('cmyk', 'CMYK Print Studio', 'White paper with cyan, magenta, yellow and black process colours and a halftone hero.'),
          ('dark', 'Dark Industrial', 'Near-black with neon cyan and magenta for a high-tech machinery look.'),
          ('clean', 'Clean Corporate', 'Light and quiet with hairlines and a single blue, for a formal supplier feel.')]
def with_theme(t, name):
    return t.replace('</head>', '  <link rel="stylesheet" href="assets/css/themes/%s.css">\n  ' % name + EXTRAS_LINK % '' + '\n</head>') if '</head>' in t else t  # extras.css must come after the theme
base = RAW['index.html']
for k, n, d in THEMES: w('home-%s.html' % k, with_theme(base if k == 'lime' else base.replace(HERO_NEW, HERO_OLD), k).replace('<title>', '<meta name="robots" content="noindex"><title>', 1))
cards = ''.join('<a class="ccard dcard" href="home-%s.html"><span>%s</span><small>%s</small><small class="dlink"><b>Preview homepage</b></small></a>' % (k, n, d) for k, n, d in THEMES)
w('designs.html', page('designs.html', 'Design options | Debug Digital Centre (Pvt) Ltd', 'Homepage design options.', hero('Choose a design', 'Preview each homepage style, then apply your favourite to the whole site.') + sec('<div class="cgrid dgrid">%s</div><p class="c">To apply a style to every page, run <code>python build.py --theme cmyk</code> (or <code>lime</code>, <code>clean</code>). Delete <code>designs.html</code> and the <code>home-*.html</code> previews before launch.</p>' % cards)))
if True:
    t = sys.argv[sys.argv.index('--theme') + 1] if '--theme' in sys.argv else 'lime'
    for dp, _, fs in os.walk('.'):
        for f in fs:
            if f.endswith('.html') and not f.startswith('home-') and not dp.startswith('./admin'):
                r = '../' * dp.count(os.sep); p = os.path.join(dp, f); s = open(p, encoding='utf-8').read()
                open(p, 'w', encoding='utf-8').write(s.replace('</head>', '  <link rel="stylesheet" href="%sassets/css/themes/%s.css">\n  %s\n </head>' % (r, t, EXTRAS_LINK % r), 1))
    print('Applied theme:', t)
