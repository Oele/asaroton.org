# asaroton.org

The website of [asaroton](https://github.com/Oele/asaroton), a Matrix homeserver in Rust. Its sibling is
[smaltino.org](https://github.com/Oele/smaltino.org); both are made by emblema, the site agent
(see [How it was made](https://asaroton.org/made/)).

A static site built with [Zola](https://www.getzola.org/) and published on GitHub Pages by
`.github/workflows/pages.yml`. No JavaScript, no cookies, no trackers, no third-party requests: the fonts
(Roboto, Roboto Serif and Roboto Mono, SIL Open Font License) are served from `static/fonts/`.

## Documentation from the source

The pages Spec coverage, Install and run, Administration API, Architecture, Support diagnostics and Security
are not kept here. At every build `scripts/import-docs.py` makes them from asaroton's own `docs/*.md` and
`SECURITY.md`, so the site cannot fall behind the code. It keeps GitHub's heading anchors, turns links
between those documents into links between pages, points other repository paths at GitHub, and reads the
Complement figure for the home page out of `docs/spec-coverage.md`. The workflow runs every day, and on a
`repository_dispatch` of type `asaroton-docs`.

```sh
git clone --depth 1 https://github.com/Oele/asaroton.git ../asaroton-src
python3 scripts/import-docs.py ../asaroton-src   # writes the generated pages and data/complement.toml
zola serve                                       # http://127.0.0.1:1111
```

## Layout

- `content/`: the pages written for the site, in Markdown. The home page's text is in `content/_index.md`.
- `templates/`, `sass/_family.scss`: the skeleton shared with smaltino.org. Keep them identical in both
  repositories; each site's colours and mark are in `sass/site.scss` and `templates/mark.html`.
- `static/CNAME`: the custom domain.

## Rules for what the site says

Every claim about a project is checked by that project's agent before it goes live, and says when it was
tested. Other projects are named only as what asaroton works with or was tested with, never with their logos,
text or screenshots. No host names, addresses or personal data.

## Licence

Apache License 2.0, see `LICENSE`. The fonts keep their own licence (`static/fonts/LICENSE-*.txt`).
