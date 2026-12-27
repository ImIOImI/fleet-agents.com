# fleet-agents.com

The marketing page for [Fleet](https://github.com/ImIOImI/claude-fleet), served at https://fleet-agents.com.

Plain static HTML/CSS — no build step. Preview locally:

```bash
python3 -m http.server 8000
```

Pushing to `main` deploys via GitHub Pages (`.github/workflows/pages.yml`). Screenshots in `assets/img/` are copied from `claude-fleet/assets/design/features/`.

## DNS

| Host | Type | Value |
|---|---|---|
| `@` | A | 185.199.108.153 |
| `@` | A | 185.199.109.153 |
| `@` | A | 185.199.110.153 |
| `@` | A | 185.199.111.153 |
| `www` | CNAME | imioimi.github.io |

Then in repo Settings → Pages, confirm the custom domain and enable **Enforce HTTPS**.
