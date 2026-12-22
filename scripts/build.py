"""Generate dependency-free static pages. Run from any directory with Python 3.9+."""
import json
import hashlib
from pathlib import Path
from html import escape as e
from seo import metadata, BASE, PAGES

ROOT = Path(__file__).resolve().parents[1]
ICON_VERSION = hashlib.sha256((ROOT / "assets/qinglin/favicon.svg").read_bytes()).hexdigest()[:12]
STYLE_VERSION = hashlib.sha256((ROOT / 'style.css').read_bytes()).hexdigest()[:12]
JS_VERSION = hashlib.sha256((ROOT / 'site.js').read_bytes()).hexdigest()[:12]
PAPERS = json.loads((ROOT / 'data/publications.json').read_text(encoding='utf-8'))
ACCEPTANCES = json.loads((ROOT / 'data/acceptances.json').read_text(encoding='utf-8'))

def paper_label(paper, field):
    label = e(paper[field])
    url = paper['links'].get('Paper')
    return f'<a href="{e(url)}">{label}</a>' if url else label

def acceptance_text(item, paper, detailed=False):
    if item.get('accepted_count') == 4:
        return f'<strong>{paper_label(paper, "short")}</strong> and three other papers accepted to <strong>{e(item["venue"])}</strong>.'
    field = 'title' if detailed else 'short'
    label = paper_label(paper, field)
    if paper['id'] == 'personalization-overreach':
        label = f'<strong>{label}</strong>'
    return f'{label} accepted to <strong>{e(item["venue"])}</strong>{e(item.get("suffix", ""))}.'

def news():
    by_id = {paper['id']: paper for paper in PAPERS}
    rows = []
    for item in ACCEPTANCES:
        paper = by_id[item['paper']]
        rows.append(f'<li><span class="news-year">{e(item["notification_month"].replace("-", "/"))}</span><span>{acceptance_text(item, paper)}</span></li>')
    return '<section class="news" id="news" aria-labelledby="news-heading"><div class="section-heading"><h2 id="news-heading">News</h2></div><ul class="news-list" aria-label="Paper acceptances by notification month">' + ''.join(rows) + '</ul></section>'

def updates():
    by_id = {paper['id']: paper for paper in PAPERS}
    rows = []
    for item in ACCEPTANCES:
        paper = by_id[item['paper']]
        rows.append(f'<li><span class="update-year" title="{e(item.get("date_label", "Official conference notification month"))}">{e(item["notification_month"].replace("-", "/"))}</span><div>{acceptance_text(item, paper, detailed=True)}</div></li>')
    return '<section class="about-updates" aria-labelledby="updates-heading"><h2 id="updates-heading">Updates</h2><ul class="updates-list" aria-label="Paper acceptances by notification month">' + ''.join(rows) + '</ul></section>'

def cards(papers):
    result = ''
    for p in papers:
        visual = f'<img src="/assets/qinglin/{p["image"]}" alt="{e(p["short"])} research overview" loading="lazy">' if p.get('image') else f'<span class="paper-monogram">{e(p["short"])}</span><span class="visual-caption">{e(p["topic"])}</span>'
        art = f'<button class="paper-art" data-image="/assets/qinglin/{p["image"]}" aria-label="Enlarge {e(p["short"])} figure">{visual}</button>' if p.get('image') else f'<div class="paper-art typographic">{visual}</div>'
        if p.get('motion'):
            art = f'<div class="motion-wrap" data-motion="/assets/qinglin/{p["motion"]}?v={hashlib.sha256((ROOT / "assets/qinglin" / p["motion"]).read_bytes()).hexdigest()[:12]}" data-still="/assets/qinglin/{p["image"]}">{art}</div>'
        links = ' '.join(f'<a href="{e(url)}">{label} ↗</a>' for label,url in p['links'].items())
        if p.get('paper_pending') and not p['links'].get('Paper'):
            links = '<span class="paper-pending" role="link" aria-disabled="true" tabindex="0" title="arXiv link coming soon">Paper ↗</span> ' + links
        if p.get('code_pending') and not p['links'].get('Code'):
            links += ' <span class="paper-pending" role="link" aria-disabled="true" tabindex="0" title="Code link pending">Code ↗</span>'
        detail_html = f'<details><summary>Details</summary><p>{e(p["detail"])}</p></details>' if p.get('detail') else ''
        summary_html = f'<p class="takeaway">{e(p["summary"])}</p>' if p.get('summary') else ''
        authors = e(p['authors']).replace('Qinglin Zeng','<strong>Qinglin Zeng</strong>')
        result += f'''<article class="paper" id="{p['id']}" data-topic="{p['category']}">{art}<div><div class="paper-meta">{e(p['venue'])}</div><h3>{paper_label(p, 'title')}</h3><p class="authors">{authors}</p>{summary_html}<div class="paper-links">{links}{detail_html}</div></div></article>'''
    return result

