# EARTH-08 profile maintenance

## Preview and validate

From the repository root, run the following with Python 3.

```powershell
python -m http.server 8000 --bind 127.0.0.1
```

Open [the local preview](http://127.0.0.1:8000/preview/). The two controls simulate a narrow README and switch colour schemes. Resize the browser to check actual viewport behaviour. The preview reads README.md on every reload. Its small renderer supports the headings, paragraphs, emphasis, links, badges and picture element used here. Extend the renderer if you introduce another Markdown construct. GitHub supplies its own typography, spacing and image handling.

Run the offline checks from the same directory.

```powershell
python tools/validate.py
git diff --check
git status --short --branch
```

The validator checks SVG syntax, view boxes, titles, embedded content, local image references, Markdown image descriptions and section order. For a visual check, inspect all seven sections at 320, 375 and 1200 pixels, toggle both themes, and check the activity graphic with the system’s reduced-motion preference enabled.

## Artwork and layout

The original hero is built from editable SVG paths. An angular hood cuts across an elliptical portal above a repeating city skyline. Ink, crimson and deep blue carry the composition. Cyan marks the signal and rim light. Desktop has separate ink and paper editions. At widths up to 600 pixels a taller cover places the lettering beneath the portrait. Update all three covers together when changing the name or tagline.

Each project has an illustrated identifier derived from its subject — stacked documents, a signal trace, a tracked pose or a football pitch. Descriptions, headings and destinations live in README.md. Skills and contact badges are individual inline images so GitHub can wrap them naturally. SVGs use local system font fallbacks and contain no executable code. Slow portal and spider-silk animations run only when the viewer permits motion. The full illustration and calendar remain visible in a static renderer.

## Content sources

The degree and contact email come from the previous profile. The owner supplied the career direction, primary technologies, learning list and DataLeak description. The portfolio and public GitHub records corroborate the three linked projects. The portfolio also supplies the LinkedIn identity and the two distinct event results. The football entry distinguishes the historical analysis from future API work. No public DataLeak repository was identified under Afham08. Add a repository link when its public destination is confirmed.

- [Personal portfolio](https://muhammad-afham-ali.vercel.app/)
- [Personal Knowledge Intelligence](https://github.com/Afham08/personal-knowledge-intelligence)
- [OSMIUM, linked as NOVEN- by the portfolio](https://github.com/Afham08/NOVEN-)
- [International football results analysis](https://github.com/Afham08/international-football-results-analysis)

## Contribution signal

The graphic in assets/activity/contributions.svg is a real, checked-in snapshot. The standard-library generator reads the public [GitHub contribution calendar](https://github.com/users/Afham08/contributions), maps GitHub’s five intensity levels to the profile palette and lays out the latest 26 calendar weeks Sunday-first. Dates beyond the snapshot end stay empty. The dashed silk is decorative. Cell positions and colours encode the data.

To refresh the snapshot locally with network access, run:

```powershell
python tools/activity.py
python tools/validate.py
```

The generator validates dates and levels and replaces the asset only after rendering a complete interval. If GitHub changes the calendar markup or a request fails, the previous file stays usable.

## Publishing and workflow operation

When the owner approves publication, review the branch diff and bring the approved files into the public Afham08/Afham08 default branch. GitHub uses that branch’s README for the profile. The contribution workflow runs there daily at 03:23 UTC or manually through **Actions → Refresh contribution signal → Run workflow**. The manual branch selector must point to the default branch.

The refresh job uses a [SHA-pinned checkout action](https://github.com/actions/checkout/tree/11d5960a326750d5838078e36cf38b85af677262) and the built-in repository token with contents-write permission to commit only the generated SVG when it changes. The workflow grants no other permissions. Default-branch protection or organization policy can block the update. In that case, refresh locally and include the SVG in the normal reviewed change. A failed refresh leaves the published snapshot intact.
