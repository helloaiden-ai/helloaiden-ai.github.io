# Dengchi Ai | Product & Business Analysis

[Open my portfolio](https://helloaiden-ai.github.io/) · [Get in touch](https://helloaiden-ai.github.io/#contact)

I use search trends, marketplace data and customer surveys to decide what products to test and how to measure the results.

## Selected work

| Product question | Interactive study | Analysis repository |
| --- | --- | --- |
| Should a pet aftercare provider pilot a custom figurine? | [3D-Printed Pet Memorials](https://helloaiden-ai.github.io/reports/pet.html) · [Business analysis](https://helloaiden-ai.github.io/pet-loss-and-remembrance/research.html) · [Four-page brief](https://helloaiden-ai.github.io/pet-loss-and-remembrance/brief.pdf) | [Founder case and survey of 242 pet owners](https://github.com/helloaiden-ai/pet-loss-and-remembrance) |
| Would fans buy a new merchandise format? | [Love and Deepspace in Japan](https://helloaiden-ai.github.io/reports/game.html) | [Character interest, supply and preorder design](https://github.com/helloaiden-ai/GameIP-Market-Analysis) |
| How dependent is the selection on a few sellers? | [Mercari Japan](https://helloaiden-ai.github.io/reports/mercari.html) | [Seller concentration and title classification](https://github.com/helloaiden-ai/mercari-marketplace-analysis) |
| How much does a model improve on city medians? | [Housing prices in India](https://helloaiden-ai.github.io/reports/housing.html) | [Grouped holdout validation](https://github.com/helloaiden-ai/housing-price-validation) |

## Run locally

Open `index.html` in a browser. JavaScript enables project filters, a copy-email button where supported, and interactive report controls. The founder case uses the artwork, research and PDF hosted by the [original project](https://helloaiden-ai.github.io/pet-loss-and-remembrance/).

The landing page uses local fonts and custom SVG illustrations. No build step, external font provider or account is required.

## Maintain the site

- Edit the visible copy and links in `index.html`.
- Adjust the layout and interactions in `assets/home.css` and `assets/home.js`.
- The four pages in `reports/` are snapshots of public reports, each with a link back to the portfolio and the original source repository.
- To update a report, review the public files in its `docs/` directory, check their Git blob IDs and update the matching entries in `tools/reports.py`. With the four repositories cloned as siblings, run `python tools/reports.py`. Use the script's path options for other checkout locations.
- To also make a complete offline edition with local copies of the concept art, business analysis and PDF, run `python tools/reports.py --offline ../portfolio-offline` with Python 3.10 or later.
- GitHub Pages serves the root of `master`. The Jekyll configuration excludes development files and unused legacy template directories.

The original template license and third-party notices are retained in [LICENSE](LICENSE) and [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).