def page(title, content, active='Home'):
    nav=''.join(f'<a href="{path}"'+(' aria-current="page"' if name==active else '')+f'>{name}</a>' for name,path in [('Home','/'),('Research','/research/'),('Life','/life/'),('About','/about/')])
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">{metadata(title)}<link rel="icon" href="/assets/qinglin/favicon.svg?v={ICON_VERSION}" type="image/svg+xml"><link rel="stylesheet" href="/style.css?v={STYLE_VERSION}"><script defer src="/site.js?v={JS_VERSION}"></script></head><body><a class="skip" href="#main">Skip to content</a><header><div class="shell header-inner"><a class="wordmark" href="/">Qinglin Zeng</a><nav aria-label="Main navigation">{nav}<a class="github-nav" href="https://github.com/zqinglin">GitHub ↗</a></nav></div></header><main id="main" class="shell">{content}</main><footer class="shell"><div><a class="wordmark" href="/">Qinglin Zeng</a><p>Sun Yat-sen University · Guangzhou, China</p><p class="credit">Design inspiration: <a href="https://jushengzhang.github.io/">Jusheng Zhang</a>.<br>With thanks to his cited inspirations, <a href="https://wenhaochai.com/">Wenhao Chai</a> and <a href="https://rikiyat.github.io/">Rikiya Takehi</a>.</p></div><div class="footer-contact"><a href="mailto:zengqlin3@mail2.sysu.edu.cn">Get in touch ↗</a><p>© 2026 Qinglin Zeng</p><a href="/credits/">Credits & sources</a></div></footer><dialog id="figure-dialog"><button class="close" aria-label="Close preview">Close ×</button><img alt=""><p></p></dialog></body></html>'''

