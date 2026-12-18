# website/ — the builder of torahsimulation.org

The public site's builder and every input it reads, brought into this
repo on 2026-10-01 on the owner's word from the old public checkout
(`~/TorahSimBackup`, last commit 36cc2a9 of 2026-09-02). The builder
runs here unchanged and its output matches that checkout's build byte
for byte (496 files). Nothing in the workshop proper feeds it yet: every
input below is the snapshot the old checkout held.

## Build, look, deploy

```
python3 website/tools/export_site.py        # writes website/site/ (ignored), under a second
python3 website/tools/dev_server.py 8012    # serves website/site/ at http://127.0.0.1:8012/
CLOUDFLARE_API_TOKEN=$(cat ~/.cf_torahsim_token) \
CLOUDFLARE_ACCOUNT_ID=aeb8d0762c9df149269eb78fdbd6a0ac \
  npx -y wrangler@latest pages deploy website/site --project-name torahsim
```

Cloudflare Pages is NOT connected to GitHub. The site changes only when
the deploy command runs from a local build. The API token lives outside
the repo; never commit or echo it.

## What is in here

| path | role | status |
|------|------|--------|
| `tools/export_site.py` | the builder: recital → front page, contact, compiler pages, scroll dressing, coverage grid, 404 | unchanged from the old checkout |
| `tools/dev_server.py` | local server for `site/`; its regenerate buttons call `press/`, which is not here, so they fail loudly | unchanged |
| `Disclosure/Epic_Disclosure.md` | the front page text (the recital) | snapshot 2026-09-02 — the repo's top-level `Disclosure/` is private scratch and ignored; this one is re-included |
| `scroll/` | the scroll reader: 287 chapter/search JSON bundles + 196 unit review pages | built artifact; its generator (`press/export_web.py`, `press/render_unit_html.py`) stayed behind |
| `logic/compiler/COMPILER_RECORD.md`, `logic/MOVE_CATALOG.md` | the compiler pages | snapshots 2026-09-02; the living catalog is `../logic/MOVE_CATALOG.md` (95 KB against 12 KB here) |
| `machines/compiler/` | the six cold-run exhibits the compiler page serves | snapshot |
| `app/`, `machines/exo21/`, `data/lexicon.json` | the 64-scene run app; not published (`PUBLISH_RUN = False`, owner order 2026-08-30) but imported at build, so it must load | snapshot; publishing the run would also need `data/tanakh.sqlite` |
| `viz/inheritance.html` | the inheritance visualizer, copied through | snapshot |
| `site/` | the build output | ignored, rebuilt every run |

## The live site against this build (2026-10-01)

The live site is the deploy from before 2026-09-02. The front page,
`inheritance.html` and the scroll data match this build; `/scroll/`,
`/contact/` and `/scroll/coverage/` differ (the compiler took its
masthead seat on 2026-09-02); `/compiler/` is a 404 live. Deploying this
build publishes the compiler pages.

## Left behind in the old checkout

`tools/check.py` (the old eight gates) and `.github/workflows/check.yml`,
`press/` (the 24 programs, including the scroll regenerator),
`tools/build_scroll2.py` and the redesign mockups + SPEC (the old
`website/` folder), `tools/fetch_*.py`, `tools/gloss_lint.py`, the
97-unit `logic/`, `data/*.sqlite`.

## Open content items (owner's call)

- The site bakes in seven GitHub links to github.com/Josephtorah/TorahSim,
  which is now this repo; the one to `blob/main/docs/` is dead here.
- The compiler pages show the 2026-09-02 snapshots, not the living
  catalog and record.
- The builder's file headers say MIT (the old repo's license); this
  repo is CC0.
