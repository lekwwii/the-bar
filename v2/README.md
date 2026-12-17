# THE BAR. / Design preview

This is a parallel, static prototype on `redesign-v2`. The current public homepage and ../assets are unchanged. Keep the existing root assets available when viewing the preview.

## Run locally

From the repository root, run `python3 -m http.server 8080 --bind 127.0.0.1` and open [Czech](http://127.0.0.1:8080/v2/) or [English](http://127.0.0.1:8080/v2/en/). No build or npm install is needed to view the committed pages.

## Edit

- Edit the two languages together in `_src/content.py`, and the shared structure in `_src/build.py`. Do not hand-edit the generated HTML.
- From the root run `python3 -B v2/_src/build.py` and `python3 -B v2/_src/check.py` (Python 3.9+). Commit the generated HTML with its source.
- Edit `style.css` for responsive layouts, brand tokens and type. Four designer-supplied SVGs are used unchanged. The icon places the R mark on a square sapphire background. The trial fonts are Bodoni Moda and Jost, served locally with their OFL notices.
- `site.js` covers the dropdown, mobile dialog, video controls, event previews and email draft. The desktop master is a 1080 × 608 picture centered in a 1080 × 1920 frame. If replaced with a true 16:9 export, remove the extra width on .film video.wide. The portrait master fills its frame. Stills in media are from these masters.
- The draft uses mailto, with a copyable fallback. Changing language keeps the selected event type, not free text. No details are sent to a server, and no tracking or storage is added.

## Before launch

Keep noindex in the prototype. Check mobile Safari and desktop browsers, keyboard navigation, reduced motion, autoplay fallback, switching language and opening the draft. Confirm photos, client credits, event details, contact details, menu and type. Agree on pricing rules before adding a calculator. Integrate and test the actual lead endpoint, consent, privacy information, analytics, URL redirects, canonical links and sitemap separately. This directory is not a replacement for production yet.
