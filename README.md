# Viktor Barzin

Production engineer at Meta, London. I run a homelab of 100+ services on Kubernetes, managed as code and looked after by agents, and I contribute back to the open-source projects it runs on.

[viktorbarzin.me](https://viktorbarzin.me) · [LinkedIn](https://www.linkedin.com/in/viktor-barzin) · [me@viktorbarzin.me](mailto:me@viktorbarzin.me) · [Forgejo](https://forgejo.viktorbarzin.me/viktor), where most of my work lives

## The homelab

Two homes, Sofia and London, one cluster. Family and friends use it every day.

| Layer | What runs it |
|---|---|
| Hardware | Dell R730 with an NVIDIA T4 in Sofia, a standby node in London that runs key apps while Sofia is down |
| Virtualisation | Proxmox |
| Cluster | 6-node Kubernetes, Calico, Traefik |
| Changes | OpenTofu through Terragrunt, one encrypted state per stack, applied by Woodpecker |
| Builds | GitHub Actions to ghcr.io |
| Secrets and sign-in | Vault, Authentik |
| Edge | Cloudflare, CrowdSec, Headscale |
| Watching | Prometheus, Grafana, Loki, Uptime Kuma |

All of it is in [infra](https://github.com/ViktorBarzin/infra): every service is a stack, every change is a commit.

### What runs there

- **Photos and files:** Immich, Nextcloud, Paperless, Stirling PDF
- **Home:** Home Assistant in both homes, Frigate cameras, Homebox, Tandoor recipes
- **Passwords and identity:** Vaultwarden, Vault, Authentik
- **Media:** Navidrome, Audiobookshelf, Calibre, Stremio with NVIDIA transcoding
- **Productivity:** Linkwarden, Excalidraw, Actual Budget, ntfy, a mail server
- **Development:** Forgejo, Woodpecker, local LLMs on the GPU through llama.cpp

### Agents that run it

Alerts and issues go to Claude agents that find the root cause and land the fix as a Terraform commit, or ask me one question when they can't. These are the tools they use, which you can use too:

- [claude-memory-mcp](https://github.com/ViktorBarzin/claude-memory-mcp): memory for Claude across sessions and machines
- [browser-bridge](https://github.com/ViktorBarzin/browser-bridge): lets an agent drive the Chrome you are sitting at
- [agentmd](https://github.com/ViktorBarzin/agentmd): see, check and edit AGENTS.md, CLAUDE.md and skills

## Open source

Fixes I sent upstream to software the homelab runs on:

- **authentik**: [serve the simplified flow executor to old WebKit](https://github.com/goauthentik/authentik/pull/25247), [only join source subtypes that can render a login button](https://github.com/goauthentik/authentik/pull/25238)
- **keel**: [opt-in tag polling after the running tag](https://github.com/keel-hq/keel/pull/943)
- **pi-subagents**: [fix fleet steer routing for in-process workflow children](https://github.com/nicobailon/pi-subagents/pull/1218)

## Projects

- [infra](https://github.com/ViktorBarzin/infra): the whole homelab as code
- [app-stack](https://github.com/ViktorBarzin/app-stack): shared packages and template for my web apps (TanStack Start, Bun, Drizzle, Authentik)
- [terminal-lobby](https://github.com/ViktorBarzin/terminal-lobby): tmux sessions in the browser, isolated per user, aware of Claude sessions
- [ha-fleet-manager](https://github.com/ViktorBarzin/ha-fleet-manager): enroll, watch and update Home Assistant boxes at client sites
- [wifi](https://github.com/ViktorBarzin/wifi): device registry for both homes: Wi-Fi roles, Headscale ACLs, address inventory
