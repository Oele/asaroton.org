# Backlog

## Open

Emblema owns the entries below. Count each subject once, under the responsible project.
Use `Open` (accepted), `Bezig` (in progress), `Wacht` (waiting), `Controleren` (to verify)
or `Afgerond` (closed). Update the date, next step and shared index when an entry changes.
Record what is blocking a waiting item. On closure, record the verification result or reason.

- [ ] `emblema:rebuilds` — Rebuild both websites when the source projects change.
  - Source — The two Pages workflows already accept `repository_dispatch` and rebuild daily.
  - Status — Wacht, 2026-12-17. The maintainer has not decided whether to enable the triggers.
  - Next — Keep the daily builds. If approved, coordinate the triggers with the two projects and test both builds.

## Tracked by Smaltino

`smaltino:kamerlinks` covers the “Open in Smaltino” buttons on both sites. Smaltino verifies
both rooms on Android and iOS before Emblema publishes the buttons (local branch `room-links`)
and checks both live homepages.

## Done

- [x] Skeleton, home (asaroton's text; Complement figure read from `docs/spec-coverage.md`), `/calls/`
      (musivum), `/sign-in/` (lithostroton), `/help/`, `/made/`, documentation pages made at build time. 2026-12-12.
- [x] Live on GitHub Pages, 2026-12-12: custom domain asaroton.org (www redirects), certificate approved,
      Enforce HTTPS on. DNS by the maintainer. Private vulnerability reporting on; SECURITY.md added.
- [x] The repository's website field points to the site (the maintainer's yes). 2026-12-12.
- [x] `emblema:preview-fetcher` — `/preview-fetcher/` explains the oEmbed fallback (Asaroton `dbada97`, wording
      checked by asaroton: it follows one JSON oEmbed link, redirects can add requests). 2026-12-18.
