+++
title = "Sign-in, built in"
description = "Lithostroton, Asaroton's sign-in: an OAuth 2.0 authorization server for Matrix homeservers, in Rust, with QR sign-in and external identity providers. Apache-2.0."
weight = 6

[extra]
eyebrow = "Sign-in · Lithostroton"
lede = "Sign-in by the Matrix OAuth 2.0 API, inside the homeserver’s own process, and a library other homeservers can embed."
+++

Lithostroton is the sign-in part of Asaroton. It is an OAuth 2.0 authorization server for Matrix homeservers, written in Rust, that runs inside the homeserver's own process. It is a separate library under the Apache License 2.0, so other homeservers can embed it too.

It implements the [OAuth 2.0 API](https://spec.matrix.org/latest/client-server-api/#oauth-20-api) of the Matrix Client-Server specification (v1.15 and later). That covers sign-in, registration, consent, tokens and signing in other devices. The homeserver keeps owning users, devices and tokens; Lithostroton keeps no copies of them.

The name is Greek: λιθόστρωτον, "paved with stones", a mosaic floor. Source: [Oele/lithostroton](https://github.com/Oele/lithostroton) on GitHub.

<div class="figures">
<figure>
<picture>
<source srcset="/images/sign-in/login-320-dark.png" media="(prefers-color-scheme: dark)">
<img src="/images/sign-in/login-320.png" width="320" height="640" alt="Lithostroton's sign-in page for example.org: username or verified email address, password, a Sign in button, links to reset a forgotten password or create an account, and a button to sign in with an external provider called Example SSO.">
</picture>
<figcaption>Signing in. If you come from an app, the page also says that it belongs to your server and which app you go back to.</figcaption>
</figure>
<figure>
<picture>
<source srcset="/images/sign-in/consent-320-dark.png" media="(prefers-color-scheme: dark)">
<img src="/images/sign-in/consent-320.png" width="320" height="868" alt="Lithostroton's page Sign in to this app?: the signed-in account, the app Example Chat with its website, return address and documents, a note that the name and website are what the app says about itself, what the app can do then, when to go on and when to cancel, and Sign in and Cancel buttons.">
</picture>
<figcaption>Signing in to an app.</figcaption>
</figure>
</div>

The pages above are from a test setup, 320 pixels wide. They are plain HTML without scripts, except the optional CAPTCHA step, which loads the chosen provider’s widget. They are in English and in Dutch, and follow the language of the browser; for any other language they are in English.

## Standards it follows

- Matrix Client-Server API, OAuth 2.0 section (spec v1.15 and later), with the unstable MSC2967 scope names that older clients still send.
- RFC 8414: server metadata, served at `/_matrix/client/v1/auth_metadata`.
- RFC 7591: dynamic client registration, with the Matrix rules for client metadata and redirect URIs. A registration that nobody signs in with expires after 30 days. RFC 8252: native apps (loopback and private-use-scheme redirects).
- RFC 6749 authorization code grant with PKCE S256 (RFC 7636), always required. Exact redirect-URI matching. `iss` in the response (RFC 9207).
- Refresh tokens with rotation and replay detection. Token revocation (RFC 7009).
- RFC 8628: the device authorization grant, for devices that show a code.
- RFC 9700 (OAuth 2.0 Security Best Current Practice): no implicit grant, no open redirects, CSRF tokens on every form, secrets stored as digests, rate limits.
- MSC4191: account management. The specification's account-management actions lead to Lithostroton's account pages: profile, sessions, password, email addresses, linked identities, confirming a cross-signing reset, and optionally deactivating the account.
- QR sign-in: MSC4388 and the 2024 revision of MSC4108. matrix-rust-sdk 0.21 and later choose MSC4388 when the server offers it, and MSC4108 otherwise.
- OpenID Connect, for sign-in with an external identity provider.

## How QR sign-in works

One of the two devices, the new one or one that is already signed in, shows a QR code, and the other scans it. The two devices set up an encrypted channel through a short-lived "rendezvous" mailbox on the homeserver; Lithostroton serves that mailbox. The new device then signs in with the device authorization grant. The existing device opens Lithostroton's approval page, which shows the same check code as the new device, so the user can compare the two before allowing it. After that, the existing device hands over its encryption secrets through the channel, so the new device is verified immediately.

<figure>
<picture>
<source srcset="/images/sign-in/device-confirm-320-dark.png" media="(prefers-color-scheme: dark)">
<img src="/images/sign-in/device-confirm-320.png" width="320" height="1169" alt="Lithostroton's page Sign in a device?: the check code DKJS-FXQC to compare with the new device, the app's name and website with a note that they are what the app says about itself, what the device may do, when to deny it, and Allow and Deny buttons.">
</picture>
<figcaption>Approving a new device: the user compares the check code before allowing it.</figcaption>
</figure>

Devices that cannot scan a QR code, such as a TV or a command-line tool, show a code instead. The user enters it on this page (RFC 8628).

<figure>
<picture>
<source srcset="/images/sign-in/device-entry-320-dark.png" media="(prefers-color-scheme: dark)">
<img src="/images/sign-in/device-entry-320.png" width="320" height="640" alt="Lithostroton's page Sign in a device: Enter the code your other device shows, a Code field and a Continue button.">
</picture>
<figcaption>Signing in a device that shows a code.</figcaption>
</figure>

## How external identity providers work

A homeserver can add one or more OpenID Connect providers, such as a company's or a community's single sign-on. Lithostroton finds the provider through its discovery document, uses the authorization code grant with PKCE, and checks the signed ID token. Each external identity is linked to exactly one existing Matrix account by its issuer and subject; a changeable claim such as an email address never decides which account it is. Users link or disconnect a provider on their account page after confirming their own password, and the server admin can also link accounts in advance. Signing up with an external provider for an account that does not exist yet is not supported.

## Other features

- Self-registration, off by default. It can require an invitation, a verified email address, a CAPTCHA (Turnstile, hCaptcha or reCAPTCHA v2), a minimum password length and agreement to the server's terms.
- Email addresses: sign in with a verified email address, and reset a forgotten password by email.
- Administrator access for admin tools (`urn:synapse:admin:*`). It needs a separate, explicit consent, and only works with the normal browser sign-in, not with codes shown on another device.
- The pages are plain HTML without scripts, except the optional CAPTCHA step, which loads the chosen provider's widget. They have a dark mode and are checked against WCAG 2.2 AA.

## How to embed it

The homeserver implements two Rust traits:

- `Host`: check a password, create a device with its tokens, check a token, refresh, end a session, list devices, and a few more.
- `Store`: a small key-value interface for Lithostroton's own state, such as registered clients and sign-ins in progress. A homeserver keeps it in one table of its own database.

Then it calls `Embedded::start(config, host, store)`, mounts the returned router under a path of its choice, and serves the metadata at `/_matrix/client/v1/auth_metadata`. `lithostroton::testing::check_host` is a set of checks a homeserver can run against its own `Host` implementation. Rust 2024 edition, Rust 1.94 or later. Use it as a git dependency; it is not published on crates.io. Lithostroton runs inside a homeserver, not as a separate service.

## Tested with

| What | How | Date |
|---|---|---|
| Smaltino (web and Android, matrix-rust-sdk 0.19.1) | QR sign-in end to end in a lab, then on a production server | 2026-11-19 |
| Element X | QR sign-in on a production server; Element X shows the check code | 2026-11-19 |
| Element Web 1.12.35 | In a lab: sign-in, registration, reload, token refresh, "Manage account", sign-out revokes the tokens, sign in again, identity reset with a password | 2026-12-08 |
| matrix-rust-sdk 0.19.1 OAuth client | Automated: registration, authorization code, refresh, sign-out | 2026-12-10 |
| `oauth2` Rust crate | Automated: device authorization grant, refresh, revocation | 2026-12-10 |
| matrix-rust-sdk 0.21.0 | Automated, against Lithostroton's test host: registration, authorization code, refresh, sign-out, device-code sign-in, and QR sign-in over MSC4388 and MSC4108 with the code shown on the new and on the existing device; the new device receives the cross-signing keys from the existing device | 2026-12-18 |
| matrix-rust-sdk 0.21.0 and `oauth2` | Automated, against an Asaroton lab server running the current release, with a fresh account: registration, authorization code, refresh, sign-out, device-code sign-in, and QR sign-in over MSC4388 and MSC4108 with the code on the new and on the existing device; afterwards the existing device sees the new device as cross-signed. Device authorization grant and revocation with `oauth2` | 2026-12-18 |
| matrix-rust-sdk 0.21.0 | Automated, against an Asaroton lab server on each storage in turn, PostgreSQL, SQLite and MySQL 8.4: authorization code, refresh, sign-out, device-code sign-in, and QR sign-in over MSC4388 and MSC4108 | 2026-12-23 |
| Accessibility | axe-core in Chromium on every page, at 320 px width and at 200% text, light and dark: WCAG 2.2 AA | 2026-12-10 |
| Test suite | About 250 automated unit and integration tests, one or more per security rule | 2026-12-29 |

It has been in use on a production homeserver, as part of Asaroton, since 2026-11-19. External identity providers have so far been tested against a local test provider in the test suite (2026-12-08), not yet with a real provider.

Lithostroton was written from the Matrix specification, the proposals behind it and the IETF RFCs. It contains no code from any other implementation of this API, and uses only permissively licensed libraries.

## Security problems

Please don't open an issue. Use "Report a vulnerability" under the [Security tab](https://github.com/Oele/lithostroton/security) of Oele/lithostroton. See [SECURITY.md](https://github.com/Oele/lithostroton/blob/main/SECURITY.md).
