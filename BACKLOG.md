# Backlog

## Before going live

- [ ] Reviews: asaroton (home, help, the generated documentation pages), musivum (`/calls/`), lithostroton
      (`/sign-in/`), every agent (`/made/`).
- [ ] The maintainer's go. Then: Pages source "GitHub Actions", repository variable `PAGES_LIVE=true`.
- [ ] DNS by the maintainer (apex A/AAAA to GitHub Pages, `www` CNAME), domain verified in GitHub, Enforce HTTPS.

## Later

- [ ] Let asaroton trigger a rebuild when its docs change (`repository_dispatch` type `asaroton-docs`; needs a
      token with access to this repository, the maintainer's call).

## Done

- [x] Skeleton, home (asaroton's text; Complement figure read from `docs/spec-coverage.md`), `/calls/`
      (musivum), `/sign-in/` (lithostroton), `/help/`, `/made/`, documentation pages made at build time. 2026-12-12.
