# woolbully-wintergames

Website for Woolbully Wintergames 27 (26–28 February 2027, Ulbølle Forsamlingshus).
Live at https://woolbully-wintergames.pages.dev/

## Files

- `site/index.html`: the front page (games, programme, prices, practical info).
- `site/billetter/index.html`: the ticket page with the embedded Billetfix shop.
- `site/style.css`: the styles for both pages.
- `site/vaedder.png`, `site/favicon.png`, `site/apple-touch-icon.png`: images.
- `drafts/options.html`: design options from the redesign, kept for reference.

The site is plain HTML and CSS with no build step. Edit the files and open `site/index.html`
in a browser to check the result.

## Things that are written in more than one place

- The menu and the footer are in both pages.
- The sign-up deadline, the Billetfix link and the contact email appear in several places; search for them.
- The paper of `vaedder.png` is tinted to the page colour (`--bg` in `style.css`). If that colour changes,
  the image has to be tinted again. It was made from the poster of the previous Woolbully: crop the ram, lift the paper to
  white, darken the pencil lines, multiply with the page colour and save at double size (420 x 782 on the page).

## Publish

The site is hosted on Cloudflare Pages as a direct upload of the `site` folder:

    npx --yes wrangler@4.166.0 pages deploy site --project-name woolbully-wintergames --branch main

The wrangler version is pinned because newer versions crashed on Node 23.1.
