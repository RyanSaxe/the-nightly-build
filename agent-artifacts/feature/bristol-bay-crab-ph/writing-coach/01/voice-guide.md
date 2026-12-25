# Voice guide: feature/bristol-bay-crab-ph

## How this piece should sound

This is a short explanatory feature for readers who know what a carbonate system or a saturation state is, or can follow one defined in a clause. The register is that of a practitioner explaining a mechanism to a colleague in another field: plain declarative sentences, the field's own terms (aragonite saturation, Ω, alkalinity, dissolved inorganic carbon, undersaturated, bottom water) used without apology and defined once where a reader might stall. The voice is calm. The chemistry is the interesting thing, and nothing needs to be raised in volume to hold attention.

Ciechanowski's air-pressure passages show how to carry a mechanism one causal step at a time, each sentence handing a single cause to the next. Freshening and CO2 uptake both lower aragonite saturation by different routes, and the drawn mechanism will read best if the prose beside it walks those routes in the same stepwise way, naming what moves and in which direction, and saying in so many words what the reader should watch for in the figure. Where a common intuition is wrong (about what melt water or added carbon does to the carbonate balance), his "perhaps surprisingly" turn shows how to flag it without drama.

Roser's chart prose shows how to tell a technical reader how to read a figure: what is on each axis, what scale, what the shape of the line means, and what the data does not cover. The corrosive-volume chart and any pH or saturation scale may call for exactly this, including a plain statement of the series' period, region and owner where those limit what the chart can show. His habit of stating a mechanism as a regularity and then testing it against a case where cause and effect could run the other way is useful where the evidence on drivers is an attribution or a model and not an observation.

Potter shows how a narrative of numbers stays readable: figures arrive inside sentences that already say why they matter, and where the evidence is thin he says "possibly" and leaves it there. Model outputs, lab thresholds and observed values in this piece belong to different owners and scopes; the material may call for keeping each attached to its source in the sentence, and for hedging exactly as far as the evidence asks and no further. At five minutes there is room for a few sentences per visual, so the prose around each chart should do the reading-instructions work and leave the rest to the figure.

## Bartosz Ciechanowski, "Airfoil"

Source: https://ciechanow.ski/airfoil/

> "It’s easy to see that a larger number of collisions on the left side of an object would start to exert a net force pushing that object to the right, but, perhaps surprisingly, the same rules apply to any chunk of air itself. In the demonstration below, I once again made one half of the test volume contain more particles than the other half. As you unpause the demonstration, observe the average velocity of molecules in the marked out section of air:"

Checked: https://ciechanow.ski/airfoil/ (raw HTML via curl), retrieved 2026-12-25
He extends a rule the reader already accepts to a case they would not expect, flags the surprise with two words, and then tells the reader exactly which quantity to watch in the figure. The "I" who set up the demonstration is the person on the page: he built the figure and says what he did to it.

> "The particles on the more occupied side can easily travel to the less crowded side, because there are fewer particles there to collide with and bounce back from. Additionally, each particle in the less populated section is more likely to hit a particle in the more populated section, which will typically cause that particle from the desolate side to bounce back where it came from. The particles end up, on average, traveling from the area of high pressure to the area of lower pressure."

Checked: https://ciechanow.ski/airfoil/ (raw HTML via curl), retrieved 2026-12-25
Two separate causes are given in two sentences, and the third states their combined effect with "on average" keeping it honest. The words are concrete (crowded, desolate, bounce back), and the choice of "desolate" is a small sign of a particular writer enjoying the image.

> "The underlying particle nature also shows us that pressure is never negative. Without any particle collisions, we reach the lowest possible pressure of zero. Beyond that, any impacts on the surface of an object create some amount of positive pressure."

Checked: https://ciechanow.ski/airfoil/ (raw HTML via curl), retrieved 2026-12-25
A boundary of the quantity is derived from the mechanism rather than asserted, in three short sentences. It shows how a scale's floor or threshold can be explained by what is physically happening.

## Max Roser, "Why did renewables become so cheap so fast?"

Source: https://ourworldindata.org/cheap-renewables-growth

> "The fact that both metrics changed exponentially can be nicely seen in this chart because both axes are logarithmic. On a logarithmic axis, a measure that declines exponentially follows a straight line . This straight line that represents the relationship between experience — measured as the cumulative installed capacity of the technology — and the price of that technology is called the learning curve of that technology."

Checked: https://ourworldindata.org/cheap-renewables-growth (raw HTML via curl), retrieved 2026-12-25
He explains the axis choice, then what a shape on that axis means, then names the shape, so the reader can read the chart before being told the conclusion. The aside defining "experience" inline is the habit of someone who expects readers to check the figure themselves.

> "On the vertical axis you see again the LCOE price for electricity and on the horizontal axis you now find the cumulative installed capacity. As in the solar module chart, both variables are plotted on logarithmic scales so that the line on the charts represents the learning rate for these technologies. But note that this data does not cover the 15-year span of the previous charts, but only the decade from 2010 to 2019."

Checked: https://ourworldindata.org/cheap-renewables-growth (raw HTML via curl; a footnote marker "25" sits between the first two sentences and is omitted), retrieved 2026-12-25
Plain reading instructions, axis by axis, followed by a limit on the data stated before anyone could misread it. The "But note" is a careful person anticipating a mistake a reader would otherwise make.

> "How do we know that increasing experience is causing lower prices? After all, it could be the other way around — production only increases after costs have fallen. In most settings, this is difficult to disentangle empirically, but researchers François Lafond, Diana Greenwald, and Doyne Farmer found an instance where this question can be answered."

Checked: https://ourworldindata.org/cheap-renewables-growth (raw HTML via curl), retrieved 2026-12-25
He raises the objection to his own causal claim, admits it is usually hard to settle, and names the researchers who found a test. Attribution and the limits of evidence are handled in the open.

## Brian Potter, "The Rise and Fall of the Plasma Screen"

Source: https://www.construction-physics.com/p/the-rise-and-fall-of-the-plasma-screen

> "TV screens used cathode ray tubes (CRTs), which used a magnetically deflected beam of electrons to paint an image on a glass screen. This beam redrew the entire screen 30 times a second, which meant that a computer had to feed the CRT screen a constant stream of high-bandwidth video data."

Checked: https://www.construction-physics.com/p/the-rise-and-fall-of-the-plasma-screen (raw HTML via curl), retrieved 2026-12-25
The mechanism is given in one sentence and its consequence, carried by a single number, in the next. The figure is there because it explains the problem, not as decoration.

> "Willson’s design also required each individual cell to have its own resistor to prevent an electric arc forming between the electrodes, which was projected to add significant manufacturing difficulties on a full-sized display: a 500x500 pixel screen would require 250,000 individually attached resistors."

Checked: https://www.construction-physics.com/p/the-rise-and-fall-of-the-plasma-screen (raw HTML via curl), retrieved 2026-12-25
A qualitative difficulty is made concrete by doing the arithmetic for the reader after a colon. Potter's engineer's interest in what it takes to build a thing shows in which number he chooses to compute.

> "But the most important issue was likely manufacturing: it proved harder to achieve high yields and low manufacturing costs with plasma screens than with LCD screens, possibly because manufacturers invested far more in LCD manufacturing than they did plasma."

Checked: https://www.construction-physics.com/p/the-rise-and-fall-of-the-plasma-screen (raw HTML via curl), retrieved 2026-12-25
He gives a judgment ("most important") with "likely", and the proposed cause with "possibly", grading his confidence word by word. The person is visible in being willing to name a verdict while marking exactly how sure he is.
