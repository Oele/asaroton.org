+++
title = "The link-preview fetcher"
description = "For publishers: what Asaroton's link-preview fetcher is, what it fetches and keeps, what it does not do, and how to let it in or keep it out."
weight = 85

[extra]
eyebrow = "For publishers"
lede = "When someone shares a link in a Matrix chat, their homeserver may fetch the page once to show a preview: a title, a short description and a picture. This page says what Asaroton’s fetcher does when it visits your site."
+++

## What it is

Asaroton is a Matrix homeserver. When someone writes a message with a link, their chat app may ask their own homeserver for a preview of that link, and the homeserver fetches the page to make it.

It is not a crawler. Every fetch is caused by a person who posted or typed that link in a chat. It does not follow links from page to page, it does not index anything, and it does not fetch on a schedule.

Anyone can run an Asaroton homeserver, and the fetch comes from the homeserver of the person who shared the link, so the addresses it comes from differ from server to server. Recognise it by its User-Agent, which contains `asaroton-url-preview`, for example
`Mozilla/5.0 (compatible; asaroton-url-preview-bot/0.1.0; +https://asaroton.org/preview-fetcher/)`. The version in it changes with releases. The operator of a homeserver can switch previews off.

## What it fetches

- The fetcher sends a `GET` to the linked address and follows at most a few redirects. By default, every request and redirect must lead to a public address.
- It reads up to 1 MiB from the start of the HTML. It looks for Open Graph tags such as `og:title`, `og:description` and `og:image`, then fills gaps from `twitter:` card tags and schema.org data in JSON-LD. When choosing a title from JSON-LD, it looks for the article headline or the name of a product or video and skips the publisher’s name. It does not run JavaScript or load scripts or stylesheets.
- If the title or image is still missing, the fetcher can follow one JSON oEmbed link: the first one the page advertises (`<link rel="alternate" type="application/json+oembed" href="…">`). Redirects on the way can add requests. It reads at most 64 KiB of the answer and uses only `title`, `thumbnail_url` and `provider_name` to fill gaps.
- As a final fallback for the title and description, it uses the page’s `<title>` and `<meta name="description">`.
- The fetcher downloads one preview image if available, up to 10 MiB. The same limit applies to a link straight to an image.
- Each request has a 15-second timeout.

## What it keeps

- The preview (title, description and picture) stays in the homeserver’s memory for one hour, so the same link shared again within that hour is not fetched again.
- The preview picture is stored as a media file on that homeserver, so chat apps can show it without contacting your site themselves. That copy stays on the homeserver like any other media.
- The page itself is not stored.

## What it does not do

- It does not pass a consent page. When a site sends it to a consent or login page elsewhere, it shows no preview at all rather than the consent page’s title. It never clicks “accept” and never sends consent cookies on anyone’s behalf.
- It does not pretend to be another fetcher: no Slack, Facebook or Google User-Agents.
- It does not send cookies or log in.
- It does not read `robots.txt`: each fetch is one page that a person shared, as with the preview fetchers of other chat services.

## Letting it in, or keeping it out

- To give Asaroton users previews of your pages, let requests with this User-Agent through to the page and its metadata, as you do for other chat-preview fetchers.
- To refuse, answer with an error status such as 403. Asaroton then shows no preview, and does not try again within the hour.

Questions: ask in [#asaroton:cluephone.org](https://matrix.to/#/#asaroton:cluephone.org) on Matrix, or see the [GitHub repository](https://github.com/Oele/asaroton).
