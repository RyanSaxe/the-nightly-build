# Editorial review: feature/east-asia-offshore-turbine-count (editor/01)

## Correct

Thesis, from the draft alone: summed at its own listed ratings, the EA-OWT mainland inventory lands within 4% of NEA's grid-connected capacity from end-2022 on, and the one large gap, 2021, runs the wrong way for a method that sees towers before connection. Claims under it: (1) the 2021 bar is a subsidy-deadline rush, concentrated off Jiangsu, after which counts fall while ratings double; (2) the capacity check holds at 2.5–3.9% from end-2022, and Taiwan's count check holds at 371 against 374; (3) First_Year can sit a year from commissioning in both directions, early at Ishikari and Jeju Hallim and, on our inference, late in 2021.

How each held:

- Headline. Broke. "Satellite counts ... match its official figures except in 2021" claimed three things the record does not support. Counts were never compared with China's figures, only count times compiled rating against capacity. A 2.5–3.9% surplus, built on ratings partly compiled from official records, is close agreement but not a match. And "except in 2021" implied 2019 and 2020 were checked, which they were not: the first NEA point is end-2021. Rewritten to "within 4% ... since the 2021 rush". That holds at every point from end-2022. It also holds if NEA's November 2024 end-2023 figure (37.70 GW, an installed basis) replaces the derived 37.34 GW, which gives +1.9%.
- Byline fact. Broke. The first author is Fangxiong Wang (the paper's citation_author metadata and author JSON), not "Fei Wang". Fixed.
- Recomputed against the record: 24,559/26,390 = −6.9%; 31,234/30,380 = +2.8%; 38,410/37,340 = +2.9%; 42,893/41,270 = +3.9%; 45,747/44,610 = +2.5%; 14,143/16,900 = −16.3%; 2,523/772 = 3.3×; 2.146/16.90 = 12.7%, so 87% in the second half; 2022 surplus 6,675 − 3,990 = 2.7 GW against a 2021 deficit of 2.8 GW. All hold.
- NEA derived points (brief point 3). The arithmetic is right (30.89 − 0.51; 38.17 − 0.83), and both releases print those values (checked on nea.gov.cn). The draft's "NEA never stated end-2022 and end-2023 totals" said more than the record does. The record says only that none was found, so I narrowed it to "We found no NEA statement". This is an edit to what the record supports, not cover for thin reporting.
- 2021 explanation (brief point 2). The prose already labelled it "Our explanation, which the paper does not test", but the sentence before that label stated "The shortfall turns up a year later" as fact. I replaced it with the two figures and let the reader set them side by side. The Paper is cited as secondary, attributed in prose, and I opened it: it attributes 214.6万千瓦 to "国家能源局发布的最新数据". A search found no NEA original. I kept the figure because the commission permits it as an attributed secondary inside a labelled explanation. Then I tested the inference against the CSV. Of the 972 new mainland turbines in the 2022 layer, 498 are rated 6.8 MW or less, against 2,284 of 2,523 in 2021 and 11 of 697 in 2023. That is consistent with rush-era turbines dated a year late, so I added it in one sentence. It cuts the other way too: the Jiangsu band, which supplied 1,101 of 2021's turbines, adds only 25 in 2022, so whatever lag exists did not come mostly from Jiangsu. The page does not claim it did. A further secondary seen in search (People's Daily, 3.82 GW offshore added in Q1–Q3 2021) would put the concentration in Q4. It is not in the record and I did not use it.
- Taiwan (brief point 4). The coordinate rule is stated in the Fig. 1 caption, and Taiwan is now named in the opening count and in the Fig. 2 caption ("Taiwan removed by the Fig. 1 rule"), because the mainland capacity figure depends on the split too. The 374/367 figures were checked against the Energy Administration reprint.
- Policy documents. NDRC 882号 section 二 item (四) and 财建〔2020〕4号 section 一 item (一) were reopened and match the paraphrases. "the last year a Chinese offshore project could connect and keep its subsidy" overreached, since new projects got none at all. Narrowed to "an approved Chinese offshore project".
- Ratings provenance. The quote "government, project, EIA, manufacturer, and public technical records" is the Cap_MW row of Table 1, verbatim. "Some ratings are wrong" generalised from one case. It is now "Not every rating is right", which the Jeonnam 1 case proves. GWEC 2026 p.39 confirms nine SG11.0-200.
- Other paper quotes ("imagery-inferred first appearance ...", "a pixel-wise arithmetic mean", "differences in usable imagery could delay ...") are verbatim in Methods.
- Hrefs. Every printed href returns 200 on its source. figshare's DOI resolves to the v7 landing page (202 bot gate, the page serves). Kinds: s4 and s12 are correctly secondary. GWEC is primary for its own project and market figures. No independence is claimed that the piece lacks: the page says the capacity side is partly built from the official side.

## Reads well

