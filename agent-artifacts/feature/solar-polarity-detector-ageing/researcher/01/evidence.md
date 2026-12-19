# Evidence: feature/solar-polarity-detector-ageing (researcher 01)

The paper supports three facts in the commission. First, a MAGiDiff variant given no latitude or date recovers vector-field polarity on 86.7% of test samples, against 48.7% for a variant trained so that it cannot prefer either sign. Second, a separate ResNet-50 tells cycle 24 from cycle 25 at 98.5% accuracy using filtergrams alone. Third, replacing the 304 Å channel with its dataset mean drops that classifier to 50%, while replacing 1700 Å changes almost nothing. The record is thin where the commission's angle needs it most. None of the paper's controls connects the classifier's clock to the polarity model. The authors hedge the link themselves ("may be doing this"). The ablation was run on the classifier, never on MAGiDiff. No polarity result is split by test year or by cycle. The cycle-24-to-25 result (89.7% of 16,201 samples) cannot break the angle, and it cannot support it either. That experiment used the model that is handed the cycle indicator, trained with a sign-flip augmentation that pairs every training image with both polarities. In its training data the images carry no information about the date-to-polarity mapping, so no date shortcut could be learned from them. Two independent checks complicate the "detector ageing gives a clock" mechanism. The AIA team's current degradation model (V10, the latest version in JSOC) holds the 304 Å correction constant from 18 June 2018 onward. If MAGiDiff used it, the noise signature the authors describe would be identical for late cycle 24 (June 2018 to November 2019) and all of cycle 25. The classifier was tested only on 2016 against 2024, eight years apart. MAGiDiff does not say which calibration version it used. Finally, the regression target is a Hinode/SOT-SP magnetogram resampled onto the HMI grid, not an HMI vector magnetogram, as the commission states.

## Sources

### S1. Wang & Fouhey 2026, MAGiDiff, ApJ version of record

```text
URL:         https://iopscience.iop.org/article/10.3847/1538-4357/aeb01a  (DOI 10.3847/1538-4357/aeb01a)
Kind:        primary. The authors' own paper; it owns every MAGiDiff number below.
Establishes: Firsthand: all model results, dataset splits, controls and the authors' explanation of the cycle leak.
Paraphrase:  Published 30 November 2026 (print 1 December 2026), ApJ 1012(2):275, CC BY 4.0 (Crossref license field).
             Published title: "MAGiDiff: Sampling the Photospheric Vector Field from UV/Extreme-ultraviolet Filtergrams".
             Authors: Ruoyu Wang (New York University, Courant Institute of Mathematical Sciences) and David Fouhey
             (New York University, Courant Institute and Tandon School of Engineering). Funded by NASA award 80NSSC24M0174.
Locators:    Sec. 2 (Data); Sec. 3.3 (Data Normalization); Sec. 4.3.1 (Effect of the Polarity Prior), Table 1;
             Sec. 4.6 (Cross-Solar Cycle Generalization).
Quote:       Sec. 4.3.1: "Channel ablations provide evidence that the network may be doing this."
             Sec. 4.3.1: "304 Å has a relatively low count rate and has had a nearly 10× drop in measured strength over the mission."
             Sec. 2: data "corrected for exposure time and filter degradation following R. Galvez et al. (2019)".
```

Access note: IOP returns 403 (a Cloudflare challenge) to curl. WebFetch reached the HTML full text. I checked these passages against the version of record: Table 1, the classifier figures (98.5%, AUROC 0.996; 94.7%, AUROC 0.998), the 304 and 1700 ablation sentences, the test-year sentence, the sample counts, the cycle-indicator encoding, and Sec. 4.6 (89.7% of 16,201; 83.3%). All match the arXiv text in S2 word for word. Everything else was read in S2. Capture visual assets from this version, since it carries the CC BY licence and the preprint does not.

### S2. Wang & Fouhey, arXiv:2609.40043v1 (30 September 2026)

