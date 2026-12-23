#!/usr/bin/env python3
"""Turn asaroton's own documentation into pages of this site.

    scripts/import-docs.py <asaroton checkout> [site root]

The pages are made at build time from the repository, never copied by hand, so the site cannot fall
behind the code. For each document in DOCS this writes content/<page>.md with front matter that names the
source file and commit, and keeps every link working:

- headings get explicit ids computed as GitHub computes them, so links such as
  deployment.md#sign-in-through-oauth-20 (from the docs, the README or elsewhere) still land;
- links between rendered documents become links between pages;
- links to anything else in the repository go to that file on GitHub.

It also reads the Complement result from docs/spec-coverage.md into data/complement.toml for the home
page, and fails loudly if that section no longer has the expected shape.
"""

import re
import subprocess
import sys
import unicodedata
from pathlib import Path, PurePosixPath

REPO = "Oele/asaroton"
BLOB = f"https://github.com/{REPO}/blob/main/"
TREE = f"https://github.com/{REPO}/tree/main/"

# repository path -> (page file, page title, description, weight, table-of-contents depth)
DOCS = {
    "docs/spec-coverage.md": ("spec.md", "Spec coverage",
                              "What of the Matrix specification asaroton implements, what it does not, and where it deviates on purpose.", 10, 3),
    "docs/deployment.md": ("install.md", "Install and run",
                           "Installing, configuring, upgrading and running asaroton, and moving over from Synapse.", 20, 2),
    "docs/storage.md": ("storage.md", "Storage",
                        "The databases Asaroton can keep its data in: PostgreSQL, SQLite or MySQL 8.4.", 25, 2),
    "docs/admin-api.md": ("admin-api.md", "Administration API",
                          "The homeserver administration API of asaroton.", 30, 2),
    "docs/ARCHITECTURE.md": ("architecture.md", "Architecture",
                             "How asaroton is put together, for contributors.", 40, 2),
    "docs/support-access.md": ("support-access.md", "Support diagnostics",
                               "User-approved support diagnostics for operators.", 50, 2),
    "SECURITY.md": ("security.md", "Security",
                    "How to report a vulnerability in asaroton.", 60, 2),
}

# repository path -> a first paragraph for readers of the site, put before the document's own text
INTROS = {
    "docs/storage.md":
        "SQLite and MySQL 8.4 are still pilots: they have been tested in CI on every change since 7 December "
        "2026, but no server runs on them in production yet. PostgreSQL is what Asaroton's own servers use.",
    "docs/admin-api.md":
        "Asaroton is not Synapse, so why does this page keep naming it? The Matrix specification says how "
        "homeservers talk to apps and to each other, but leaves most of a server's administration to each "
        "server. Synapse, the most widely used Matrix homeserver, has its own administration API for that, "
        "and the usual admin tools are written for it. Asaroton answers the same API at the same addresses "
        "(`/_synapse/admin/…`), so that those tools can manage Asaroton too, such as the web interface "
        "[Ketesa](https://github.com/etkecc/ketesa), and so that people who move over from Synapse find the "
        "API they know. You don't need Synapse to use it. This page lists what each part does in Asaroton, "
        "and [where it differs](#contract-differences-for-administration-clients).",
}

FENCE = re.compile(r"^\s*(```|~~~)")
HEADING = re.compile(r"^(#{1,6})\s+(.*?)\s*#*\s*$")
INLINE_LINK = re.compile(r"(\]\()([^)\s]+)((?:\s+\"[^\"]*\")?\))")
REF_LINK = re.compile(r"^(\s*\[[^\]]+\]:\s*)(\S+)(.*)$")
NUMBER_WORDS = {"zero": 0, "no": 0, "one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6,
                "seven": 7, "eight": 8, "nine": 9, "ten": 10, "eleven": 11, "twelve": 12}


def github_slug(text, seen):
    """The anchor GitHub gives a heading: its rendered text, lower case, punctuation dropped, spaces to -."""
    text = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", text)   # links and images: their text
    text = re.sub(r"<[^>]+>", "", text)                       # inline HTML
    text = text.replace("`", "").replace("*", "")
    text = re.sub(r"(?<!\w)_+|_+(?!\w)", "", text)            # emphasis underscores, not snake_case
    slug = "".join(ch for ch in text.lower()
                   if ch in "-_ " or unicodedata.category(ch)[0] in "LN")
    slug = slug.replace(" ", "-")
    base, n = slug, seen.get(slug, 0)
    if n:
        slug = f"{base}-{n}"
    seen[base] = n + 1
    return slug


