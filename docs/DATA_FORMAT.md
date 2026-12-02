# Input data format

## Required

| Field | Rule |
|---|---|
| Property name | Required. Used as the folder name. Distinguish same-name properties by city or branch. |
| Property details | Location, room types, selling points, price, real reviews. Give what you have; the assistant asks for what is missing. |

## Preferred detail fields

- Location: address, nearest landmark, walking time to the main attraction, transport notes.
- Rooms: room type names, size, bed type, view, facilities, what is included.
- Selling points: what a guest actually notices (balcony, projection, snack bar, host service).
- Honest drawbacks: entrance hard to find, street noise, parking fee. These make the note credible.
- Price: only what the guest can verify. No price promise such as "lowest on the web".
- Reviews: verbatim guest comments with a source. Do not invent scores or quotes.
- Photos: a folder of the property's own images for the cover. The first four are used.

## Missing information

1. If details are vague, look up public pages first (Ctrip / Qunar listings and reviews).
2. If core facts (location, room types, key selling points) are still unavailable, ask the user.
3. Never fill gaps with invented room types, prices, scores or reviews. Mark unknowns as unknown.

## Compliance fields the assistant must check

- Absolute claims: best, No. 1, top, absolutely, lowest price on the web.
- Engagement bait: like and follow, share to win, giveaways.
- Price promises, off-platform contact details, invented data.
- External images: author credit and `is_original=false`.
