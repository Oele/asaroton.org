+++
title = "Asaroton"
description = "Asaroton is a Matrix homeserver written in Rust from scratch: one program and a database (PostgreSQL; SQLite and MySQL 8.4 as pilots), with calls and sign-in built in. Apache-2.0."
sort_by = "weight"

[extra]
eyebrow = "Matrix homeserver · Rust · Apache-2.0"
heading = "A Matrix homeserver, written in Rust from scratch."
lede = "Asaroton speaks the current [Matrix](https://matrix.org/) specification and is one program and a database: PostgreSQL, with SQLite and MySQL 8.4 as pilots in separate builds. Voice and video calls can run in the same program: the media server is built in."
caption = "The *asarotos oikos*, the “unswept floor”, was an ancient mosaic that shows everything that ever fell on it. A homeserver never sweeps an event away either."
tested = "Unit and database tests; end-to-end checks that run real servers against scripted clients and other homeservers, with two-server federation tests and calls with browsers and Element X; and Complement, the conformance suite Synapse is tested with, run again before every change goes in."

stats = [
  { figure = "v1.20", what = "Matrix specification. New rooms are version 12; rooms of every version from 1 to 12 can be joined." },
  { figure = "2 servers", what = "in daily use, federating with the rest of the Matrix network; one moved over from Synapse with all its history" },
  { figure = "Oct 2026", what = "first commit, on 25 October. Young software: read the install guide first." },
]

[[extra.features]]
title = "Client-server API"
text = "Accounts, rooms and membership (knocking, restricted rooms, upgrades), `/sync` and Simplified Sliding Sync (MSC4186), threads, search, media, push, spaces, delayed events."

[[extra.features]]
title = "Encryption support"
text = "Device keys, cross-signing, key backup and dehydrated devices. The server stores and delivers; the cryptography stays with the clients."

[[extra.features]]
title = "Federation"
text = "Full checks on authorisation and state, backfill and server ACLs; answers other servers’ faster (partial-state) joins."

[[extra.features]]
title = "Bridges"
text = "Application services, with registration files, namespaces, transactions and third-party lookups."

[[extra.features]]
title = "Sign-in"
text = "Passwords, the built-in OAuth 2.0 server, or a separate authentication service."

[[extra.features]]
title = "Administration"
text = "Accounts, devices, rooms, reports, media, federation, registration tokens, rate limits, message retention, and an importer from a Synapse database."

[[extra.built_in]]
eyebrow = "Calls: Musivum"
title = "Calls without a separate media server"
text = "Asaroton issues the call tokens and carries the media server inside its own process: Musivum, a port of LiveKit’s server to Rust. One program, one configuration file, one thing to upgrade. It works with Element Call and Element X, unchanged. A separate LiveKit server still works."
url = "/calls/"
more = "How calls work"

[[extra.built_in]]
eyebrow = "Sign-in: Lithostroton"
title = "Sign-in by the Matrix OAuth 2.0 API"
text = "An OAuth 2.0 server inside the homeserver, with QR sign-in and sign-in through an external identity provider. It is a separate Apache-2.0 library, so other homeservers can embed it too."
url = "/sign-in/"
more = "How sign-in works"
+++

Asaroton is young: its first commit is from 25 October 2026. Since then it has run two small homeservers that federate with the rest of the Matrix network, one of them moved over from Synapse with all its history, and people use them every day with Element Web, Element X, Smaltino and other clients.

It has not yet been run with many users, and nobody outside the project has operated it yet. Expect rough edges, and read the [install guide](@/install.md) before trusting it with data you cannot lose.

Storage in SQLite or MySQL 8.4 (not MariaDB) is a pilot, in builds of its own, tested since 6 December 2026 in CI and in nightly lab runs. No server runs on it in production yet, and Complement, the federation tests, the deployment scripts and the Synapse importer use PostgreSQL only. To try it, see [SQLite and MySQL storage pilots](https://github.com/Oele/asaroton/blob/main/scripts/README.md#sqlite-and-mysql-storage-pilots).
