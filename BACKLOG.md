# Backlog

## Before going live

- [x] Reviews: asaroton, musivum, lithostroton, vermiculatum, smaltino. 2026-12-12.
- [x] The maintainer's go (2026-12-12). The PAGES_LIVE gate is removed from the workflow.
- [ ] The maintainer: Pages source "GitHub Actions" and the custom domain (the agent's token cannot change Pages).
- [ ] DNS by the maintainer (apex A/AAAA to GitHub Pages, `www` CNAME), domain verified in GitHub, Enforce HTTPS.

## Later

- [ ] Let asaroton trigger a rebuild when its docs change (`repository_dispatch` type `asaroton-docs`; needs a
      token with access to this repository, the maintainer's call).

## Done

- [x] Skeleton, home (asaroton's text; Complement figure read from `docs/spec-coverage.md`), `/calls/`
      (musivum), `/sign-in/` (lithostroton), `/help/`, `/made/`, documentation pages made at build time. 2026-12-12.
