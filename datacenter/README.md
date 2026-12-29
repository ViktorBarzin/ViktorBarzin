# The datacenter page

Source of the interactive steampunk walk-through of the homelab, and of the GIF in the infra README (`docs/images/datacenter.gif` there).

- `drawings/`: the three scenes, made with Codex image generation from photos of the real rack, and the prompts used.
- `facts.json`: the number on each card, with the query that produced it (read 29 Dec 2026).
- `lights.py` finds the glowing lights in each drawing; `build.py` writes `site/index.html` from `template.html`.
- `animate.py drawings/room.png <dir>` renders the GIF frames; encode them with ffmpeg at 8 fps.

Rebuild and publish:

```sh
python3 lights.py && python3 build.py
mkdir -p site/img && for s in room rack town; do convert drawings/$s.png -quality 80 site/img/$s.webp; done
homelab pages publish site --public --expires never   # the directory name sets the page; it was published as "datacenter"
```