```text
URL:         https://arxiv.org/abs/2609.40043
Kind:        primary. The same authors' preprint ("Draft version October 1, 2026"). It acknowledges an anonymous reviewer, so it is the post-review text.
Establishes: Firsthand: the full text, read end to end including Appendices A–C.
Paraphrase:  Inputs. Nine SDO/AIA filtergrams (EUV 94, 131, 171, 193, 211, 304, 335 Å; UV 1600, 1700 Å), 4096×4096 at 0.6″ sampling,
             ~1.5″ optical resolution, from the aia.lev1_euv_12s and aia.lev1_uv_24s series. Also a binary disk mask, a per-pixel
             heliographic latitude map and a solar-cycle indicator (+1 odd cycle, −1 even cycle). Latitude and cycle are
             "both derived from the SDO/AIA FITS headers" (Sec. 2). The cycle indicator is therefore computed from the observation
             date.
             Target. A Hinode/SOT-SP vector magnetogram (αB_R, αB_φ, αB_θ). The SP is a scanning-slit spectropolarimeter: two
             photospheric lines, 0.16″ sampling, ~160″ along the slit, about an hour per scan. Stokes inversion (Lites et al. 2007)
             plus ME0 180° disambiguation. Co-aligned to the SDO/HMI frame. HMI's own vector product is used only as a full-disk
             comparison (Sec. 4.7) and through SuperSynthIA for fine-tuning (Sec. 4.8).
             Split. 71,243 AIA/SP pairs, 2011–2024. Test = 2016 and 2024. Buffers excluded = 2015 Jul–Dec, 2017 Jan–Jun,
             2023 Jul–Dec. Validation = 2015 Jan–Jun, 2017 Jul–Dec, 2023 Jan–Jun. Train = the rest.
             After the 128″ crop filter: 29,112 / 6,137 / 8,307 samples.
             Physics claim. Filtergram intensities are sign-invariant: flipping the whole field gives identical images (Sec. 1, 4.3).
             Hale's law could resolve the sign given hemisphere and cycle (Sec. 1, 4.3).
             Authors' expectation. "Because the SDO/AIA filtergrams are physically corrected for instrumental degradation,
             solar cycle parity should not, in principle, be inferable from the filtergrams alone" (Sec. 4.3).
             Three training variants (Sec. 4.3.1). ±B: trained with B and −B as equally valid targets. No Polarity Prior: real
             target, no latitude or cycle input. MAGiDiff: with the prior.
             Classifiers. Separate "basic ResNet-50" models for north/south and for cycle 24/25, evaluated on the Sec. 2 split.
             Hemisphere: 94.7%, AUROC 0.998; 97.8% beyond ±25° latitude, 73.7% within ±10°. The authors attribute this to
             foreshortening and centre-to-limb cues. Cycle: 98.5%, AUROC 0.996.
             Mechanism offered. Degradation correction restores the mean but multiplies Poisson noise. Worked example: a 100 DN/s
             source (σ 10) degraded 5× reads 20 DN/s (σ √20); correction ×5 gives 100 DN/s with σ 5√20 = 22.4 DN/s.
             Ablation. Each channel was replaced with its dataset mean. Only two results are reported: 304 Å → cycle accuracy 50%;
             1700 Å → "virtually no effect".
             Authors' conclusion. Inferring cycle parity "from instrument-specific degradation, is less robust than providing it as
             input directly", so they supply the prior. Adding it "further increases overall polarity accuracy".
             Cross-cycle test (Sec. 4.6). A separate model is trained on cycle 24 only, with the prior. With probability 0.5 the
             augmentation flips the sign of all three target components and sets the cycle indicator to the cycle-25 value,
             "while leaving the UV/EUV inputs and latitude channel unchanged". It is tested on cycle-25 samples from 2020–2024
             with their true indicator: 89.7% of 16,201 at τ<1, 83.3% at τ<0.5.
             Polarity metric. τ = ‖B̂−B‖² / (‖−B̂−B‖² + δ), after 4× downsampling, on pixels |αB| > 150 Mx cm⁻². τ<1 counts as correct.
             Failure examples. Figure 15 shows two representative wrong-sign predictions of the full model, both from 2024
             (5 June and 16 July).
             Limitations (Sec. 5). Polarity errors persist even with the prior. Sometimes realizations sample both signs; sometimes
             the model consistently picks the wrong one.
Locators:    Sec. 1 ¶3 (Hale's law); Sec. 2 ¶2–5; Sec. 3.3 last ¶; Sec. 4.3 ¶1–3; Sec. 4.3.1 (pp. 10–12); Table 1 (p. 11);
             Sec. 4.3.2 (p. 12); Sec. 4.6 (pp. 17–18); Fig. 4 caption (p. 9); Fig. 5 (p. 11); Fig. 15 (p. 33);
             Sec. 5 last ¶; Appendix C.4 (augmentation reused for fine-tuning).
Quote:       Sec. 4.3.1: "Our suspicion was that the model was exploiting Hale's law by implicitly obtaining the information needed to
             use the law to assign polarity, namely latitude and solar cycle number."
             Sec. 4.3.1: "Performance in classifying the solar cycle drops precipitously to an accuracy of 50% when 304Å is replaced."
             Sec. 4.6: "These results indicate that MAGiDiff can generalize across solar cycles."
```

### S3. AIA instrument team, time-dependent response table V10, with release notes and the JSOC series

