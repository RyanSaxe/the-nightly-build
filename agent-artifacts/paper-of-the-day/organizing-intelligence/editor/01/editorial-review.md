# Editorial review: paper-of-the-day/organizing-intelligence (editor/01)

## Correct

From the draft alone, the thesis is that Imas, Koh, and Legg's 108-page Google DeepMind model (*Organizing Intelligence*) separates task competence from multi-agent coordination to explain how complementary human teams beat average-human AI, how crossing the coordination threshold triggers a market phase transition into giant firms, and how firm reorganization can reverse fixed-team wage effects, while single-model scaling ceilings, selective empirical calibration, static equilibrium assumptions, and econometric non-identification limit its macro forecasts.

Four claims sit under that thesis:
1. **Mosaic intelligence and the Coasean ceiling.** Under harmonic-mean competence and split-attention scaling, complementary human teams reach the interior of convex hull $E(H)$ ($L = 5$ vs. minimal AGI's $1.69$), finite optimal scale $m^* = \phi/(1 - \bar{y}_*) - 1$ holds below $\bar{y}_* = 1$, and supercooperation ($\gamma^M > 1$) collapses replicated markets into one giant firm that shrinks under finite demand.
2. **Four regimes and displacement curvature.** Sorting AI by competence and coordination separates continuous within-firm exit (strictly concave cost-adjusted average-product envelope) from cliff displacement across pure human and pure AI firms (strictly convex envelope).
3. **Affine bids and wage reorganization.** Equilibrium firm bids are affine hyperplanes pivoted at $(y^M, r)$, and differentiating wages shows scale, mix, and cohort reorganization terms stay first-order and can reverse the fixed-firm technology effect (nesting Acemoglu and Restrepo at $\gamma = 1$).
4. **Empirical and formal limits.** Homogeneous agent teams hit a diversity ceiling (Bertalanič and Fortuna), the focal paper's empirical citations omit key caveats (Cemri et al., Kim et al., Ord, Brynjolfsson et al., Yotzov et al. / Humlum and Vestergaard), static replacement stability omits dynamics and Shahidi et al.'s external-market contraction alongside appendix seams (B.1, B.2, E.2), and market observables leave competence regimes unidentified (Aparicio and Zofío's Theorem B).

Every mathematical calculation in Section 2, Appendix E, Table 1, Eq. 1–3, and all 16 live `href` URLs (all HTTP 200) and `data-nb-kind` tags (14 `primary`, 2 `secondary`) held under direct verification against `paper.pdf` and the cited primary documents, including a character-for-character match on the verbatim abstract. Six factual or citation breaks surfaced on reopening the primary sources and were fixed directly:
- **Footnote 38 inversion (`paper.pdf`, Section 7.2, p. 52, fn. 38).** The draft stated that Ord's `~2×` speedup at `2×` cost was something "footnote 38 omits." Reopening page 53 of the PDF showed footnote 38 explicitly acknowledges that Ord's $\gamma^M$ range ignores economically valuable speedups. Rewrote the sentence to state that footnote 38 acknowledges the speedup caveat while leaving $\gamma^M$ unadjusted, citing `[1]`.
- **Unsourced secondary figure on Noam Brown (`s12`, Dwarkesh Podcast vs. `s11`, Toby Ord).** The draft attributed `(88 hours, 5 million messages)` solely to `[12]`. Reopening the Dwarkesh transcript verified `10,000` agents and `88 hours` (and `130 billion tokens`), whereas `5 million messages` appears only in Ord's secondary LessWrong post (`[11]`). Cut `5 million messages` so the sentence reports only what `[12]` establishes.
- **Imprecise unit and mismatched date on Kim et al. (`s10`, arXiv:2512.08296).** The body wrote `260 runs` rather than `260 controlled configurations`, and `#s10` listed only `(Apr. 2026)` while the prose cited `(2025)`. Fixed both to `260 controlled configurations` and `(Dec. 2025; rev. Apr. 2026)`.
- **Missing focal-paper citations on page-52 audits (`paper.pdf`, Section 7.2, p. 52).** The prose critiqued the focal paper's citations of Cemri et al., Brynjolfsson et al., and Yotzov et al. without attaching `[1]` locators for pages 9 and 52. Added `Section 2.3, p. 9; Section 7.2, p. 52` citations to `[1]`.
- **Rounding mismatch, imprecise axiom label, and dek claim.** In Section 2.2, `5.0 per worker (29.76 total)` broke hand arithmetic ($6 \times 5.0 = 30.00$); replaced with `4.96 per worker` (exact $1.8 \times G(3/4)$). Replaced `Lipschitz exponent γ` with `asymptotic power tail m^{γ(ν)} whose exponent γ is Lipschitz under mixing` (`paper.pdf`, p. 17). Corrected the dek's claim that identification proofs "constrain its phase transition" to "undercut its macro forecasts." Added Imas's University of Chicago and Koh's Columbia University co-affiliations (`paper.pdf`, p. 1) and corrected `#s6` to *The Economics of Intelligence*.

## Reads well

Five cuts removed slop, self-reference, and leaked phrasing:
- **Leaked exemplar wording (`voice-guide.md` / Roughgarden).** `verdict` wrote `"Static replacement stability defines outcomes that persist once reached"`, echoing Roughgarden's `"outcomes that, once reached, persist"`. Rewrote in plain article prose (`"replacement stability leaves out transition dynamics"`).
- **Briefing self-reference (`orientation` closer).** Cut `"Auditing this model against its appendices, multi-agent experiments, and a December 2026 identification paper separates what the algebra proves from where its empirical claims break"`, which narrated the article's own review and used an abstraction as an actor.
- **Empty edge openers (`four-regimes`, `stress-tests`).** Deleted `"Three results stand out."` (fails the placeholder test) and `"Four fault lines appear when the model meets its cited experiments, its appendices, and December 2026 econometric work."` (scaffolding metaphor).
- **Puffery and lecturing edges (`verdict`).** Replaced `"earns a lasting place"` with `"establishes three results aggregate task models miss"`, and replaced the imperative closer (`"Use these equations... Treat the supercooperative singularity..."`) with a declarative summary of what the equations explain versus what stays a stylized boundary case.
- **Dangling setups.** Added Section 2's 14-human economy introduction and deep/niche market definitions (`P = 0.3`, `P(Q) = 0.3(1 - Q/200)`) before `P = 0.3` and `m* = 6` appear, defined `ν`, `L(ν)`, `S(ν)`, and `F^T` where first used, and linked the wage-reversal walkthrough directly to Figure 4b rather than "Figure 25 of the paper" alone.

Headline, dek, and all seven section headings avoid the recent `paper-of-the-day` molds (`turns X into Y`, semicolon deks, comma+"and" headings, `"Where ... stops"`, and `"The next ... is therefore..."` closers).

## The experience

Rendered inspection (`nb preview`, `nb render-check`, and Playwright screenshots at 1280px and 390px) caught four visual defects that were fixed and re-verified:
- **Table 1 uppercase header collision.** CSS `text-transform: uppercase` rendered `Niche (N = 1): Q, p (P)` as `NICHE (N = 1): Q, P (P)` and `Regime (θ, y_*^M)` as `REGIME (Θ, Y_*^M)`, erasing the distinction between internal price `p` and demand price `P`. Replaced case-sensitive symbols in `<th>` with plain labels (`Regime`, `Deep market`, `Niche (N = 1)`, `Spec. pay (emp.)`, `Coord. pay (emp.)`) and documented `p/P` in the caption.
- **Fig. 2(b) undefined label and colliding jump line.** Removed the undefined `(j = 50)` from the x-axis, removed the dotted jump line colliding with the dashed `γ^M = 1` threshold, and labeled panel (b) explicitly in the caption as a schematic reconstruction of Fig. 31 (`50 of 100 tasks automated`).
- **Fig. 4(b) arrow piercing curve.** Moved the vertical blue `Reorganization overrides tech` arrow left to `x = 264` and shortened its tip to `y = 117` so it spans the gap cleanly below the adjusted-firm wage curve.
- **Fig. 3(b) label crowding.** Nudged `4.58` and `0 at θ=3.30` off the dot and line.

What this piece gives beyond its sources: it reconstructs Imas, Koh, and Legg's 108-page equilibrium model in self-contained equations and diagrams while auditing its load-bearing supercooperativity assumption, empirical citations, and appendix caveats directly against the cited multi-agent studies and Aparicio and Zofío's December 2026 non-identification proof. That aligns with `draft-handoff.md`'s original-work sentence, and the headline holds as the piece's largest claim.

## Edits

- Rewrote `nb-meta.dek` and `.nb-dekline` so non-identification undercuts macro forecasts rather than constraining the phase transition.
- Added University of Chicago and Columbia University co-affiliations in `orientation` and cut the self-referential closing sentence.
- Introduced Section 2's 14-human economy and deep/niche demand curves in `mosaic-intelligence`, fixed `5.0` to `4.96` per worker with `G(3/4) ≈ 2.755`, and tightened baseline prose.
- Clarified Ronald Coase's ceiling, `ν`, `L(ν)`, `S(ν)`, and `γ` Lipschitz-under-mixing in `coasean-ceiling`.
- Cleaned Fig. 2(b)'s threshold line, removed `(j = 50)` from the x-axis, and labeled panel (b) as a schematic reconstruction of Fig. 31 (`50 of 100 tasks automated`).
- Replaced case-sensitive math in Table 1 headers (`p (P)`, `θ`) with uppercase-safe headings and moved `p/P` notation into the caption; deleted `"Three results stand out."`.
- Nudged crowded `4.58` and `0 at θ=3.30` labels in Fig. 3(b).
- Linked the wage-reversal paragraph to Figure 4b, defined `F^T` cleanly, and moved Fig. 4(b)'s blue arrow to stop below the curve.
- Deleted the scaffolding opener in `stress-tests`, corrected footnote 38's speedup acknowledgment, removed the unsourced `5 million messages` claim from `[12]`, changed Kim et al.'s `260 runs` to `260 controlled configurations`, and added `[1]` locators for the page-9/52 empirical audits.
- Replaced puffery, leaked Roughgarden wording, and the imperative closer in `verdict`, and updated `#s6` title and `#s10` date in `#sources`.
- Re-stamped (`words=3380`, `reading_minutes=15`, `sources=16`), passed `nb check` (`BLOCK: 0`, `verdict: PUBLISHABLE`), and passed `nb render-check` (`390px viewport, no overflow, styles attached (Newsreader), no page errors`).

## Decision

approve — every mathematical claim, citation, diagram, and prose edge now matches the primary sources and editorial standards with `nb check` and `nb render-check` green.
