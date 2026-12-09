# Commission: feature/soil-drying-warming-experiments

Date: 2026-12-09. Authorized by `nb duty` (open section, no commission queue). Template: `article`. Strict: 600–1,200 words, 2–4 flex sections, at least 5 sources.

## Assignment

- **Subject.** Beem-Miller et al., "Soil drying with experimental warming depends on ecosystem type and warming method: first results of SWEDDIE", Earth System Science Data 18, 9205–9221, published 2 December 2026 (https://essd.copernicus.org/articles/18/9205/2026/). SWEDDIE pools soil temperature and moisture records from whole-soil-profile field warming experiments (23 in the final paper; the discussion preprint, essd-2026-23, said 26).
- **The finding to test and show.** Warming dried soils at most sites and drying scaled with the warming applied, but how much depends on ecosystem (forests most, tundra wetter) and on how the plots were heated: aboveground heating's effect weakens with depth and belowground heating's strengthens, so "warmed by X °C" means different things across experiments. The researcher confirms or corrects each part from the paper itself, with figure and table locators.
- **Original work to aim for.** Make the warming method's effect concrete: a drawn depth profile of the temperature difference each heating method imposes, and what that does to comparing per-°C drying rates across sites. If the dataset (Zenodo 10.5281/zenodo.18237778) or the paper's tables let the writer recompute or re-sort a comparison the paper does not print, that is the piece's own contribution; the researcher says whether that is feasible.
- **Why now.** Published 2 December 2026, with an open dataset and R package.
- **Sources.** The paper, the dataset record, the R package/GitHub repository, the preprint and its public review discussion (for what changed from 26 to 23 experiments, if the record says), and at least one or two of the underlying site experiments' own papers (e.g. a deep-soil heating experiment) for the heating method. Every source is opened; locators recorded.

## Shape

Five-minute read. Open with the finding in two or three sentences, then each section built around a visual (diagram of heating methods by depth, a comparison by ecosystem, a chart from published values), with short prose on how to read it. The reader profile is CS/maths/ML; define soil-science terms (volumetric water content, whole-soil-profile warming) at first use.

## Boundaries

No claims about global soil-moisture projections or climate feedbacks beyond what the paper itself states and locates. Do not generalize from a single site.

## Recent patterns to break (last three features)

- Headlines were long declarative sentences stacked with a number ("Offshore turbines counted from orbit have stayed within 4% of China's official capacity since the 2021 rush"). Deks stacked a second set of figures after a participial opener ("Summed at the ratings ..., the mainland turbines ..."). Keep the headline shorter and the dek to one detail.
- First sections recently opened on a count or a posting date ("7,919 turbines, each dated by ...", "Two tables posted on 3 December"). Do not open on the publication date or a count.
- The last two features were earth-science measurement pieces (El Niño indices, turbines from orbit). Lead with what is new about the experiments, not with "how the measurement is made".

## Production

Per `nb production-policy --series feature`: writing coach capable/low, researcher capable/high, writer capable/high, editor inherit/high (required). Runtime: capable = Sonnet; inherit = the orchestrator's model. No deviation.

## Neighbouring articles this run

Daily brief 2026-12-09 (news and technology items; it will not cover this paper) and the RL lesson on generalized advantage estimation.

## Decision recorded (orchestrator, after researcher/01)

The research does not support the angle as first stated. Per the evidence record: the paper's §3.2 says moisture change "was not strongly related to the degrees of imposed temperature change"; only boreal forest shows a per-°C slope away from zero (−0.42 % VWC per °C); §3.1 finds neither depth trend significant; the "forests dried most" result carries the paper's own caveat that forests were also warmed most. The article's argument is therefore: across the pooled experiments, how many degrees a plot was warmed says little about how much its soil dried, and the clearest drying comes from the setup where the heating method itself changes the air (SPRUCE's enclosed forced-warm-air peatland plots, which the paper ties to humidity). The depth-profile visual stays, built from the researcher's SPRUCE recompute (realized warming rising with depth against the nominal +9 °C), labelled as the article's own recompute from the SWEDDIE dataset. Any statement that boreal forest means SPRUCE plus B4WarmED Ely is the researcher's reading of Fig. 4's legend, so attribute it to the figure or omit it. Do not state the depth-method contrast as a finding; the paper found it not significant.