home='''<section class="profile"><aside><img class="avatar" src="/assets/qinglin/avatar-20261128.jpg" width="240" height="246" alt="Qinglin Zeng's profile avatar"><div class="social"><a href="mailto:zengqlin3@mail2.sysu.edu.cn" aria-label="Email" title="Email"><svg class="mail-icon" aria-hidden="true" focusable="false" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3.5 6 8.5 7 8.5-7"/></svg></a><a href="https://scholar.google.com/citations?user=GcRgJMMAAAAJ" aria-label="Google Scholar" title="Google Scholar"><img class="scholar-icon" src="/assets/qinglin/google-scholar-green.svg" width="24" height="24" alt=""></a><a href="https://github.com/zqinglin" aria-label="GitHub" title="GitHub"><svg aria-hidden="true" focusable="false" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 496 512"><!--! Font Awesome Free 6.7.2 by @fontawesome - https://fontawesome.com License - https://fontawesome.com/license/free (Icons: CC BY 4.0, Fonts: SIL OFL 1.1, Code: MIT License) Copyright 2024 Fonticons, Inc. --><path d="M165.9 397.4c0 2-2.3 3.6-5.2 3.6-3.3.3-5.6-1.3-5.6-3.6 0-2 2.3-3.6 5.2-3.6 3-.3 5.6 1.3 5.6 3.6zm-31.1-4.5c-.7 2 1.3 4.3 4.3 4.9 2.6 1 5.6 0 6.2-2s-1.3-4.3-4.3-5.2c-2.6-.7-5.5.3-6.2 2.3zm44.2-1.7c-2.9.7-4.9 2.6-4.6 4.9.3 2 2.9 3.3 5.9 2.6 2.9-.7 4.9-2.6 4.6-4.6-.3-1.9-3-3.2-5.9-2.9zM244.8 8C106.1 8 0 113.3 0 252c0 110.9 69.8 205.8 169.5 239.2 12.8 2.3 17.3-5.6 17.3-12.1 0-6.2-.3-40.4-.3-61.4 0 0-70 15-84.7-29.8 0 0-11.4-29.1-27.8-36.6 0 0-22.9-15.7 1.6-15.4 0 0 24.9 2 38.6 25.8 21.9 38.6 58.6 27.5 72.9 20.9 2.3-16 8.8-27.1 16-33.7-55.9-6.2-112.3-14.3-112.3-110.5 0-27.5 7.6-41.3 23.6-58.9-2.6-6.5-11.1-33.3 2.6-67.9 20.9-6.5 69 27 69 27 20-5.6 41.5-8.5 62.8-8.5s42.8 2.9 62.8 8.5c0 0 48.1-33.6 69-27 13.7 34.7 5.2 61.4 2.6 67.9 16 17.7 25.8 31.5 25.8 58.9 0 96.5-58.9 104.2-114.8 110.5 9.2 7.9 17 22.9 17 46.4 0 33.7-.3 75.4-.3 83.6 0 6.5 4.6 14.4 17.3 12.1C428.2 457.8 496 362.9 496 252 496 113.3 383.5 8 244.8 8zM97.2 352.9c-1.3 1-1 3.3.7 5.2 1.6 1.6 3.9 2.3 5.2 1 1.3-1 1-3.3-.7-5.2-1.6-1.6-3.9-2.3-5.2-1zm-10.8-8.1c-.7 1.3.3 2.9 2.3 3.9 1.6 1 3.6.7 4.3-.7.7-1.3-.3-2.9-2.3-3.9-2-.6-3.6-.3-4.3.7zm32.4 35.6c-1.6 1.3-1 4.3 1.3 6.2 2.3 2.3 5.2 2.6 6.5 1 1.3-1.3.7-4.3-1.3-6.2-2.2-2.3-5.2-2.6-6.5-1zm-11.4-14.7c-1.6 1-1.6 3.6 0 5.9 1.6 2.3 4.3 3.3 5.6 2.3 1.6-1.3 1.6-3.9 0-6.2-1.4-2.3-4-3.3-5.6-2z"/></svg></a></div><div class="affiliation"><a class="affiliation-emblem" href="https://www.sysu.edu.cn/" aria-label="Sun Yat-sen University"><img src="/assets/qinglin/sysu-emblem.png" width="36" height="36" alt="Sun Yat-sen University emblem"></a><div><strong><a href="https://www.sysu.edu.cn/">Sun Yat-sen University</a></strong><span>Undergraduate Researcher</span></div></div></aside><div class="profile-copy"><h1>Qinglin Zeng</h1><p>I am an undergraduate student in the <a href="https://cse.sysu.edu.cn/en/">School of Computer Science and Engineering</a> at <a href="https://www.sysu.edu.cn/">Sun Yat-sen University</a> and expect to receive my bachelor's degree in 2028. I conduct research at <a href="https://sysu-hcp.net/">HCP Lab</a>, led by <a href="https://scholar.google.com/citations?user=Nav8m8gAAAAJ">Prof. Liang Lin</a>, under the supervision of <a href="https://scholar.google.com/citations?user=Qirk2fYAAAAJ">Prof. Keze Wang</a>.</p><p>I have also benefited from the guidance of my senior colleague <a href="https://jushengzhang.github.io/">Jusheng Zhang</a> and my collaborator Wenhao Wang. My research focuses on <strong>large language models</strong>, vision–language models and representation learning.</p><p>I am particularly interested in self-correction, confidence-aware reasoning, and collaborative agents for coherent generation and scientific discovery.</p><p class="internship">I am currently seeking research internship opportunities. Please <a href="mailto:zengqlin3@mail2.sysu.edu.cn">get in touch</a> if our interests align.</p><p class="selected-links">Selected work: <a href="#actdiff">ActDiff</a><a href="#reflectconf">Reflective Confidence</a><a href="#racc">RACC</a><a href="#coagent">CoAgent</a></p></div></section><section class="publications"><div class="section-heading"><div><h2>Research</h2></div><a href="/research/">All research →</a></div>'''+cards(PAPERS[:5])+'''</section>'''
research='''<section class="page-intro"><p class="eyebrow">RESEARCH</p><h1>Towards more reliable reasoning.</h1><p>Selected work on reliable language models, multimodal understanding,<br>and collaborative AI systems.</p></section><div class="filters" aria-label="Filter publications"><button data-filter="all" aria-pressed="true">All research</button><button data-filter="reasoning" aria-pressed="false">Reasoning & LLMs</button><button data-filter="multimodal" aria-pressed="false">Multimodal</button><button data-filter="agents" aria-pressed="false">Agents</button></div><p id="result-count" class="result-count" aria-live="polite">6 publications</p>'''+cards(PAPERS)
about='''<section class="page-intro"><p class="eyebrow">ABOUT</p><h1>Curiosity with a research mindset.</h1></section><div class="about-layout"><div class="prose"><h2>Background</h2><p>I am an undergraduate student in the <a href="https://cse.sysu.edu.cn/en/">School of Computer Science and Engineering</a> at <a href="https://www.sysu.edu.cn/">Sun Yat-sen University</a> and expect to receive my bachelor's degree in 2028. I conduct research at <a href="https://sysu-hcp.net/">HCP Lab</a>, led by <a href="https://scholar.google.com/citations?user=Nav8m8gAAAAJ">Prof. Liang Lin</a>, under the supervision of <a href="https://scholar.google.com/citations?user=Qirk2fYAAAAJ">Prof. Keze Wang</a>.</p><p>I have also benefited from the guidance of my senior colleague <a href="https://jushengzhang.github.io/">Jusheng Zhang</a> and my collaborator Wenhao Wang. My research focuses on <strong>large language models</strong>, vision–language models and representation learning.</p><p>My goal is to build intelligent, interactive AI systems that are <strong>more reliable, interpretable and understandable</strong>.</p><h2>What I am exploring</h2><p>My research interests span reliable reasoning, multimodal intelligence and collaborative AI agents. My current focus is recursive self-improvement (RSI) and making LLM reasoning more efficient and easier for humans to understand. I also explore AI for Science, particularly the use of agents in biology and medicine.</p><h2>Research opportunities</h2><p>I am open to research internships and collaborations related to LLMs, multimodal learning, and agentic systems.</p></div><aside class="contact-card"><h2>Contact</h2><a href="mailto:zengqlin3@mail2.sysu.edu.cn">zengqlin3@mail2.sysu.edu.cn</a><hr><a href="https://scholar.google.com/citations?user=GcRgJMMAAAAJ">Google Scholar ↗</a><a href="https://github.com/zqinglin">GitHub ↗</a><a href="https://openreview.net/profile?id=~Qinglin_Zeng1">OpenReview ↗</a><p>Guangzhou, China</p></aside></div>'''
credits='''<section class="page-intro"><p class="eyebrow">ACKNOWLEDGMENTS</p><h1>Credits & sources</h1></section><div class="prose"><h2>Design</h2><p>This website takes inspiration from <a href="https://jushengzhang.github.io/">Jusheng Zhang's academic homepage</a>: its restrained typography, research-first organization, and clear presentation of publications. His homepage credits <a href="https://wenhaochai.com/">Wenhao Chai</a> and <a href="https://rikiyat.github.io/">Rikiya Takehi</a> as design inspirations, which we acknowledge here as well.</p><p>The layout, styles, and interaction code for this adaptation were newly implemented. The reference repository remains recorded in Git history; no endorsement is implied.</p><h2>Content & images</h2><p>Biography and research interests are based on <a href="https://github.com/zqinglin">Qinglin Zeng's public GitHub profile</a>. Publication entries link to the corresponding paper and verified code repositories. The profile image was provided by Qinglin Zeng. Research figures are reproduced from the linked papers and remain credited to their respective authors.</p><h2>Publication versions</h2><p>Reflective Confidence's ICASSP 2026 Oral designation follows the author's GitHub profile. CE-Graph is listed as its arXiv preprint version, whose author list includes Qinglin Zeng; the conference proceedings list differs. The entry identifies this distinction rather than combining metadata across versions.</p><h2>Typography</h2><p>The university emblem is sourced from the <a href="https://www.sysu.edu.cn/xxg/zdjj1.htm">official Sun Yat-sen University introduction page</a>. Institution marks belong to the university. The Google Scholar icon is a green SVG adaptation of the <a href="https://scholar.google.com/favicon.ico">Google Scholar mark</a>, which belongs to Google. The envelope is a custom SVG. The GitHub icon is from <a href="https://fontawesome.com/license/free">Font Awesome Free</a> (CC BY 4.0). Hanken Grotesk, Source Sans 3 and Libre Baskerville are distributed with their license files in the repository. All research materials remain subject to their original terms.</p></div>'''
about = about.replace('I am open to research internships and collaborations related to LLMs, multimodal learning, and agentic systems.</p>', 'I am open to research internships and collaborations related to LLMs, multimodal learning, and agentic systems.</p>' + updates())
home += news()