Went:
- "Set beside them, the released file holds up." It said nothing, and the next sentence carries the finding.
- "A small surplus is the expected direction, since a tower stands before its turbine is connected." The point is the article's own but the wording came from the commission ("appears ... when its tower is visible, not when it is commissioned"). Rewritten in the article's terms: what the detector counts and what NEA counts.
- "Two documents set the deadline." This cleared the throat before the two documents, and the space went to the word budget.
- The repeat of Taiwan's 371 against 374 in section 3, already given in the opening. Replaced with what that section adds: 367 of the 374 were connected, so the file's 371 sits between installed and connected.
- "Vietnam lies outside the study area." Nothing on the page brings up Vietnam.
- The closer "once the 2021 rush has settled into the composites" was a figure of speech, and "a year either side of its grid connection" stated the inferred direction as fact. The closer now says the totals can be checked and the years cannot, naming which direction is observed and which is inferred.
- "Elsewhere the field runs early": "field" could read as a wind field. Now "First_Year".

Recent record: the old section 3 heading repeated the dek's figure range. The old section 4 heading ("runs late in 2021 and early elsewhere") had the same shape as 7 Dec's "Older El Niños gain on RONI, recent ones lose". Both were rebuilt in different shapes. The old dek gave a range against a total, close to the recent two-figure deks. The new dek carries one figure, the 2021 shortfall, which the headline leaves out. Korea is now "South Korea" throughout.

## The experience

The rating-provenance paragraph moved from the end of section 2 to the head of section 3, so the reader learns "turbines × rating" right before the chart that plots it. Section 2 now ends on the counts-down, ratings-up sentence its heading promises. Section 4 now opens with the −6.9% the dek leads on, which the draft's body never stated. Fig. 1 (stacked bars with mean rating), Fig. 2 (line against NEA markers, derived points hollow) and the Fig. 3 SVG were checked against the record and render cleanly at 1280 px light and 390 px dark and light, with no horizontal scroll. The −6.9% label in Fig. 2 touches the line but reads. Captions stay factual, and Fig. 3 is marked conceptual with the inference named.

What it gives beyond the sources: the paper never sets its inventory against any official figure. This piece does that, finds the totals sound from end-2022 and the dating loose by a year in both directions, and shows the 2021 shortfall reappearing in 2022 in rush-era turbine sizes. That matches the writer's original-work sentence, with the rating evidence added.

## Edits

- Headline: "Satellite counts of China's offshore turbines match its official figures except in 2021" → "Offshore turbines counted from orbit have stayed within 4% of China's official capacity since the 2021 rush" (h1, title, nb-meta).
- Dek rewritten around the end-2021 −6.9% shortfall and the compiled ratings.
- "Fei Wang" → "Fangxiong Wang".
- Opening sentence: "visible from orbit in Chinese, Korean and Japanese waters rose" → a satellite inventory "off China, Taiwan, South Korea and Japan grew".
- Cut "Set beside them, the released file holds up."; added the s2 cite to the 2.5–3.9% sentence (the satellite side), which also fixes citation order.
- Taiwan opening clause now says the file labels Taiwan China.
- "a Chinese offshore project" → "an approved Chinese offshore project".
- Cut "Two documents set the deadline."
- Moved the 万千瓦 / ratings-provenance / Jeonnam 1 paragraph to open section 3; "Some ratings are wrong" → "Not every rating is right"; "Korea's" → "South Korea's".
- Section 3 heading and id: "From 2022 the imagery runs 2.5 to 3.9% above NEA" → "The file sits within 4% of NEA from end-2022".
- Fig. 2 caption: added "(Taiwan removed by the Fig. 1 rule)".
- Tower-before-connection sentence rewritten; "NEA never stated" → "We found no NEA statement of".
- Taiwan paragraph in section 3 rewritten to 374 installed, 367 connected, 371 between.
- Japan/Vietnam sentence: Vietnam clause and the s1 cite cut.
- Section 4 heading and id: "First_Year runs late in 2021 and early elsewhere" → "First_Year and commissioning can sit a year apart".
- Section 4 opening: added end-2021 −6.9% against 26.39 GW; replaced "The shortfall turns up a year later" with the 2.7/2.8 GW comparison stated as figures; added the 6.8 MW-or-less share (498 of 972 in 2022; nine in ten in 2021; almost none in 2023).
- "follows from the method" → "comes from the method".
- "Elsewhere the field runs early" → "Elsewhere First_Year runs early"; "Korea commissioned" → "South Korea commissioned".
- Closing paragraph rewritten: totals checkable and within 4% from end-2022, years not; early at Ishikari and Jeju Hallim, late on the 2021 figures.
- Restamped: 1,197 words, 13 sources.

## Decision

approve. With the headline narrowed, the byline corrected and the 2021 inference held to its label, every claim on the page is supported by the record or the sources I reopened.