```text
URL:         https://sohoftp.nascom.nasa.gov/solarsoft/sdo/aia/response/aia_V10_20201119_190000_response_table.txt
             https://sohoftp.nascom.nasa.gov/solarsoft/sdo/aia/response/V10_release_notes.txt
             JSOC series aia.response (queried via http://jsoc.stanford.edu/cgi-bin/ajax/jsoc_info?op=rs_list&ds=aia.response&key=DATE,T_START,VER_NUM,WAVE_STR,EFF_AREA,EFFA_P1&n=2000;
             the query endpoint is recorded deliberately, because the series has no static page)
Kind:        primary. The calibration products of the instrument team (Lockheed Martin Solar and Astrophysics Laboratory;
             release notes signed by Paul Boerner for V9/V10 and Wei Liu for V8). Aligning the AIA data is what they own.
Establishes: Firsthand: the effective area by which each AIA channel's level-1 data are divided to correct for degradation,
             as a piecewise-linear function of time. Galvez et al. (S5) say this correction is applied with aia_get_response,
             and MAGiDiff follows Galvez.
Paraphrase:  For 304_THIN the table lists EFF_AREA at each interval start, with a linear slope EFFA_P1 per day. I checked that
             EA(t) = EFF_AREA × (1 + EFFA_P1 × days since T_START) reproduces the next row where no bakeout intervenes. Example:
             0.010896 × (1 − 0.000418 × 1144) = 0.00569, the 2018-06-18 value. The 304 slope is 0 from 2018-06-18 and the area
             stays 0.005686 cm² through 2030-05-01.
             The release notes say: EUV channels use SDO/EVE for 2010-05 to 2014-05. After the loss of EVE MEGS-A on 2014-05-25,
             a FISM2 proxy is used, scaled to the 2018 EVE rocket (V9). V10 de-weights "the proxy model data used after 2014-05".
             From V9 on, "For all channels, the time interval from 2020-06-01 onwards is set to have a slope of 0."
             The JSOC aia.response series holds versions 3, 8, 9 and 10. Its latest DATE is 2020-11-19T19:00:00Z (queried
             19 December 2026). Its 304_THIN V10 rows match the SSW file.
Locators:    Table rows with WAVE_STR = 304_THIN, 1600, 1700; release notes V10 items 1–2, V9 item 2, V8 items 1 and 4.
Quote:       V9 notes: "For all channels, the time interval from 2020-06-01 onwards is set to have a slope of 0"
```

### S4. Boerner, Testa, Warren, Weber & Schrijver 2014, Solar Physics 289:2377

```text
URL:         https://doi.org/10.1007/s11207-013-0452-z  (text read at https://arxiv.org/abs/1307.8045; VOR licence CC BY 2.0)
Kind:        primary. Calibration paper by the AIA team (Boerner, Schrijver: Lockheed Martin Solar and Astrophysics Laboratory)
             with CfA and NRL co-authors.
Establishes: Firsthand: AIA/EVE irradiance ratios per EUV channel from May 2010 to early 2013, and a cause for 304 Å loss.
Paraphrase:  Most channels degrade at 5%/year or less. 304 Å fell by a factor of almost 3 from May 2010 to September 2011,
             then appears to have slowed and reversed. The drop is "likely due to the accumulation of volatile contamination
             on the optics or detector". Hydrocarbon absorption is much higher above 300 Å than below 150 Å, so a thin layer could
             halve 304 Å while barely affecting 94 Å on the same telescope. The preflight calibration accuracy is about 25–28%.
Locators:    Abstract; Sec. 2.1, numbered list items 1 and 3; Figure 1 (p. 5); Table 1 (bakeout history); Sec. 3.1 (304 Å He II line).
Quote:       Abstract: "The AIA 304 Å channel, however, does show degradation by a factor of almost 3 from May 2010 through September 2011"
```

### S5. Galvez et al. 2019, ApJS 242:7 (SDOML dataset)

```text
URL:         https://doi.org/10.3847/1538-4365/ab1005  (text read at https://arxiv.org/abs/1903.04538)
Kind:        primary for the preprocessing method MAGiDiff cites. Fouhey is a co-author, so it is not independent of S1.
Establishes: Firsthand: how the degradation correction MAGiDiff "follows" is done.
Paraphrase:  Degradation is corrected "by simply applying the aia_get_response routine in the SolarSoft software package",
             i.e. the S3 tables. The paper calls the degradation "purely due to CCD corrosion" and says the time profile "is well
             understood independently of the solar-cycle". Figure 1 shows uncorrected mean counts per channel declining
             2010–2018. Figure 3 shows the corrected means.
Locators:    Sec. 2, ¶ beginning "The visible downward trend in Figure 1"; Figures 1 and 3.
```

### S6. Dos Santos et al. 2021, A&A 648:A53

