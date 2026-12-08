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
| dieline-4k.png, box-4k.png, shelf-4k.png | 4K upscales (Higgsfield) the film settles on at its start, middle and end; web copies are `media/still-*.webp` |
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
ffmpeg -i video/clip1-dieline-to-carton.mp4 -i video/clip2-carton-to-shelf.mp4 -filter_complex "[0:v][1:v]concat=n=2:v=1[c];[c]fps=12,scale=1920:-2:flags=lanczos,unsharp=5:5:0.6:5:5:0.0[o]" -map "[o]" -c:v libwebp -quality 70 ../media/f/d/%03d.webp
ffmpeg -i video/clip1-dieline-to-carton.mp4 -i video/clip2-carton-to-shelf.mp4 -filter_complex "[0:v][1:v]concat=n=2:v=1[c];[c]fps=8,scale=1280:-2:flags=lanczos,unsharp=5:5:0.5:5:5:0.0[o]" -map "[o]" -c:v libwebp -quality 66 ../media/f/m/%03d.webp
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
