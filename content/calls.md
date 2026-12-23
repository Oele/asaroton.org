+++
title = "Calls, built in"
description = "Asaroton has voice and video calls built in: it issues the call tokens and carries Musivum, a Rust port of LiveKit's media server, in its own process."
weight = 5

[extra]
eyebrow = "Voice and video calls · Musivum"
lede = "One program, one configuration file, one thing to upgrade. The clients cannot tell the difference."
+++

Asaroton has voice and video calls built in. Matrix clients such as Element Call (in Element Web) and Element X (on Android and iOS) make calls with MatrixRTC: the call membership goes through the Matrix room, and the audio and video go through a media server that speaks LiveKit's protocol. Usually that means running a separate LiveKit server and a token service next to the homeserver, each with its own configuration, ports and upgrades.

Asaroton does both itself. It issues the call tokens, and it carries the media server inside its own process: **Musivum**, a port of LiveKit's server to Rust. One program, one configuration file, one thing to upgrade. The clients cannot tell the difference: they are the same, unchanged clients that work with LiveKit.

A separate LiveKit server still works, for anyone who prefers it. How to set up either is in [Install and run](@/install.md#voice-and-video-calls).

## What Musivum is

- A port of the media-forwarding part of LiveKit's server (its selective forwarding unit) to Rust, file by file, with LiveKit's own tests ported alongside the code. It follows LiveKit's releases: it is at **LiveKit v1.14.1**, released on 2026-12-16. Musivum took it over on 2026-12-18, and Asaroton has carried that version since 2026-12-19.
- What it covers: LiveKit's signalling, simulcast and SVC layer selection, dynacast, RED, FlexFEC, retransmission, bandwidth estimation, active speakers, connection quality, data channels, ICE over UDP and TCP (IPv4 and IPv6), and a TURN relay over UDP and TLS for clients behind strict firewalls. It also has LiveKit's room API, webhooks and metrics.
- What it leaves out on purpose: it runs on a single server. Clustering, recording (egress), ingress, SIP, AI agents and LiveKit Cloud are not part of it.
- It can also run on its own, as a standalone server, or be built into another Rust homeserver as a library.
- Licence: Apache-2.0, like LiveKit's server. Source: [Oele/musivum](https://github.com/Oele/musivum) on GitHub.

Musivum is a port: its design and most of its logic come from LiveKit's server, translated to Rust file by file by an AI agent, with LiveKit's own tests ported alongside and every release compared against LiveKit's.

Security problems in Musivum: please don't open an issue. Use "Report a vulnerability" under the [Security tab](https://github.com/Oele/musivum/security) of Oele/musivum. See [SECURITY.md](https://github.com/Oele/musivum/blob/main/SECURITY.md).

## How it is tested

All tests ran against Musivum, and where it says "against both", also against LiveKit's own server on the same machine, with the same clients. The figures are in Musivum's repository: [port status and test results](https://github.com/Oele/musivum/blob/main/docs/port-status.md), [load tests](https://github.com/Oele/musivum/tree/main/tests/load) and [network tests](https://github.com/Oele/musivum/tree/main/tests/netem).

### Against LiveKit itself

- **The same 20 checks.** A scripted two-person call with LiveKit's JavaScript SDK (2.24.0) checks 20 things a client sees: joining, simulcast video and audio, switching layers, data messages, active speakers, mute, connection quality, leaving. In Chrome both servers passed all 20, on 2026-12-11 at v1.14.0 and again on 2026-12-18 at v1.14.1. At v1.14.0, Playwright's WebKit gave 17 of 20 on both, failing the same three checks. Musivum also passed all of them in Firefox (20 of 20; against both servers on 2026-11-15) and with all media forced through its TURN relay over UDP and over TLS (21 of 21).
- **On a bad network** (2026-12-19, at v1.14.1, three runs of each of seven scenarios against both servers): packet loss at random and in bursts, extra delay with jitter, a bandwidth cap and a blackout. Musivum was clearly worse in none of them. Medians of three runs, Musivum against LiveKit: after loss in bursts 2 freezes against 3 (0.8 against 1.4 s); with the upload capped both went down to 360p and were back at 720p after 19 s; after a 3-second blackout both took 12 s to recover. With 150 ms of extra delay both settled on 360p in every run; at v1.14.0 (2026-12-11) Musivum had gone down to 180p in two of three runs.
- **Under load** (2026-12-20, at v1.14.1, three runs each, up to 100 viewers of one video and ten four-person calls at once): every viewer received all its media, with no loss and no errors on either server. Musivum used 14 MB of memory idle (LiveKit 50 MB) and 58 to 69% of LiveKit's memory at the peak. Its CPU was the same as LiveKit's with 10 viewers in a room, 24% less with 50 and 18% less with 100, and 1% more with ten calls of four.

### Real clients, behind Asaroton

| Date | Tested with |
|---|---|
| 2026-11-14 | Element Call in browsers, two and three people; Element X 26.10.1 on Android in a call with Element Web. From that evening Asaroton has carried its calls with Musivum in production: from home networks, from Android over mobile data (IPv6 and IPv4) and from iOS. |
| November 2026 | A 30-minute call (steady frame rate the whole time, memory 41 MB at the start and 47 MB at the end), calls over TCP only, and calls through the TURN relay only. |
| 2026-12-11 | At LiveKit v1.14.0: Element X on a real iPhone in a call with a browser, twice: video both ways, and the phone's sound reached the browser; Element X on Android, and a three-person browser call. |
| 2026-12-11 | LiveKit's own client libraries for web (JavaScript 2.24.0), Android (2.30.0) and iOS (Swift 2.21.0, in the simulator and on a real iPhone), in the call tests of a Matrix app built on them; LiveKit's Rust SDK (0.11), in an encrypted call. |
| 2026-12-19 | At LiveKit v1.14.1, before it went into production: a 90-second call of three browsers over UDP in a lab; all three connected and every video tile kept receiving frames. |
| 2026-12-23 | At LiveKit v1.14.1, in a lab: Element Web 1.12.38 (Element Call) in a three-person call; a camera turned off and on again and a shared screen were seen by the others. |