def rewrite_target(target, source):
    """Map a link found in `source` (a repository path) to where it should point on the site."""
    if re.match(r"^[a-z][a-z0-9+.-]*:", target, re.I) or target.startswith("#") or target.startswith("@/"):
        return target
    path, _, anchor = target.partition("#")
    resolved = PurePosixPath(source).parent.joinpath(path)
    parts = []
    for part in resolved.parts:
        if part == "..":
            if parts:
                parts.pop()
        elif part != ".":
            parts.append(part)
    repo_path = "/".join(parts)
    frag = f"#{anchor}" if anchor else ""
    if repo_path in DOCS:
        return f"@/{DOCS[repo_path][0]}{frag}"
    base = TREE if path.endswith("/") or "." not in PurePosixPath(repo_path).name else BLOB
    return f"{base}{repo_path}{frag}"


def convert(text, source):
    out, seen, in_fence, title = [], {}, False, None
    for line in text.splitlines():
        if FENCE.match(line):
            in_fence = not in_fence
            out.append(line)
            continue
        if in_fence:
            out.append(line)
            continue
        m = HEADING.match(line)
        if m:
            level, heading = len(m.group(1)), m.group(2)
            if level == 1 and title is None:
                title = heading
                github_slug(heading, seen)
                continue
            line = f"{m.group(1)} {heading} {{#{github_slug(heading, seen)}}}"
        else:
            line = INLINE_LINK.sub(lambda m: m.group(1) + rewrite_target(m.group(2), source) + m.group(3), line)
            r = REF_LINK.match(line)
            if r:
                line = r.group(1) + rewrite_target(r.group(2), source) + r.group(3)
        out.append(line)
    if in_fence:
        sys.exit(f"{source}: a code fence is never closed")
    return title, "\n".join(out).strip() + "\n"


def toml_str(s):
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


def number(word):
    word = word.lower()
    return int(word) if word.isdigit() else NUMBER_WORDS[word]


def complement(text):
    """The figures of the Complement section of spec-coverage.md."""
    section = text.split("## Complement", 1)[1].split("\n## ", 1)[0]
    flat = " ".join(section.split())
    m = re.search(r"On (\d{4}-\d{2}-\d{2}), (\d+) top-level tests and (\d+) subtests passed", flat)
    skipped = re.search(r"marked (\w+) subtests? as skipped", flat)
    failed = re.search(r"reported (\w+) failures?", flat)
    if not (m and skipped and failed):
        sys.exit("docs/spec-coverage.md: the Complement section no longer reads as expected; "
                 "update complement() in scripts/import-docs.py")
    asaroton = re.search(r"github\.com/Oele/asaroton/commit/([0-9a-f]{7,40})", section)
    suite = re.search(r"github\.com/matrix-org/complement/commit/([0-9a-f]{7,40})", section)
    return {"date": m.group(1), "tests": int(m.group(2)), "subtests": int(m.group(3)),
            "skipped": number(skipped.group(1)), "failed": number(failed.group(1)),
            "asaroton_revision": asaroton.group(1)[:7] if asaroton else "",
            "complement_revision": suite.group(1)[:7] if suite else ""}


def main():
    if len(sys.argv) not in (2, 3):
        sys.exit(__doc__)
    src = Path(sys.argv[1])
    site = Path(sys.argv[2]) if len(sys.argv) == 3 else Path(__file__).resolve().parent.parent
    git = ["git", "-C", str(src), "log", "-1"]
    full = subprocess.check_output(git + ["--format=%H"], text=True).strip()
    date = subprocess.check_output(git + ["--format=%cs"], text=True).strip()
    (site / "content").mkdir(exist_ok=True)
    for source, (page, title, description, weight, depth) in DOCS.items():
        text = (src / source).read_text(encoding="utf-8")
        heading, body = convert(text, source)
        if source in INTROS:
            body = INTROS[source] + "\n\n" + body
        front = [
            "+++",
            f"title = {toml_str(title)}",
            f"description = {toml_str(description)}",
            f"weight = {weight}",
            "",
            "[extra]",
            'eyebrow = "Documentation"',
            f"heading = {toml_str(heading or title)}",
            "toc = true",
            f"toc_depth = {depth}",
            f"source = {toml_str(source)}",
            f"repo = {toml_str(REPO)}",
            f"source_url = {toml_str(f'https://github.com/{REPO}/blob/{full}/{source}')}",
            f"commit = {toml_str(full[:7])}",
            f"commit_url = {toml_str(f'https://github.com/{REPO}/commit/{full}')}",
            f"commit_date = {toml_str(date)}",
            "+++",
            "",
        ]
        (site / "content" / page).write_text("\n".join(front) + body, encoding="utf-8")
        print(f"{source} -> content/{page}")
    c = complement((src / "docs/spec-coverage.md").read_text(encoding="utf-8"))
    (site / "data").mkdir(exist_ok=True)
    (site / "data" / "complement.toml").write_text(
        "".join(f"{k} = {toml_str(v) if isinstance(v, str) else v}\n" for k, v in c.items()),
        encoding="utf-8")
    print(f"Complement {c}")


if __name__ == "__main__":
    main()