```text
URL:         https://doi.org/10.1051/0004-6361/202040051  (text read at https://arxiv.org/abs/2012.14023)
Kind:        primary for its own machine-learning degradation reconstruction and for Fig. 1. Secondary for the V8/V9 curves it
             plots, which belong to S3. Boerner is a co-author.
Establishes: Firsthand: side-by-side uncorrected images from 13 May 2010 and 31 August 2019 in seven EUV channels. The 2019 304 Å
             images had to be shown in log scale "due the severe degradation". Fig. 6 plots the V8 and V9 degradation curves
             2010–2020 per channel.
Paraphrase:  The authors describe degradation as time-dependent loss of sensitivity, most pronounced in 304 and 335 Å. Since
             EVE MEGS-A was lost on 25 May 2014, the calibration curves "become noisier".
Locators:    Fig. 1 and caption (p. 2); Sec. 1 ¶3–4; Sec. 5.2 and Fig. 6 (pp. 8–9).
```

### S7. Oliveira e Silva, Selhorst, Simões & Giménez de Castro 2016, A&A 592:A91

```text
URL:         https://doi.org/10.1051/0004-6361/201527792  (text read at https://arxiv.org/abs/1606.03406)
Kind:        primary for its own measurement of corrected AIA quiet-Sun intensity. Independent of the AIA team and of the authors.
Establishes: Firsthand: under the 2014 (V6) calibration, the 304 Å response at end-2015 was ~20% of its May 2010 value (171 Å: ~86%).
             Degradation-corrected quiet-Sun 304 Å counts fell from ~100 DN to ~50 DN between late 2014 and end-2015.
Paraphrase:  The authors say this drop "could represent true solar variations" or "residual calibration issues, as the last
             calibration of the AIA responses with the EVE took place in 2014". Comparison: V10 (S3) puts 304 Å at 10.2% of its
             May 2010 value on 1 January 2016, half the V6 figure. Successive calibration versions moved this correction by about 2×.
Locators:    Sec. 2 ¶3; Fig. 2 and the paragraph beside it.
```

### S8. Hale & Nicholson 1925, "The Law of Sun-Spot Polarity", ApJ 62:270

```text
URL:         https://doi.org/10.1086/142933  (scan read at https://articles.adsabs.harvard.edu/pdf/1925ApJ....62..270H)
Kind:        primary. The original statement of the law by its discoverers (Mount Wilson Observatory, Contribution No. 300).
Establishes: Firsthand: the polarity law and its empirical base.
Paraphrase:  Polarities of about 2,200 sunspot groups were observed at Mount Wilson between 1908 and 1925, using the Zeeman triplet
             λ6173. The law covers all observations "with only 41 exceptions out of 1735 groups". A new cycle's spots appear at high
             latitude with opposite polarity in the two hemispheres. Polarity holds through the cycle while latitude decreases. The
             next cycle's high-latitude spots are of opposite polarity and begin "more than a year before the last low-latitude
             spots of the preceding cycle have ceased to appear". The full magnetic period is about 23 years.
Locators:    Abstract, p. 270. Bipolar classification with preceding/following members: pp. 271–272.
Quote:       p. 270: "The sun-spots of a new 11-year cycle, which appear in high latitudes after a minimum of solar activity, are of
             opposite magnetic polarity in the northern and southern hemispheres."
```

MAGiDiff's own wording (S2 Sec. 1): the leading polarity of bipolar active regions is opposite in the two hemispheres and reverses between consecutive cycles. The overlap Hale describes matters for the binary indicator. Near a minimum, regions of both cycles coexist on the disk while the date-derived indicator assigns all of them one cycle.

### S9. NOAA Space Weather Prediction Center, "Solar prediction scientists announce Solar Cycle 25", 15 September 2020

```text
URL:         https://www.spaceweather.gov/news/solar-prediction-scientists-announce-solar-cycle-25
Kind:        primary. The determination by the Solar Cycle 25 Prediction Panel, co-chaired by NOAA and NASA.
Establishes: Firsthand: solar minimum, and so the start of cycle 25, was December 2019, when the 13-month smoothed sunspot number
             fell to 1.8.
Locators:    First paragraphs; page dated "Tuesday, September 15, 2020 17:14 UTC".
```

Consequence for the split (S2): the training years are 2011–2014 and 2018–2022. Cycle 24 covers 2011–2014 and 2018 to November 2019; cycle 25 covers December 2019 to 2022. The test years are 2016 (cycle 24, declining phase) and 2024 (cycle 25). The paper does not say how it labelled dates near the minimum.

### S10. Geirhos et al. 2020, "Shortcut learning in deep neural networks", Nature Machine Intelligence 2:665–673

