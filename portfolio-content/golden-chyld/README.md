# Golden Chyld Clothing

I designed and built a streetwear storefront around Golden Chyld’s campaign footage. Eleven shots open the homepage, from a cobalt jersey beside a classic car to the Chosen One barbershop shoot. Shoppers can enter the Summer Collection or open the photo gallery from the middle campaign.

[Live store](https://goldenchyldclothing.com/) · [Portfolio case study](https://ronnydonkor.com/projects/golden-chyld)

## Design and motion

- The opening loops silently in 10.875 seconds. Separate wide and portrait edits keep the clothes in view. Matching first frames cover loading, and reduced-motion settings show a still.
- Barlow Condensed Black and Instrument Serif shape the campaign headings. The About portrait floats against the red studio background.
- All Photos gathers 49 photographs. The viewer waits for each image to load before changing the caption and works with a keyboard.
- Four sold-out Summer Collection looks have dedicated product pages. Visitors can subscribe to hear about future releases.

## Accounts and verification

The Cloudflare Workers backend uses D1 for account sessions, carts and release subscriptions. A shopper can confirm their password to sign out on every device. Revoking sessions preserves the saved cart and leaves other customers signed in.

The release builds 30 pages and passes 20 automated tests. The checks cover account separation, repeated password attempts, inventory, subscriptions and mobile video delivery.

[Summer Collection](https://goldenchyldclothing.com/collections/summer) · [All photos](https://goldenchyldclothing.com/galleries) · [About](https://goldenchyldclothing.com/about)

The [site files](site/) contain the public portfolio pages and campaign artwork used in the case study.
