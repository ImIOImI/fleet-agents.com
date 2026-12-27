# fleet-agents.com landing page — design

## Goal
A single public page at https://fleet-agents.com explaining what Fleet (the
`claude-fleet` desktop app) does and why it's useful, driving visitors to
download it.

## Hosting
- New public repo `ImIOImI/fleet-agents.com`, deployed to GitHub Pages by a
  GitHub Actions workflow (`actions/upload-pages-artifact` + `actions/deploy-pages`).
- `CNAME` file containing `fleet-agents.com`.
- DNS (owner's step): apex A records 185.199.108.153, 185.199.109.153,
  185.199.110.153, 185.199.111.153; `www` CNAME → `imioimi.github.io`;
  then enable "Enforce HTTPS".

## Tech
Hand-written static site, no build step: `index.html`, `styles.css`,
`assets/` (screenshots copied from `claude-fleet/assets/design/`). The only
JavaScript is optional progressive enhancement: highlight the download that
matches the visitor's OS. The page must work fully without JS.

## Positioning
Agent-neutral. Headline: "Command a fleet of AI coding agents — from one
window." Benefits talk about "agents", not "Claude". Exactly one place, the
"Works with your agent" section, states that Claude Code has full
integration today (live cost/token/context telemetry, plan-usage tracking)
and that any other terminal agent (Codex, Gemini CLI, Aider, …) runs in the
same sandboxed workspaces. No telemetry claims for non-Claude agents.

## Sections (top to bottom)
1. **Hero:** headline, one-line subhead, primary **Download** button
   (→ `https://github.com/ImIOImI/claude-fleet/releases/latest`), secondary
   **View on GitHub**, landing screenshot.
2. **The problem:** one agent session is easy; supervising 3–6 in parallel
   without losing track of what each is doing or spending is not.
3. **Benefits grid:** six cards, each with a "why it matters" line and a
   screenshot: parallel fleet; Docker sandbox per agent; persistent expert
   workspaces (pause/resume); live cost/token/context telemetry; plan-usage
   budget gauge; Committee orchestration.
4. **Works with your agent:** the compatibility note above.
5. **Local-first & private:** runs on your machine against your Docker
   daemon, credentials in the OS keychain, no cloud, no telemetry.
6. **Loadouts:** installable skill/config packs, link to the
   `claude-fleet-loadouts` repo.
7. **Get started:** requirements (Docker; an agent CLI/account), downloads
   for Windows (.exe), macOS (.dmg), Linux (AppImage), all via the
   releases page; footer.

## Look
Dark-first console aesthetic matching the app, light palette via
`prefers-color-scheme`. Responsive to ~360px wide. Semantic HTML,
alt text on every screenshot, visible focus states, Open Graph + Twitter
card meta so shared links preview well.

## Known constraint
All current GitHub Releases are drafts, so `/releases/latest` 404s until
the owner publishes one. The link is still correct and will start working
on the first published release. The site work does not publish releases.

## Verification
- Local preview served over HTTP and viewed at desktop and ~390px widths.
- HTML validation (no errors).
- Link check: every internal asset resolves; external links are well-formed.
- After deploy: Pages build succeeds; site loads at the github.io URL.