```text
URL:         https://doi.org/10.1038/s42256-020-00257-z  (text read at https://arxiv.org/abs/2004.07780)
Kind:        primary for the term's definition (Tübingen, IMPRS-IS, Toronto/Vector Institute authors). Background only.
Establishes: Firsthand: the definition. "shortcuts are decision rules that perform well on i.i.d. test data but fail on o.o.d.
             tests, revealing a mismatch between intended and learned solution." Also the recommendation that out-of-distribution
             tests reveal shortcuts.
Paraphrase:  The closest worked analogy is a pneumonia classifier that learned to identify the hospital system (e.g. from a metal
             token on the scan). Combined with each hospital's prevalence, that gave good predictions "without learning much about
             pneumonia at all". The structure matches the MAGiDiff case: an acquisition artefact identifies the context, and the
             context's base rate supplies the label.
Locators:    Sec. 1 ¶3 (pneumonia example); Sec. 4 opening sentence (definition); Sec. 6.2 (o.o.d. tests).
```

### S11. NASA Scientific Visualization Studio, "Aging (Instruments) in Space", 23 July 2021

```text
URL:         https://science.nasa.gov/svs/aging-instruments-in-space  (formerly svs.gsfc.nasa.gov/4911)
Kind:        primary for the images (NASA/GSFC; scientist William D. Pesnell, visualizer Tom Bridgman). No numbers.
Establishes: Uncorrected AIA 304 Å full-disk images from 2010-07-24, 2011-04-24, 2014-04-24 and 2021-04-24, showing progressive dimming.
Locators:    Image sequence on the page; calibration-curve plot (channels not named in the text).
```

## Contradictions

1. **Commission vs S2 on the target instrument.** The commission asks for teaching on "HMI vector magnetograms". MAGiDiff is trained on and scored against Hinode/SOT-SP vector magnetograms, resampled onto the SDO/HMI grid (S2 Sec. 2). HMI supplies the co-alignment frame and appears only in the full-disk comparison (Sec. 4.7) and as SuperSynthIA input for the STEREO/GOES fine-tuning (Sec. 4.8).

2. **Commission: "Their controls … measure how much of the polarity skill is the shortcut."** No control measures that. The 38-point gap between ±B (48.7%) and No Polarity Prior (86.7%) is polarity skill recovered from images alone. The authors attribute it to an implicitly inferred latitude and cycle (S2 Sec. 4.3.1). The evidence for that attribution comes from separate ResNet-50 classifiers. No reported experiment ablates 304 Å in the No-Prior MAGiDiff, runs it across cycles, or splits its accuracy by year. The authors' own verb is "may" (S1, S2 Sec. 4.3.1).

3. **Commission's proposed break (the cross-cycle result) does not test the angle.** The commission suggests that 89.7% on cycle 25 might show the model does not lean on the date. The Sec. 4.6 model differs from the No-Prior model in two ways (S2):
   - It is given the true cycle indicator.
   - Its training set is cycle 24 only, augmented so that each image appears with the true target under indicator −1 and with the negated target under indicator +1. The images are left unchanged.

   Within that training set, image statistics carry no information about which sign goes with which cycle. A shortcut from image to date to polarity cannot be learned from it. The test shows that a model handed the indicator can use it on later images (89.7% vs 92.7% for the main model). It says nothing about the No-Prior model's 86.7%. The two figures come from different test sets: 6,294 valid samples from 2016 and 2024 in Table 1, against 16,201 cycle-25 samples from 2020–2024. They are not directly comparable. The paper states the near-limb exclusion only for Table 1.

4. **Paper vs S3 on how large the 304 Å loss is.** S2 says "a nearly 10× drop in measured strength over the mission". Under V10 (S3), the effective area on 1 January 2016 is 10.2% of its 1 May 2010 value, a factor of 9.9. On 18 June 2018 and every later date it is 5.9%, a factor of 16.9. "Nearly 10×" matches 2016, a test year. The mission-long drop in the current table is larger. The paper does not define "measured strength".

5. **Paper's "corrected, so no clock" premise vs the calibration record.** S2 Sec. 4.3 reasons that corrected filtergrams should not reveal cycle parity, and Galvez (S5) calls the degradation profile "well understood". The record shows three complications:
   - The post-May-2014 correction rests on a FISM proxy (S3, S6).
   - The 304 Å correction for a given date moved by about 2× between the V6 and V10 calibrations (S7 vs S3).
   - Corrected quiet-Sun 304 Å counts once fell by half in a year under V6 (S7).

   A residual drift in the corrected mean is therefore a documented possibility. It is a second candidate leak beside the noise-amplification mechanism the authors propose. The paper's worked example assumes the correction restores the mean exactly.

6. **Paper's mechanism vs S3's flat segment.** Under V10 the 304 Å correction factor is constant (16.9×, relative to 1 May 2010) from 18 June 2018 onward. If MAGiDiff used V10, the noise-amplification signature would be the same for June 2018 to November 2019 (cycle 24) as for all of cycle 25. In that case the mechanism could separate eras but not the cycle boundary. The classifier's 98.5% comes from 2016 against 2024, which differ in correction factor (10.8× in mid-2016, 16.9× in 2024; my computation from S3). The paper reports no accuracy near the boundary and does not name its calibration version. The only reported ablation pair (304 Å, 1700 Å) fits the authors' story: 1700 Å is the channel the table shows changing least (77% of its May 2010 area in 2024).

