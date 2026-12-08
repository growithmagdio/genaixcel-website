# genaixcel-website

Premium 3D cinematic redesign of [genaixcel.com](https://www.genaixcel.com) — prepress & packaging, Coimbatore.

## What's inside
- Opening: black GENAIXCEL intro loader, then a three.js 3D ZEST can that spins and switches colourway (lime mint, mango chilli, wild berry) as you scroll, styled after premium soda-brand sites
- `index.html` — the whole site (HTML, CSS, JS in one file)
- `media/f/d/` and `media/f/m/` — scroll-scrubbed hero film frames (desktop 121, mobile 81), made with Higgsfield (Kling 3.0)
- `media/label-*.webp` — wrap-around can labels for the 3D can hero (Higgsfield)
- `media/tex-*.webp` — panel textures for the live three.js folding carton
- `media/pack-*.webp`, `media/ink.webp`, `media/dieline.webp` — gallery and section visuals (AI concept renders; ZEST, CALMERA, LUMA are demo brands)
- `vendor/` — three.js r158 and Lenis 1.1.13 (served locally, no CDN needed)

## Run locally
Any static server works, e.g. `python3 -m http.server` then open http://localhost:8000

## Deploy
Static site, no build step. Point Cloudflare Pages / Vercel / Netlify at the repo root (build command: none, output directory: `/`).

## To wire up before launch
- Enquiry form currently opens the visitor's email app; connect it to the live form backend.
- AI artwork review, concept image generation and the "Ask Genaixcel AI" chat link to the live genaixcel.com tools until their APIs are connected.