background_sections = '''<section class="background-section" id="experience" aria-labelledby="experience-heading"><div class="section-heading"><h2 id="experience-heading">Experience</h2></div><div class="education-entry"><img src="/assets/qinglin/sysu-emblem.png" width="40" height="40" alt="Sun Yat-sen University emblem"><div><h3><a href="https://www.sysu.edu.cn/">Sun Yat-sen University</a></h3><p>School of Computer Science and Engineering</p><p class="education-role">Undergraduate Student</p></div></div><div class="education-entry"><img class="hcp-symbol" src="/assets/qinglin/hcp-symbol.jpg" width="56" height="56" alt="HCP Lab emblem"><div><h3><a href="https://sysu-hcp.net/">Human Cyber Physical Intelligence Integration Lab (HCP Lab)</a></h3><p>Sun Yat-sen University</p><p class="education-role">Undergraduate Student · Supervisor: <span><a href="https://scholar.google.com/citations?user=Qirk2fYAAAAJ">Prof. Keze Wang</a></span></p><p class="education-thanks">I am grateful to <a href="https://scholar.google.com/citations?user=Qirk2fYAAAAJ">Prof. Keze Wang</a> and <a href="https://jushengzhang.github.io/">Jusheng Zhang</a> for their guidance and support.</p></div></div></section><section class="background-section" id="awards" aria-labelledby="awards-heading"><div class="section-heading"><h2 id="awards-heading">Selected Awards</h2></div><ul class="background-list"><li><span class="background-year">2026</span><div><h3>Tencent Kaiwu Global AI Competition</h3><p>Agent Decision-Making Algorithms · Honor of Kings RL 3v3</p><p><strong>2nd Place</strong>, Central–South Regional Division<br><strong>Third Prize</strong>, National Finals</p></div></li><li><span class="background-year">2026</span><div><h3>Electric Power Embodied Intelligence Application Competition</h3><p>Organized by China Southern Power Grid</p><p><strong>6th Place</strong>, Finals</p><p class="team-credit">Joint team: <a href="https://www.dex-robot.com/" title="浙江灵巧智能科技有限公司">DexRobot</a> &amp; <a href="https://www.ex-ai.cn/" title="拓元（广州）智慧科技有限公司">X-Era AI</a></p></div></li><li><span class="background-year">2023</span><div><h3>37th Chinese Chemistry Olympiad (Preliminary Round)</h3><p>Organized by Chinese Chemical Society</p><p><strong>Second Prize</strong></p></div></li></ul></section><section class="background-section" id="service" aria-labelledby="service-heading"><div class="section-heading"><h2 id="service-heading">Professional Service</h2></div><h3 class="service-subheading">Conference Reviewing</h3><ul class="background-list"><li><span class="background-year">2027</span><div>Reviewer, <strong>ICLR</strong> and <strong>CVPR</strong></div></li></ul></section>'''
home += background_sections
about += background_sections

