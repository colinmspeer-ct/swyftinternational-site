# swyftinternational-site

Static site for **Swyft International**: done-for-you recruiting of overseas talent, a branch of Swyft (Swyft Solutions LLC).

- Preview (GitHub Pages, project path): https://colinmspeer-ct.github.io/swyftinternational-site/
- Canonical host (not attached yet): https://swyftinternational.com/
- No `CNAME` file on purpose. Add it only after Colin approves the preview.

## How it is built

`scripts/build.py` (Python 3, no dependencies) writes plain HTML into the repo root. The built HTML is committed, so Pages serves the branch root as-is.

```bash
python3 scripts/build.py   # rebuild every page, sitemap.xml, robots.txt, llms.txt
python3 scripts/check.py   # links, one H1 per page, unique titles, JSON-LD, click depth
python3 scripts/make_og.py # regenerate assets/og-image.png (needs Pillow)
```

All internal links and assets are **relative**, so the same files work under `/swyftinternational-site/` and at the domain root. Canonicals, Open Graph, JSON-LD and `sitemap.xml` always point at `https://swyftinternational.com/`. `404.html` sets a `<base>` with a few lines of inline JS, because GitHub Pages serves it at any depth.

The lead forms work the same way as on swyft-hq.com: they open the visitor's email app addressed to `colin@swyft-hq.com` (`assets/site.js`, with a `mailto:` form action when JS is off).

## Content rules

- Terms come from https://swyft-hq.com/international/ only: 33% success fee on first-year salary, client pays the salary directly, $500 deposit (credited toward the fee) only for a new search, 90-day free replacement. Do not add numbers.
- Sample candidate profiles are fictional and must stay labeled that way.
- No invented stats, testimonials, client names, logos, or street address.
- Open items are listed in `TODO.md` and as `TODO(Colin)` HTML comments.

## Going live (only after Colin approves)

1. Add a `CNAME` file containing `swyftinternational.com`, then set the custom domain in Settings > Pages.
2. DNS (Namecheap is the registrar, but the domain currently uses AWS nameservers, so change the records in AWS or switch to Namecheap DNS first). Do not touch MX/email records.
   - Apex A: 185.199.108.153, 185.199.109.153, 185.199.110.153, 185.199.111.153
   - Optional AAAA: 2606:50c0:8000::153, 2606:50c0:8001::153, 2606:50c0:8002::153, 2606:50c0:8003::153
   - `www` CNAME: colinmspeer-ct.github.io
3. Turn on Enforce HTTPS once the certificate is issued.
4. Link swyft-hq.com/international/ to the new site (separate change in the swyft-hq repo).
