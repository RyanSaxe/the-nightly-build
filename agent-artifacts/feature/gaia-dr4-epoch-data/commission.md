# Commission: feature/gaia-dr4-epoch-data

Edition: scheduled run, 2026-12-03. Siblings: the Daily Brief (told not to cover
Gaia DR4) and a Reinforcement Learning lesson on probe environments for DQN.

## The story

ESA and the Gaia Data Processing and Analysis Consortium (DPAC) released Gaia
Data Release 4 on 2 December 2026, covering 66 months of observations (25 July
2014 to 20 January 2020). A scout's unverified reading of the release pages:
about 2.8 billion sources; a main source table of about 2.0 billion rows; an
epoch astrometry table of about 130 billion records (62 TB); epoch photometry of
about 122 billion records; about 400 TB in total against about 10 TB for DR3.
Every figure has to come from the release's own pages and documentation.

## The angle to test

DR4 is the first Gaia release to publish the individual per-transit
measurements for every source, where DR3 published mostly one fitted solution
per source. The piece shows what those time series make possible that a fitted
solution could not: in particular astrometric detection of companions
(exoplanets, brown dwarfs, binaries) from a star's wobble across its transits,
and anyone refitting a source's motion themselves. Draw the mechanism: how a
star's positions on successive scans become a parallax, a proper motion and,
with a companion, an orbit. Use the release's own tables for the data side (how
the record counts and volumes grow from DR3 to DR4 and where the volume sits).

The researcher should find what DPAC itself publishes in DR4 on companions
(candidate counts, validation, known issues) and what the documentation says is
still preliminary. If DR4's exoplanet or binary products are not yet published
or are thin, the piece centres on the epoch data and the mechanism and says
plainly what is not yet out. If the evidence points to a stronger angle, the
researcher reports it and I decide.

## Boundaries

- Five-minute read, strict 600 to 1200 words, 2 to 4 flex sections, at least 5
  sources. Open with the finding in two or three sentences, then one visual per
  section with short prose.
- Primary sources are ESA and DPAC pages, the DR4 documentation, and DPAC
  papers. Press coverage gives context only.

## Recent-pattern notes (for writer and editor)

Recent features repeatedly took a report's headline figure and showed that its
own tables qualify it ("randomised the scan, not the AI", "counts the pandemic
years", "averages ... into 25x"). Do not make that the frame here unless the
evidence forces it. Recent headlines ran long with a possessive party up front
("Sweden's...", "Microsoft says its own...") and a clause after a comma; prefer
a shorter, plainer claim. Avoid the antithesis headline ("X, not Y").

## Decisions after research (researcher/01)

- Angle, as decided: DR4 is the first Gaia release with epoch astrometry for
  stars (per-transit records for about 2.8 billion sources), and DPAC's own
  companion searches modelled only a small part of them (the exoplanet pipeline
  about 5.8 million sources, mostly within 200 pc; the unresolved-binary
  pipeline about 118 million). The piece draws how per-transit positions become
  a fitted motion and an orbit, shows the companion counts DPAC published
  against DR3, and shows how few of the sources those searches touched. The
  data-volume breakdown is optional and secondary.
- Do not say "first release with per-transit measurements" (DR3 had epoch
  photometry for variables and solar-system epoch astrometry). Use "six-parameter"
  for DR4's standard solution, never "five-parameter".
- Every exoplanet and binary count is a DPAC count of candidates, attributed to
  the document that gives it. Where ESA's story page and the documentation
  disagree, use the documentation and state the disagreement only if the piece
  relies on that number; otherwise leave the disputed number out.
- Do not compare total volumes across releases (formats differ).
