"""Search metadata for the public academic homepage."""
import json
from html import escape
BASE = "https://zqinglin.github.io"
PAGES = {
    "Home": ("/", "Qinglin Zeng | Sun Yat-sen University | HCP Lab", "Qinglin Zeng is an undergraduate student at Sun Yat-sen University and a researcher at HCP Lab. Research in reliable reasoning, multimodal intelligence and AI agents."),
    "Research": ("/research/", "Research & Publications | Qinglin Zeng", "Research and publications by Qinglin Zeng on reliable reasoning, large language models, multimodal intelligence and collaborative AI agents."),
    "Life": ("/life/", "Life | Qinglin Zeng", "The world beyond my screen. Travel photographs by Qinglin Zeng."),
    "About": ("/about/", "About Qinglin Zeng | Sun Yat-sen University", "About Qinglin Zeng: undergraduate at Sun Yat-sen University, HCP Lab, advised by Prof. Keze Wang. Research interests, publications, awards and contact information."),
    "Credits": ("/credits/", "Credits & Sources | Qinglin Zeng", "Design acknowledgments, content sources and attribution for Qinglin Zeng's academic homepage.")
}
def metadata(page):
    if page not in PAGES:
        return '<title>Page not found | Qinglin Zeng</title><meta name="robots" content="noindex">'
    path, title, description = PAGES[page]
    url = BASE + path
    tags = [f'<title>{escape(title)}</title>', f'<meta name="description" content="{escape(description, quote=True)}">', f'<link rel="canonical" href="{url}">', '<meta name="author" content="Qinglin Zeng">', '<meta property="og:type" content="website">', '<meta property="og:site_name" content="Qinglin Zeng">', f'<meta property="og:title" content="{escape(title, quote=True)}">', f'<meta property="og:description" content="{escape(description, quote=True)}">', f'<meta property="og:url" content="{url}">']
    if page in ("Home", "About"):
        person = {"@type":"Person", "@id":BASE+"/#person", "name":"Qinglin Zeng", "url":BASE+"/", "affiliation":{"@type":"CollegeOrUniversity", "name":"Sun Yat-sen University", "url":"https://www.sysu.edu.cn/"}, "sameAs":["https://github.com/zqinglin", "https://scholar.google.com/citations?user=GcRgJMMAAAAJ", "https://openreview.net/profile?id=~Qinglin_Zeng1"]}
        data = {"@context":"https://schema.org", "@type":"ProfilePage", "url":url, "name":title, "mainEntity":person}
        tags.append('<script type="application/ld+json">'+json.dumps(data,ensure_ascii=False).replace('<','\u003c')+'</script>')
    return ''.join(tags)
