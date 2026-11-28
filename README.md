# Qinglin Zeng — academic homepage

Static English academic website for Qinglin Zeng, Sun Yat-sen University.

## Preview

Run `python -m http.server 8000 --bind 127.0.0.1` in this directory, then open http://127.0.0.1:8000.

## Edit

- `data/publications.json`: titles, authors, venues, summaries, figures, and verified paper/code URLs.
- `scripts/build.py`: biography, page structure, contact information, and credits.
- `style.css`, `site.js`: newly implemented presentation and interactions.
- `assets/qinglin/`: GitHub avatar and credited research figures.

Run `python scripts/build.py` after editing content. Generated HTML is committed alongside its source so hosting needs no build dependencies. Python uses only its standard library for generation.

## Publish

Publish the generated files at the root of a static host. For the user's GitHub homepage, create/use `zqinglin/zqinglin.github.io`, add that repository as `origin`, and push only when ready. Configure GitHub Pages to deploy from the desired branch and `/ (root)`. `.nojekyll` is included. Root-relative paths assume a root domain, not a project subpath. No deployment or push was performed by the migration.

The reference remote is named `upstream` to avoid accidental pushes to the original author's repository. Its history preserves the original site; old personal pages and media were removed from the working tree.

## Provenance

Design inspiration: [Jusheng Zhang](https://jushengzhang.github.io/), with acknowledgment of his cited inspirations Wenhao Chai and Rikiya Takehi. See the visible Credits page and `docs/sources.md`. No site-wide license was found in the reference checkout, so this adaptation uses newly implemented HTML/CSS/JS; inherited font files retain their original license files. No permission to reuse research material beyond its original terms is implied.

No analytics, tracking endpoint, cookies, or third-party runtime scripts are included.

## Verification

Verified at 1440px, 390px and 320px across five pages, plus the 2264px wide-screen layout. Local references, loaded images, filters and URL persistence, expandable details, figure modal and Escape were checked. All 10 paper/code URLs returned HTTP 200 on 2026-11-27. See `docs/link-check.json`. Hanken Grotesk is the primary font; original OFL licenses are retained.

- `data/acceptances.json`: acceptance-only News. `edition_year` is the conference edition year; no notification dates are inferred. Run the generator after changes.
