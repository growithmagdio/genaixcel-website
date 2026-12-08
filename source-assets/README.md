# Source assets

Not loaded by the website; kept as masters for edits, reels and future regenerations.
All made on Higgsfield (images: GPT Image 2.6, videos: Kling 3.0 pro, 5 s, no sound).

## images/
| File | Used for |
|---|---|
| box.png | Finished ZEST carton on plinth (end frame of clip 1, start frame of clip 2) |
| dieline.png | Flat ZEST dieline (start frame of clip 1, 3D carton panel textures) |
| shelf.png | Full ZEST range on shelf (end frame of clip 2, gallery crops) |
| ink.png | CMYK ink macro (About section) |
| label-lime.png, label-mango.png, label-berry.png | Flat can labels wrapped on the 3D can in the hero |
| chips.png, sauce.png, tub.png, cone.png, pharma.png, care.png | Gallery cards |

## video/
| File | What it is |
|---|---|
| clip1-dieline-to-carton.mp4 | Kling 3.0: start = dieline.png, end = box.png |
| clip2-carton-to-shelf.mp4 | Kling 3.0: start = box.png, end = shelf.png |
| hero-film-master-1920.mp4 | Both clips joined (10 s); hero scroll frames are extracted from this |
| hero-film-web-1280.mp4 | Web/reel version of the hero film |
| site-preview-scroll.mp4 | Screen recording scrolling through the redesigned site |

## Rebuild the scroll frames
```
ffmpeg -i video/hero-film-master-1920.mp4 -vf "fps=12,scale=1280:-2" -c:v libwebp -quality 72 ../media/f/d/%03d.webp
ffmpeg -i video/hero-film-master-1920.mp4 -vf "fps=8,scale=960:-2"  -c:v libwebp -quality 68 ../media/f/m/%03d.webp
```
If the frame count changes, update `N` in index.html (121 desktop / 81 mobile).

ZEST, CALMERA and LUMA are invented demo brands.

## Other files
- `genaixcel-3d-site.zip`: the deploy-ready site folder as a single download.
- `video/concat-list.txt`: join the two clips into the master film:
  `ffmpeg -f concat -safe 0 -i concat-list.txt -vf "scale=1920:1072,setsar=1" -c:v libx264 -crf 18 -an hero-film-master-1920.mp4`

## ../tools/
Playwright scripts (expect the site served at http://localhost:8765):
- `screenshots.py`: desktop and mobile screenshots of every section.
- `record-preview.py`: records the scroll-through preview video.
