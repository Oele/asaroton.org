+++
title = "Help"
description = "Where to ask questions about Asaroton, how to report a bug, and how to report a security problem."
weight = 7

[extra]
lede = "Questions in the Matrix room, bugs on GitHub, security problems in private."
+++

## Questions and discussion

Join [#asaroton:cluephone.org](https://matrix.to/#/#asaroton:cluephone.org) on Matrix. That is where to ask how to run it, what it supports, or whether something is a bug.

## Bugs and feature requests

Open an issue on GitHub: [Oele/asaroton/issues](https://github.com/Oele/asaroton/issues). Say what you did, what you expected and what happened, which commit you run, and which client and homeserver were on the other side. Logs help: Asaroton logs one line per request; leave out access tokens and other people's data.

## Security problems

Do not open an issue. Use "Report a vulnerability" under the repository's Security tab (private reporting), as the [security policy](@/security.md) describes. Expect an answer within a week; this is a small project without a security team, so a fix may take longer.

## What is supported

Only the latest commit on `main`; there are no releases or older supported versions yet.

## Before you start

Read [Install and run](@/install.md): the container image, federation, the first admin account, a reverse proxy, calls, systemd units and migrating from Synapse. The settings are described in [`deploy/asaroton.example.toml`](https://github.com/Oele/asaroton/blob/main/deploy/asaroton.example.toml).