7. **S5 vs S4 on cause.** Galvez et al. call the degradation "purely due to CCD corrosion". Boerner et al. attribute the 304 Å loss to "volatile contamination on the optics or detector". The article does not need a cause. If it states one, cite S4, the instrument team's paper.

8. **Untested alternative for the No-Prior 86.7%.** A model that ignores the cycle and simply learns the majority cycle's Hale pattern would score high on 2016 test samples and below chance on 2024 ones. It could reach a high overall score if 2016 dominates the test set. The paper does not give the 2016/2024 split of the 8,307 test samples (S1, checked in the version of record) or the No-Prior accuracy by year. Without those numbers this reading cannot be ruled out, and it needs no clock. Both wrong-sign examples the paper shows for the full model come from 2024 (Fig. 15). That is two hand-picked cases, not evidence.

No independent coverage or critique of MAGiDiff turned up in searches, so there is no outside view to set against the authors'.

## Numbers

Table 1 (S2 p. 11; S1 Table 1). One realization per input. Wrong-polarity rate means the fraction with τ ≥ 1. "Pass" equals 100 minus the "All" wrong rate, so the overall columns use the 6,294 valid samples.

```text
Figure: Samples per class: QS/Plage 1061 | α 455 | β 2490 | βδ 112 | βγ 1099 | βγδ 1077 | All 6294
Owner:  S2/S1 Table 1
Scope:  valid test samples (2016 + 2024), near-limb frames (≥ half of valid pixels at μ < 0.35) excluded

Figure: Distinct NOAA ARs per class: α 19 | β 61 | βδ 4 | βγ 30 | βγδ 18 | All 93
Owner:  S2/S1 Table 1
Scope:  same; 6,294 samples come from 93 active regions plus QS/plage frames, so samples are not independent

Figure: MAGiDiff ±B (no prior): Pass τ<1 48.7% | Conf. τ<0.5 41.5% | wrong: QS/Plage 51.0, α 47.7, β 50.9, βδ 68.8, βγ 52.3, βγδ 51.4, All 51.3 (%)
Figure: No Polarity Prior:      Pass 86.7% | Conf. 76.6% | wrong: QS/Plage 15.3, α 20.0, β 12.7, βδ 8.9, βγ 10.0, βγδ 13.9, All 13.3 (%)
Figure: MAGiDiff (with prior):  Pass 92.7% | Conf. 84.8% | wrong: QS/Plage 9.1, α 8.4, β 4.2, βδ 0.0, βγ 8.6, βγδ 12.0, All 7.3 (%)
Owner:  S2/S1 Table 1
Scope:  as above; authors caution βδ is 112 samples from 4 ARs (Sec. 4.3.2)

Figure: Cycle 24 vs 25 classifier: 98.5% accuracy, AUROC 0.996
Owner:  S2 Sec. 4.3.1 (confirmed in S1)
Scope:  ResNet-50 on filtergrams, test years 2016 vs 2024; test count not given

Figure: Cycle classifier with 304 Å replaced by its dataset mean: 50% accuracy; with 1700 Å replaced: "virtually no effect" (no number)
Owner:  S2 Sec. 4.3.1
Scope:  same classifier; other channels' ablations run ("each channel") but not reported

Figure: Hemisphere classifier: 94.7% accuracy, AUROC 0.998; 97.8% beyond ±25° latitude; 73.7% within ±10°
Owner:  S2 Sec. 4.3.1
Scope:  ResNet-50, same split

Figure: Cross-cycle model: 89.7% correct polarity (τ<1), 83.3% (τ<0.5), of 16,201 samples
Owner:  S2 Sec. 4.6 (confirmed in S1)
Scope:  model with prior + sign-flip augmentation, trained on cycle 24 only; tested on cycle 25, 2020–2024

Figure: Dataset: 71,243 pairs (2011–2024); after crop filter train 29,112 / validation 6,137 / test 8,307
Owner:  S2 Sec. 2 (confirmed in S1)
Scope:  test = calendar 2016 and 2024

Figure: 304 Å noise worked example: 5× degradation → corrected noise 22.4 DN/s vs 10 DN/s at mission start (source 100 DN/s)
Owner:  S2 Sec. 4.3.1 (authors' illustration, not a measurement)
Scope:  Poisson model; noise after correction scales with √(degradation factor)

Figure: 304 Å "nearly 10× drop in measured strength over the mission"
Owner:  S2 Sec. 4.3.1
Scope:  undefined metric; compare S3 below

Figure: 304 Å degradation "by a factor of almost 3" May 2010 → September 2011; most other channels ≤ ~5%/year
Owner:  S4 abstract and Sec. 2 item 1
Scope:  AIA/EVE ratio, May 2010 to early 2013

Figure: 304 Å response at end of 2015 ≈ 20% of May 2010 (171 Å ≈ 86%), under calibration V6
Owner:  S7 Sec. 2
Scope:  aia_get_response V6; superseded

Figure: Corrected quiet-Sun 304 Å ≈ 100 DN (flat to mid-2014) → ≈ 50 DN (end of 2015)
Owner:  S7 Sec. 2, Fig. 2
Scope:  V6-corrected limb-chart quiet Sun

Figure: Hale's law: 41 exceptions out of 1,735 groups; ~2,200 groups observed 1908–1925
Owner:  S8 p. 270
Scope:  Mount Wilson observations of three cycles

Figure: Cycle 25 start: December 2019, 13-month smoothed sunspot number 1.8
Owner:  S9
Scope:  Solar Cycle 25 Prediction Panel determination, 15 September 2020
```

