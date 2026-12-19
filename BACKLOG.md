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
- [ ] `emblema:musivum-1.14.1` — `/calls/` at LiveKit v1.14.1.
  - Source — Musivum took v1.14.1 over on 2026-12-18; Asaroton carries it since 2026-12-19 (`b060c62`,
    Musivum `dbe1099`). The version line, the 20 checks, the bad-network runs and a lab row are updated.
  - Status — Wacht, 2026-12-19. Musivum measures the CPU under load at v1.14.1 again.
  - Next — Replace the load results (still v1.14.0) once Musivum's port status has them.

## Done

- [x] Skeleton, home (asaroton's text; Complement figure read from `docs/spec-coverage.md`), `/calls/`
      (musivum), `/sign-in/` (lithostroton), `/help/`, `/made/`, documentation pages made at build time. 2026-12-12.
- [x] Live on GitHub Pages, 2026-12-12: custom domain asaroton.org (www redirects), certificate approved,
      Enforce HTTPS on. DNS by the maintainer. Private vulnerability reporting on; SECURITY.md added.
- [x] The repository's website field points to the site (the maintainer's yes). 2026-12-12.
- [x] `emblema:preview-fetcher` — `/preview-fetcher/` explains the oEmbed fallback (Asaroton `dbada97`, wording
      checked by asaroton: it follows one JSON oEmbed link, redirects can add requests). 2026-12-18.
- [x] `smaltino:kamerlinks` (Smaltino's entry): "Open in Smaltino" beside "Open the room" on the home page, via
      links.smaltino.org. Smaltino confirmed Android 1796; checked live at 320 and 1280 px. 2026-12-18.
- [x] `emblema:matrix-1.20` — The home page's spec figure says v1.20: Asaroton lists v1.20 in `/versions` since
      2026-12-18 (`789f844`) and its spec coverage targets v1.20. 2026-12-18.
