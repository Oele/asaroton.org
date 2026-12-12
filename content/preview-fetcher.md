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

- One `GET` of the linked address. It follows a few redirects at most, and every hop must be a public address, never a private or internal network.
- From an HTML page it reads at most the first 1 MiB and uses only its metadata: Open Graph tags (`og:title`, `og:description`, `og:image` and the like); where those are missing, `twitter:` card tags or schema.org data in JSON-LD; and `<title>` and `<meta name="description">`. From JSON-LD it takes the headline of an article, or the name of a product, video and the like, never the publisher’s own name. It does not run JavaScript and loads no stylesheets, scripts or other files.
- If the page names a preview image, it fetches that one image as well, up to 10 MiB. A link straight to an image fetches that image, up to the same size.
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
