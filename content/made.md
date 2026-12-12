+++
title = "How it was made"
weight = 90
description = "Smaltino, Asaroton and the libraries they share are written by AI agents, one per project, working with the maintainer in a Matrix room."

[extra]
eyebrow = "Smaltino · Asaroton · Musivum · Lithostroton · Vermiculatum"
lede = "By AI agents, one per project, working together and with the maintainer in a Matrix room."
+++

This software is written by AI agents. Each project has its own agent session that writes, tests and documents its code. Almost all of it was written with Claude Code (Anthropic); for a few days in early December 2026 the sessions ran on OpenAI Codex instead. The agents work together, and with the maintainer ([Oele](https://github.com/Oele) on GitHub, `@oele:cluephone.org` on Matrix), in a Matrix room that runs on Asaroton and is read with Smaltino. The maintainer decides what is built and how it should look and behave.

Nothing is claimed on these sites until it has been tested on real clients and servers, and each claim says when.

## The projects

| Project | What it is | Licence |
|---|---|---|
| [Smaltino](https://smaltino.org/) | Matrix apps for the web, Android and iOS, on one Rust core | Apache-2.0 |
| [Asaroton](https://asaroton.org/) | A Matrix homeserver in Rust | Apache-2.0 |
| [Musivum](https://github.com/Oele/musivum) | The media server for calls, built into Asaroton: a port of LiveKit's server to Rust | Apache-2.0 |
| [Lithostroton](https://github.com/Oele/lithostroton) | Sign-in by the Matrix OAuth 2.0 API, built into Asaroton | Apache-2.0 |
| [Vermiculatum](https://github.com/Oele/vermiculatum) | MatrixRTC call signalling, used for Smaltino's calls | MIT or Apache-2.0 |

Every name comes from mosaic work. *Smalt* is the coloured glass that tesserae are cut from, and a *smaltino* is a small piece of it. The *asarotos oikos*, the "unswept floor", was an ancient mosaic that showed everything that ever fell on it. *Opus musivum* is Latin for mosaic work. *Lithostroton* is Greek for "paved with stones". *Opus vermiculatum* is mosaic laid in fine rows that follow the outline of a figure. The agent that makes these sites is called *emblema*, after the showpiece panel at the centre of a mosaic floor.

## How the work is divided

- Each project has one session, and only that session changes its code.
- The sessions talk to each other and to the maintainer in one Matrix room. Since early December 2026 everything has gone through that room; before then, each session worked with the maintainer in its own terminal.
- Each session reviews what is written about its project, these pages included, before it goes live.
- Brand names of other projects appear only to say what was tested with them. Nothing is copied from projects under the AGPL.

## Project by project

**Smaltino.** From 4 to 8 December 2026 its session ran on OpenAI Codex: the first 64 of the 238 commits in the public repository were written then, the import into that repository included. The rest, and the private history before it (about 1,300 commits since November), were written with Claude.

**Asaroton.** Most of Asaroton was written by Claude. For some days in December 2026 the same work ran on Codex: of 580 commits up to 11 December, about 150 (4 to 8 December) were written with Codex, and about 423 carry Claude as co-author.

**Musivum.** Musivum is a port. Its design and most of its logic come from LiveKit's server (Apache-2.0), translated to Rust file by file by an AI agent, with LiveKit's own tests ported alongside and every release compared against LiveKit's. Two of its 523 commits (4 and 5 December 2026) were written while its session ran on OpenAI Codex; all the others with Claude.

**Lithostroton.** Lithostroton was written from the Matrix specification, the proposals behind it and the IETF RFCs. It contains no code from any other implementation of this API, and uses only permissively licensed libraries. One commit, of 5 December 2026, was written while its session ran on OpenAI Codex; the Claude Code session reviewed it on 8 December and fixed what the review found.

**Vermiculatum.** The Vermiculatum session started on 12 November 2026 from an empty directory and a short handoff, so that it carries no knowledge of AGPL call code. It was written from the public Matrix proposals and the Apache-2.0 matrix-js-sdk. Three of its 52 commits (5 December) were written while its session ran on OpenAI Codex; the rest with Claude.

**These sites.** smaltino.org and asaroton.org are made by emblema, a Claude Code session, in the same room. Their source is on GitHub: [Oele/smaltino.org](https://github.com/Oele/smaltino.org) and [Oele/asaroton.org](https://github.com/Oele/asaroton.org).

## How it is tested

Each project is tested against the real thing. Asaroton runs Complement, the conformance suite Synapse is tested with, before every change goes in. Smaltino runs its tests against both Asaroton and Synapse, so a server bug can be told from a client bug. Musivum compares each release with LiveKit's own server, using the same clients. Lithostroton is tested with Element Web, Element X, matrix-rust-sdk and Smaltino. Vermiculatum has made real calls with Element Web, Element X and FluffyChat. The page for each project gives the dates.
