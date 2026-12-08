# Voice guide: feature/east-asia-offshore-turbine-count (01)

## How this piece should sound

This is a short explanatory feature for a general reader who has never seen a Sentinel-2 image and does not know what a feed-in tariff deadline does to a construction schedule. Write it as an analyst who has opened the CSV and is reporting what it says, in plain declarative sentences. Each section is built on one figure. Let the prose say what the figure means and why, and leave the reader to see the bars. Roser's "Look at the change in solar and wind energy in recent years" shows how much one sentence pointing at the chart can do before the explanation starts.

A count of turbines means little on its own. Where a number lands, the material may call for the comparison that gives it scale, as Ritchie sets 3 Wh against a whole day's electricity use. Here the obvious scales are the earlier year, the other countries in the inventory and the official capacity figures. When the satellite count and an official figure come apart, explain the mechanism. Ember's heatwave passage shows the form: it names the cause and puts a size on it. For this piece the mechanism is what the imagery records (a standing tower) against what a statistics agency records (a grid connection). Ember shows how to keep the figures exact without letting them crowd the sentence.

Define the method's terms (detection, the date a turbine first appears) where they are first needed, the way Roser explains LCOE from the point of view of someone building a plant. Where the evidence does not settle something, such as whether a jump was rushed construction or a dating artefact, say so in the plain first person or the plain passive that Ritchie uses, and do not hedge every sentence. At 600–1200 words there is no room for a scene-setting opening. Start with the turbines.

## Max Roser, "Why did renewables become so cheap so fast?" (Our World in Data)

Source: https://ourworldindata.org/cheap-renewables-growth

> "This chart here is identical to the previous one, but now also includes the price of electricity from renewable sources. All of these prices — renewables as well as fossil fuels — are without subsidies. Look at the change in solar and wind energy in recent years. Just 15 years ago, it wasn't even close: it was much cheaper to build a new power plant that burns fossil fuels than to build a new solar photovoltaic (PV) or wind plant."

Checked: https://ourworldindata.org/cheap-renewables-growth (raw HTML via curl), retrieved 2026-12-08
He tells the reader what changed between this chart and the last one and settles the caveat that matters, subsidies, before anyone asks. Then he points once and explains with a comparison, without walking through the lines year by year. "It wasn't even close" is his own voice and it sits inside an otherwise exact passage.

> "The first price point for usable solar technology that I can find is from the year 1956. At that time, the cost of just one watt of solar photovoltaic capacity was $1,865 (adjusted for inflation and in 2019 prices). One watt isn't much. Today, one single solar panel of the type homeowners put on their roofs produces around 320 watts of power."

Checked: https://ourworldindata.org/cheap-renewables-growth (raw HTML via curl), retrieved 2026-12-08
"That I can find" puts the researcher on the page and states the limit of the search honestly. "One watt isn't much" is four words that turn a unit the reader can't picture into something on their own roof.

## Hannah Ritchie, "What's the carbon footprint of using ChatGPT?" (Sustainability by Numbers)

Source: https://www.sustainabilitybynumbers.com/p/carbon-footprint-chatgpt

> "The key number in Andy's analysis — and what you'd get from previous ChatGPT vs. Google search comparisons — is 3 Wh (Watt-hours). That's the amount of electricity that's used when you ask ChatGPT a question. On its own, that number is meaningless. So let's give it some perspective."

Checked: https://www.sustainabilitybynumbers.com/p/carbon-footprint-chatgpt (raw HTML via curl), retrieved 2026-12-08
She names the number, says what it measures in one sentence, and then admits it means nothing yet. Saying that plainly is what makes the following comparison feel necessary and not decorative.

> "I cannot say for certain that 0.3 Wh is the best "updated" number. But I'd bet that the real number is closer to 0.3 than to 3 Wh. I mentioned this in my previous article, but let me say again how crazy I think it is that we're left debating the order-of-magnitude energy use of LLMs. We're not just talking about whether it's 3, 3.5 or 4 Wh."

Checked: https://www.sustainabilitybynumbers.com/p/carbon-footprint-chatgpt (raw HTML via curl), retrieved 2026-12-08
The uncertainty is stated once, with a judgment attached, and then she says what kind of uncertainty it is: an order of magnitude, not a decimal. Her frustration with missing data is personal and specific, which is the analyst's voice, not an op-ed's.

## Euan Graham, Nicolas Fulghum and Katye Altieri, "Global Electricity Review 2025" (Ember)

Source: https://ember-energy.org/latest-insights/global-electricity-review-2025/

> "Renewable power sources added a record 858 TWh of generation in 2024, 49% more than the previous record of 577 TWh set in 2022. The record increase in renewables coupled with a small increase in nuclear output of 69 TWh brought low-carbon power to 40.9% (12,609 TWh) of the mix in 2024, compared with 39.4% in 2023."

Checked: https://ember-energy.org/latest-insights/global-electricity-review-2025/ (raw HTML via curl), retrieved 2026-12-08
Each figure arrives with the comparison that makes it a record: the previous record and its year, last year's share. Units and years are never left for the reader to infer. The authors stay in the background here, and the work they did shows in which pairs of numbers they chose to set side by side.

> "Hotter temperatures were the main driver of the rise in fossil generation: without this, fossil generation would have risen by only 0.2%, as clean electricity generation met 96% of the demand growth not caused by hotter temperatures. The increase in global fossil generation in 2024 (+245 TWh) was virtually identical to that seen in 2023 (+246 TWh) despite the substantial difference in rates of demand growth."

Checked: https://ember-energy.org/latest-insights/global-electricity-review-2025/ (raw HTML via curl), retrieved 2026-12-08
The passage separates a headline change into its cause and the remainder, and gives a number for each part. The second sentence points out a coincidence in the data that a reader skimming the chart would miss. This is the analyst's own decomposition, not something the raw series shows.