AIA effective area as a fraction of its 1 May 2010 value, computed from the V10 table (S3). Method: EA(t) = EFF_AREA × (1 + EFFA_P1 × days since T_START), checked for continuity as described in S3. These are my computations from the instrument team's table, not figures printed by any source. Base values on 1 May 2010: 304 Å 0.09640, 1600 Å 0.01188, 1700 Å 0.03445 (cm², EFF_AREA as tabulated).

```text
date        304Å   1600Å  1700Å
2010-07-01  0.898  0.990  1.002
2011-01-01  0.592  0.961  1.010
2011-07-01  0.428  0.899  0.980
2012-01-01  0.329  0.811  0.925
2012-07-01  0.363  0.687  0.830
2013-01-01  0.391  0.648  0.810
2013-07-01  0.346  0.596  0.778
2014-01-01  0.288  0.627  0.850
2014-07-01  0.228  0.595  0.879
2015-01-01  0.159  0.564  0.878
2015-07-01  0.110  0.533  0.876
2016-01-01  0.102  0.502  0.874
2016-07-01  0.093  0.478  0.870
2017-01-01  0.084  0.463  0.869
2017-07-01  0.076  0.448  0.867
2018-01-01  0.067  0.433  0.865
2018-07-01  0.059  0.414  0.849
2019-01-01  0.059  0.391  0.825
2019-07-01  0.059  0.369  0.802
2020-01-01  0.059  0.346  0.778
2020-07-01  0.059  0.339  0.771
2021-01 … 2024-07 (every half-year)  0.059  0.339  0.771
```

```text
Figure: 304 Å correction factor (1/fraction): 9.9× on 2016-01-01, 10.8× on 2016-07-01, 11.9× on 2016-12-31, 16.9× from 2018-06-18 through 2024
Owner:  derived from S3 (V10)
Scope:  relative to 1 May 2010; the post-2018-06-18 value is a modelled constant, with the slope set to 0 from 2020-06-01 by construction

Figure: Implied noise-amplification ratio, 2024 vs mid-2016: √(16.9/10.8) ≈ 1.25
Owner:  derived from S3 using the S2 Poisson argument
Scope:  holds only if MAGiDiff used V10 (unstated)
```

## Limits

- The paper does not establish that the No-Prior MAGiDiff uses the date. The clock is shown in a separate ResNet-50, and the paper's own wording is "may be doing this".
- No reported experiment isolates how much of the No-Prior model's 86.7% comes from an inferred cycle rather than inferred hemisphere, morphology, or a majority-cycle default.
- The 2016/2024 composition of the test set and the No-Prior accuracy per year or cycle are not reported (checked in both versions).
- Classifier ablation results for 94, 131, 171, 193, 211, 335 and 1600 Å are run but not reported. The classifier's test count and its accuracy near the December 2019 boundary are also missing.
- Which AIA degradation-table version MAGiDiff used is not stated. Contradictions 5–6 hold only if it was V10 (the latest in JSOC) or another version flat after 2018–2020.
- It is unknown whether 304 Å actually kept degrading after June 2018. No source read measures it, and V10 holds it flat by construction. The NASA SVS images (S11) show continued dimming of uncorrected 304 Å images into 2021, but give no number.
- The "mean replacement drops accuracy to 50%" ablation cannot tell lost information apart from a classifier collapsing on out-of-distribution input. The 1700 Å null result is the only control offered.
- I could not open the AIA instrument paper (Lemen et al. 2012, Solar Physics 275:17, doi 10.1007/s11207-011-9776-8) or the Hinode SP instrument paper (Lites et al. 2013, Solar Physics 283:579, doi 10.1007/s11207-012-0206-3). Springer gated both. Instrument facts above come from S2's data section, S4 and S6. That 304 Å images the He II line is stated in S4 (Sec. 3.1); that it forms in the transition region (He II, T ~ 6–8 × 10⁴ K) is stated in S7 (abstract). Neither is an AIA instrument paper.
- No independent critique or coverage of MAGiDiff was found.
- Everything else the commission asked for is established: the Hale's-law primary, the cycle boundary, the AIA 304 Å degradation series, the shortcut-learning primary, and the paper's controls with exact numbers.

