# solvoj.net

Solvoj's website: a short landing page and the pages for IMb Scanner, with (to come) its free IMb decoder, guides and use cases. Built with [Astro](https://astro.build), served by GitHub Pages at https://solvoj.net.

## Pages

| Path | What it is |
|---|---|
| `/` | Landing page: what Solvoj makes, with a card for each app |
| `/imb-scanner/` | IMb Scanner: what it reads, screenshots, free and Pro, privacy, store badges |
| `/imb-scanner/decoder/` | *To come.* The free IMb decoder, running in the browser |
| `/imb-scanner/guides/<slug>/` | *To come.* what-is-an-imb, stid-table, check-a-mailing, barcode-wont-read |
| `/imb-scanner/use-cases/` | *To come.* |

Support and the privacy policy stay in the [legal](https://github.com/Solvoj/legal) repo, at `solvoj.github.io/legal/imb-scanner/`.

## Rules

- **Every page's wording is approved by the maintainer before it's published**, like the store texts.
- **No analytics, no cookies, no third-party requests.** The font is served from the site. Installs from the site are measured in the stores: every store link carries a campaign tag (`src/data/imb-scanner.ts`).
- **Claims match the store listings.** What the app does, what Pro adds and what stays on the device are worded as in the Play and App Store descriptions.
- **No script on any page but the decoder's.** The decoder ships as a minified bundle built from the private `daft-reader-decoder`; its source is never committed here.

## Working on it

The site builds with [Bun](https://bun.sh); Node isn't needed.

```bash
bun install
bun --bun run dev       # http://localhost:4321
bun --bun run build     # into dist/
```

Pushing to `main` builds and deploys through `.github/workflows/deploy.yml`. After each deploy, its `indexnow` job sends every page in the sitemap to IndexNow (Bing, Yandex and others). The key is the file `public/e6f54b2e5c20acd4f4a47c9c443a8b88.txt`, public by design; to change it, rename the file, put the new key in it and in the job's `KEY`.

Search engines: Google Search Console and Bing Webmaster Tools. Bing's ownership file is `public/BingSiteAuth.xml`; keep it.

## Assets

- `src/assets/imb-scanner/`: the app icon and three phone screenshots (`screen-*.png`), copied from `imb-reader-android/fastlane/metadata/android/en-US/images/`.
- `src/assets/imb-scanner/label-*.png`: four label readings, captured on the emulator with `tools/label-screenshots/` (IMb Scanner 1.8.1). From this folder, with the app repo beside it and its emulator booted and the debug app installed (its `tools/emulator/README.md`): `python3 tools/label-screenshots/label_scenes.py ../imb-reader-android/build/emulator/scenes` (needs Pillow), then `tools/label-screenshots/capture_labels.sh OUT_DIR`. The scenes are drawn labels. The app is told each 1D barcode's text through the debug build's `fakeLabel`, as the store screenshots are; the Data Matrix (`label-package.png`, the IMmb's details) is read for real, from the app repo's `build/label-check/png/immb_priority.png` (run its LabelSamplesTest first).
- `public/og/imb-scanner.png`: the 1200×630 picture link previews show, on every page (Open Graph and X cards). `python3 tools/og-image/make.py` draws it from the icon and two IMb screenshots (needs Pillow); redraw it when those change.
- Structured data: `Base` takes a `jsonLd` object. The home page describes Solvoj (Organization), `/imb-scanner/` the app (MobileApplication, free). No rating is given: Google shows stars only from real ratings.
- `public/badges/`: the official store badges. Google Play's PNG is cropped to the badge's edges (its 41 px transparent margin removed); Apple's SVG is as downloaded from developer.apple.com.
- The barcode on `/imb-scanner/` is USPS's sample from the IMb specification (USPS-B-3200), encoded by daft-reader-decoder.
