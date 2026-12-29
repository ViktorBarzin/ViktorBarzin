"""Build site/index.html from template.html, facts.json and lights.json."""
import json
from pathlib import Path

ROOT = Path(__file__).parent
facts = json.loads((ROOT / "facts.json").read_text())

# First-person voice and a few wording fixes; numbers stay as verified.
TEXT = {
    "alert-fixer": "An AI agent that picks up every firing alert, finds the root cause and lands the fix as code, or asks me one precise question.",
    "issue-responder": "An AI agent that takes each issue marked 'broken' on my tracker, investigates, ships a fix and closes it, or hands it to me.",
    "family": "The people who use all of this every day: photos, passwords, TV, documents and two smart homes.",
    "on-call": "I build and run all of it. The agents fix what they can and message me only for a decision or a wall.",
    "cabinet": "A wall cabinet in Sofia that holds the server, the UPS and the network gear. Step inside.",
    "r730": "The one physical server: a 22-core Xeon E5-2699 v4 with 272 GB of RAM and seven disks.",
    "devvm": "The shared development machine where I and my AI coding agents work, each user in their own account.",
    "windows-vm": "A Windows desktop that agents can drive, for the few jobs that only run on Windows.",
    "london": "A Dell Precision in my London flat, joined over WireGuard, that can wake and run the most-needed apps while the Sofia server is off.",
    "nextcloud": "Shared family calendars, contacts and files, in place of Google's.",
    "tv": "My own live TV app: it finds working streams for each channel, repairs broken ones by itself, and plays on the family's TVs.",
    "wrongmove": "My London flat-search app: it collects listings, adds floor area, prices and travel times, and alerts on good matches.",
    "forgejo": "My Git server: code, issues and the tracker the AI agents work from, mirrored to GitHub.",
}
NUMBER = {"stremio": None}
TITLE = {"tv": "tv"}
for k, v in TITLE.items():
    facts[k]["title"] = v
for k, v in TEXT.items():
    facts[k]["what"] = v
for k, v in NUMBER.items():
    facts[k]["number"] = v
facts = {k: {f: v[f] for f in ("title", "what", "number", "link")} for k, v in facts.items()}

# Hotspots: [card id, x0, y0, x1, y1] in drawing pixels (1536 x 1024). Later ones sit on top.
HOTSPOTS = {
    "room": [
        ["cabinet", 455, 80, 1000, 470], ["nvidia-t4", 740, 340, 875, 415], ["ups", 620, 470, 910, 630],
        ["alert-fixer", 220, 100, 450, 330], ["woodpecker", 1000, 90, 1460, 480], ["kubernetes", 50, 330, 500, 570],
        ["issue-responder", 40, 480, 460, 690], ["vault", 20, 690, 470, 960], ["opentofu", 370, 780, 700, 1015],
        ["authentik", 700, 620, 960, 900], ["crowdsec", 960, 560, 1190, 920], ["family", 1250, 250, 1536, 490],
        ["on-call", 1220, 500, 1536, 1000],
    ],
    "rack": [
        ["r730", 40, 900, 1500, 1024], ["k8s-vms", 230, 100, 1250, 400], ["gpu-passthrough", 420, 280, 610, 440],
        ["proxmox", 30, 390, 430, 640], ["opnsense", 30, 640, 410, 960], ["devvm", 450, 450, 1020, 670],
        ["windows-vm", 1030, 450, 1250, 670], ["storage", 420, 680, 1250, 900], ["london", 1250, 80, 1536, 600],
    ],
    "town": [
        ["immich", 80, 80, 430, 330], ["paperless", 440, 80, 790, 330], ["nextcloud", 800, 80, 1110, 330],
        ["vaultwarden", 1120, 80, 1510, 330], ["home-assistant", 90, 340, 430, 555], ["frigate", 450, 340, 790, 555],
        ["stremio", 800, 340, 1100, 555], ["tv", 1120, 340, 1510, 555], ["navidrome-audiobookshelf", 50, 560, 430, 765],
        ["forgejo", 450, 560, 800, 765], ["monitoring", 810, 560, 1120, 765], ["traefik", 1140, 560, 1510, 765],
        ["postgres", 70, 770, 430, 1024], ["llm", 440, 770, 770, 1024], ["agents-hq", 780, 770, 1120, 1024],
        ["wrongmove", 1130, 770, 1510, 1024],
    ],
}
ZOOM = {"cabinet": ["rack", "Step inside the rack"], "k8s-vms": ["town", "Walk into the cluster town"]}

data = {
    "facts": facts,
    "hotspots": HOTSPOTS,
    "zoom": ZOOM,
    "lights": json.loads((ROOT / "lights.json").read_text()),
}
missing = {h[0] for hs in HOTSPOTS.values() for h in hs} - facts.keys()
assert not missing, missing
html = (ROOT / "template.html").read_text().replace("/*DATA*/", json.dumps(data, ensure_ascii=False))
(ROOT / "site").mkdir(exist_ok=True)
(ROOT / "site" / "index.html").write_text(html)
print("ok", len(html))
