# genaixcel-website

Premium 3D cinematic redesign of [genaixcel.com](https://www.genaixcel.com) — prepress & packaging, Coimbatore.

## What's inside
- Opening: black GENAIXCEL intro loader, then a three.js 3D ZEST can that spins and switches colourway (lime mint, mango chilli, wild berry) as you scroll, styled after premium soda-brand sites
- `index.html` — the whole site (HTML, CSS, JS in one file)
- `media/f/d/` and `media/f/m/` — scroll-scrubbed hero film frames (desktop 121, mobile 81), made with Higgsfield (Kling 3.0)
- `media/label-*.webp` — wrap-around can labels for the 3D can hero (Higgsfield)
- `media/tex-*.webp` — panel textures for the live three.js folding carton
- `media/pack-*.webp`, `media/ink.webp`, `media/dieline.webp` — gallery and section visuals (AI concept renders; ZEST, CALMERA, LUMA are demo brands)
- `vendor/` — a trimmed three.js r158 build (only the classes the site uses) and Lenis 1.1.13, served locally
- `_headers` (Cloudflare Pages / Netlify) and `vercel.json` — long-term caching for `media/` and `vendor/`

## Run locally
Any static server works, e.g. `python3 -m http.server` then open http://localhost:8000

## Deploy
Static site, no build step. Point Cloudflare Pages / Vercel / Netlify at the repo root (build command: none, output directory: `/`).

## To wire up before launch
- Enquiry form currently opens the visitor's email app; connect it to the live form backend.
- AI artwork review, concept image generation and the "Ask Genaixcel AI" chat link to the live genaixcel.com tools until their APIs are connected.

## Performance notes
- Scripts load with `defer`; the intro shows instantly from plain HTML/CSS.
- The hero waits only for the first can label; the other two load in the background.
- The 121 film frames start downloading only when the film is near, or once the page is idle after the intro.
- Rebuild the trimmed three.js after using a new class: add it to `tools/three-entry.js`, then
  `npx esbuild tools/three-entry.js --bundle --minify --format=iife --global-name=THREE --outfile=vendor/three.custom.min.js`
- `tools/perf-check.py` measures load on a throttled 4G connection (site served at http://localhost:8765).
