# Golden Chyld Clothing

I built the storefront for Jay Faded’s streetwear label in Canton, Ohio. The opening films introduce the brand. The shop gives each look its own page with the photos, garment details, and sizes a shopper needs.

[Visit Golden Chyld](https://goldenchyldclothing.com/) · [Read the case study on my portfolio](https://ronnydonkor.com/projects/golden-chyld)

## What I built

- A film-led homepage with mobile cuts, still-image fallbacks, and reduced-motion support.
- A Summer Collection with four looks. Each product page has its own gallery and size selection.
- Seven campaign galleries and a studio archive of 45 photographs that visitors can filter by subject.
- A cart with size and quantity selection, accounts with saved bags, and an availability-request flow. The brand confirms stock and pricing before a purchase.
- A Cloudflare Workers API backed by D1 for accounts, bags, requests, and release-email subscriptions.

## Verification

I built all 29 storefront pages and ran the nine automated tests against a local database. The checks cover the catalog and media, account and bag behavior, availability requests, release subscriptions, stock handling, and video playback on mobile. The checkout shown on the live site accepts availability requests.

[Summer Collection](https://goldenchyldclothing.com/collections/summer) · [Campaign galleries](https://goldenchyldclothing.com/galleries) · [Studio](https://goldenchyldclothing.com/studio)

The files in [site](site/) are the pages, styles, and credited campaign assets used to feature the project on ronnydonkor.com. The case study is served at `/projects/golden-chyld`.
