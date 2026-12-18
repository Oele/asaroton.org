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
- [ ] `emblema:matrix-1.20` — The home page's spec figure says v1.19.
  - Source — Matrix 1.20 was released on 2026-12-17; Asaroton's `docs/spec-coverage.md` still targets v1.19.
  - Status — Wacht, 2026-12-18. Asaroton puts v1.20 into `/versions` and its spec coverage first.
  - Next — Then change the figure in `content/_index.md` (the spec page itself is generated).
- [ ] `emblema:musivum-1.14.1` — `/calls/` says Musivum is at LiveKit v1.14.0.
  - Source — Musivum moved its pin to LiveKit v1.14.1 on 2026-12-18; Asaroton still builds with a Musivum
    revision at v1.14.0 (`4f335f7`).
  - Status — Wacht, 2026-12-18. Asaroton moves its Musivum revision first.
  - Next — Then update the version line, and add the v1.14.1 test results with their dates once Musivum's
    load and netem runs are done.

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
