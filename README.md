# Christmas at 8:30

![Christmas at 8:30 poster: Oscar the Persian sits in the chair reserved for Nicole while Nicole and Will stand behind the breakfast table](docs/assets/hero-poster.png)

[Portrait one-sheet](docs/assets/poster-one-sheet.jpg) · [How the poster was made](docs/assets/POSTER-PROMPT.md)

**A Christmas romantic comedy starring Will, Nicole & Oscar.**

[![Production checks](https://github.com/Lipford-Dutch/christmas-at-830/actions/workflows/check.yml/badge.svg)](https://github.com/Lipford-Dutch/christmas-at-830/actions/workflows/check.yml) [![Publish film site](https://github.com/Lipford-Dutch/christmas-at-830/actions/workflows/pages.yml/badge.svg)](https://github.com/Lipford-Dutch/christmas-at-830/actions/workflows/pages.yml)

[Visit the film site](https://lipford-dutch.github.io/christmas-at-830/) · [Read the screenplay](production/Screenplay.md) · [Production guide](production/START-HERE.md) · [Report a shot issue](../../issues/new?template=shot.yml)

Everyone deserves a seat at the table.

A librarian who keeps a Victorian inn running has until Christmas Eve to save it. A banker offers a missing page, an unexpected connection and a reason to sit down. Oscar, the resident Persian, has already claimed his place.

## Production at a glance

| Item | Plan |
|---|---|
| Current phase | Pilot running, reported by the owner |
| Format | 30 minutes · 24 fps · 16:9 |
| Generation target | Seedance 2.5 Draft · 480p |
| Pipeline | Claude orchestration · Blender layout · Higgsfield generation · FFmpeg assembly |
| Structure | 120 slots, 119 generated clips and one local credit plate |
| Pilot | Q001, Q012, Q048, Q120 |

The poster is a composite of AI-generated stills of the cast and a dining room modeled and rendered in Blender. It is promotional art, not a film frame. The film and final likeness matching remain in production. No completed pilot or final film is represented as available.

## Explore

- [Screenplay](production/Screenplay.md), [director's guide](production/Film-Guide.md) and [project instructions](production/CLAUDE.md)
- [Editorial timeline](production/Edit.csv), [shot tracker](production/Shot-Log.csv) and [generation queue](production/Queue.json)
- [Blender stage](production/Chateau.blend) and [rebuild script](production/Blender_stage.py)
- [Runbook](production/RUN.md), [preflight](production/START-HERE.md) and [release notes](CHANGELOG.md)

## Start locally

Use Python 3.10 or newer. Run `python scripts/validate.py` for a free local check. Follow the production runbook for FFmpeg, private media bindings and generation. The repository and Actions never initiate paid generation.

The live pilot is running elsewhere. This repository provides a public planning baseline. Preserve existing live logs, provider IDs, costs and accepted takes when adopting changes.

## Public and private materials

Private album links, raw family images, voice recordings, credentials and filled API bindings are excluded. Prepare them locally under the owner's authority. Never attach them to public issues or pull requests. The published poster is the sole selected family-inspired promotional image.

## Release path

1. Review the four pilots for likeness, speech, movement and continuity.
2. Record acceptance in the private live log.
3. Complete remaining scenes within the approved production budget.
4. Finish picture, mix, captions and titles, then review the full film.

See [contributing](CONTRIBUTING.md), [security](SECURITY.md), [support](SUPPORT.md) and [rights](RIGHTS.md).