## Source assets

S1 (ApJ version of record, CC BY 4.0). Capture from this version, not the arXiv PDF.

```text
Asset: Figure 5, p. 11 of preprint: Hinode αB_R reference, then 16 realizations each from MAGiDiff, No Polarity Prior and ±B, wrong-sign realizations outlined in red (2016-09-05 14:48 TAI)
Shows: the three controls on one region: prior → mostly right; no prior → mostly right; ±B → about half flipped
Crop:  keep all four column headers and the red outlines; the colour scale note (−3000 to 3000 Mx cm⁻²) is in the caption, retain or restate it

Asset: Table 1, p. 11
Shows: overall pass rates and wrong-sign rates by Mount Wilson class for the three variants
Crop:  better redrawn from the Numbers section than captured; if captured, keep the Samples and Distinct NOAA ARs rows

Asset: Figure 4, bottom row hexbins (p. 9)
Shows: the faint y = −x branch: pixels with roughly right magnitude and wrong sign
Crop:  keep the 1:1 and fit lines and the axis labels; omit the histograms if space is short
```

```text
Asset: S2/S1 Section 4.3.1 worked noise example
Shows: why a corrected image can still carry a date: noise after correction grows as √(degradation)
Crop:  not a figure; redraw as a diagram from the numbers (100 DN/s, σ 10 → 20 DN/s, σ √20 → ×5 → 100 DN/s, σ 22.4)
```

S3 (AIA V10 table): no figure. The Numbers series supports a line chart of 304, 1600 and 1700 Å area over 2010–2024. Shade the test years 2016 and 2024 and mark December 2019 (S9). Mark 2018-06-18 onward as a modelled constant, not a measurement, and label it that way in the caption.

S4 (CC BY 2.0 VOR):

```text
Asset: Figure 1, p. 5: AIA/EVE irradiance ratio for seven EUV channels, mid-2010 to early 2013
Shows: 304 Å falling well below the other channels, with bakeout jumps
Crop:  keep the legend and the 304 trace; the time axis ends in 2013, so the caption must say so
```

S6 (A&A; licence is EDP's, so check reuse terms before capture):

```text
Asset: Figure 1, p. 2: uncorrected images from 13 May 2010 (top) and 31 August 2019 (bottom) in seven EUV channels
Shows: the 304 Å dimming at a glance
Crop:  the 304 Å pair alone suffices; the caption must state that 304 Å is shown in log scale

Asset: Figure 6, p. 9: V8/V9 degradation curves 2010–2020 per channel, with CNN reconstructions
Shows: the calibration curve the commission asked for, from the instrument team's version
Crop:  the 211/304/335 panel; keep the V9 curve and the 25% band; the CNN traces can be omitted
```

S11 (NASA SVS, public domain):

```text
Asset: four uncorrected 304 Å full-disk frames (2010-07-24, 2011-04-24, 2014-04-24, 2021-04-24)
Shows: the detector getting dimmer, extending past the dates in S4 and S6
Crop:  all four dates with their labels; state that these are uncorrected
```

S8 (Hale & Nicholson 1925): None found that shows the law across cycles. A diagram drawn for the article from the p. 270 statement fits better.

S5, S7, S9, S10: None found.

## Discarded

```text
https://aiapy.readthedocs.io/en/stable/generated/gallery/instrument_degradation.html: tool documentation; confirms only that corrections are fetched from JSOC's latest version; no 304 Å numbers or text
https://ui.adsabs.harvard.edu/abs/1925ApJ....62..270H/abstract: redirects to a client-side app (scixplorer) that returns no text; replaced by the ADS scan PDF in S8
https://link.springer.com/article/10.1007/s11207-011-9776-8: Lemen et al. 2012, gated behind Springer login (also tried the PDF with a browser user agent); not read
https://link.springer.com/article/10.1007/s11207-012-0206-3: Lites et al. 2013, gated as above; not read
https://hesperia.gsfc.nasa.gov/ssw/sdo/aia/response/: SSW mirror returned an empty reply; replaced by sohoftp.nascom.nasa.gov (S3)
https://www.lmsal.com/solarsoft/ssw/sdo/aia/response/: 403; replaced by sohoftp.nascom.nasa.gov (S3)
WebSearch summaries for "MAGiDiff … shortcut": returned only the paper and unrelated Fouhey work; one summary misstated Table 1 (said the no-prior model was near chance), which the paper contradicts
```