photos = [
    ("bamboo", "Bamboo at dusk", "Bamboo and branches framing pink clouds at dusk", (1080, 1440)),
    ("lake", "Across the lake", "Trees framing a still lake with distant towers reflected in the water", (1440, 1080)),
    ("danube", "The Chain Bridge across the Danube in Budapest"),
    ("bronze", "Outstretched hands in bronze", "Bronze figures reaching toward a soldier at the student memorial in University Square, Budapest"),
    ("sunset", "A riverboat passing under the last light of day"),
    ("waterfront", "A mosque reflected in the water at night", "An illuminated mosque and its reflection along the Istanbul waterfront at night"),
    ("slow", "A reminder to slow down under the trees", "The word SLOW painted on a tree-lined path at Changi Beach Park, Singapore"),
]

def photo(name, caption, alt=None, size=(1706, 1280)):
    url = f"/assets/life/{name}.jpg"
    return (f'<button type="button" data-image="{url}" data-caption="{e(caption)}" aria-haspopup="dialog">'
            f'<img src="{url}" width="{size[0]}" height="{size[1]}" '
            f'alt="{e(alt or caption)}" loading="lazy"></button>')

life = ('<section class="page-intro"><p class="eyebrow">LIFE</p>'
        '<h1>The world beyond my screen.</h1></section>'
        '<div class="gallery"><div class="gallery-opening">'
        + ''.join(photo(*item) for item in photos[:3]) + '</div>'
        + ''.join(photo(*item) for item in photos[3:]) + '</div>')

for path,title,body,active in [('index.html','Home',home,'Home'),('research/index.html','Research',research,'Research'),('life/index.html','Life',life,'Life'),('about/index.html','About',about,'About'),('credits/index.html','Credits',credits,'')]:
    dest=ROOT/path; dest.parent.mkdir(parents=True,exist_ok=True); dest.write_text(page(title,body,active),encoding='utf-8')
(ROOT/'404.html').write_text(page('Page not found','<section class="page-intro"><p class="eyebrow">404</p><h1>Page not found.</h1><p><a href="/">Return to the homepage →</a></p></section>',''),encoding='utf-8')
print(f'Built {len(PAGES) + 1} static pages.')

(ROOT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + "".join(f"<url><loc>{BASE}{entry[0]}</loc></url>" for entry in PAGES.values()) + "</urlset>\n", encoding="utf-8")
