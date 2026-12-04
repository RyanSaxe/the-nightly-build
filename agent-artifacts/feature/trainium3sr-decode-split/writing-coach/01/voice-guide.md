# Voice guide: feature/trainium3sr-decode-split

## How this piece should sound

This is a five-minute feature for ML engineers who have shipped production systems and know what a matmul, an HBM stack and a batch are. The register is one engineer explaining a machine to another at a whiteboard: first person plural where the arithmetic is being done together, plain declaratives where a fact is being stated, and the hardware's own vocabulary (cycles, bytes per second, FLOPs, lines, tiles, links) without apology or gloss. Horace He's "Making Deep Learning Go Brrrr" is the nearest register: he writes "big chonky matmuls" and "slooooowwww" in the same paragraphs as exact teraflop figures, and the jokes never replace a number.

The material may call for back-of-envelope arithmetic, and when it does, the three writers below show how to put it on the page. Dan Luu states the model he is using ("our cartoon model of a CPU") before he computes with it, so a reader can see which assumptions the result depends on. He walks a sequence of designs and attaches a cost to each, so the comparison falls out of the figures. He's and Luu both write the arithmetic out in the sentence, with the operands visible, where a reader can redo it; follow that where the piece's own figures allow, and give the source's precision and no more.

Where an analogy helps, Fabian Giesen shows how to make one work for an engineer: he maps every element of the office to a named hardware part in parentheses, then returns to the real hardware and says where the analogy stops. An analogy for how work splits across chips or devices earns its place only if each part of it corresponds to a part of the machine. If a plain diagram does the job, the diagram wins, since the press asks for a drawing of the mechanism and the series builds each section around a visual. Prose around a diagram can tell someone how to read it and what follows from it, the way Luu names each axis of his pipeline diagrams before he walks through them.

Treat the reader as able to follow a derivation and impatient with throat-clearing. Giesen's caveats section is a model for qualifications: he names the topologies his account does not cover, which a reader can check. Where the reporting leaves something unmeasured, say so in that concrete way. None of these writers narrates the article to the reader, and none closes on a moral; Giesen's last paragraph returns to the physical point he has been making.

## Horace He, "Making Deep Learning Go Brrrr From First Principles"

Source: https://horace.io/brrr_intro.html

> "So, you want to improve the performance of your deep learning model. How might you approach such a task? Often, folk fall back to a grab-bag of tricks that might've worked before or saw on a tweet. "Use in-place operations! Set gradients to None! Install PyTorch 1.10.0 but not 1.10.1!""

Checked: https://horace.io/brrr_intro.html (raw HTML via curl), retrieved 2026-12-04
He opens on the practitioner's actual situation and mocks the folklore with three slogans, the last one absurdly specific. The joke depends on knowing the field, which tells the reader at once that the writer has been in that position himself.

> "For example, if we perform x.cos().cos(), usually we need to perform 4 global reads and writes.
> x1 = x.cos() # Read from x in global memory, write to x1
> x2 = x1.cos() # Read from x1 in global memory, write to x2
> But, with operator fusion, we only need 2 global memory reads and writes! So operator fusion will speed it up by 2x."

Checked: https://horace.io/brrr_intro.html (raw HTML via curl), retrieved 2026-12-04
A general claim about fusion is reduced to the smallest example that shows it, and the memory traffic is counted line by line in code comments. The speedup is derived from a count anyone can repeat, and the exclamation mark is his own pleasure at how simple it is.

> "The primary reason overhead is such a pernicious problem is that modern GPUs are really fast. An A100 can perform 312 trillion floating point operations per second (312 TeraFLOPS). In comparison, Python is really slooooowwww. Benchmarking locally, Python can perform 32 million additions in one second.
> That means that in the time that Python can perform a single FLOP, an A100 could have chewed through 9.75 million FLOPS."

Checked: https://horace.io/brrr_intro.html (raw HTML via curl), retrieved 2026-12-04
Two figures from different worlds are divided into one ratio a reader can hold. He measured one of them himself ("benchmarking locally"), and the stretched spelling is the only decoration in a paragraph otherwise made of numbers.

## Fabian Giesen, "Why do CPUs have multiple cache levels?"

Source: https://fgiesen.wordpress.com/2016/08/07/why-do-cpus-have-multiple-cache-levels/

> "You have a desk (the L1 data cache). On your desk are the files (cache lines) you're working on right now, and some other files you recently pulled and are either done with or expect to be looking at again. Working with a file generally means looking at the individual pages it contains (corresponding to bytes in a cache line). But unless they're on your desk, files are just treated as a unit."

Checked: https://fgiesen.wordpress.com/2016/08/07/why-do-cpus-have-multiple-cache-levels/ (raw HTML via curl), retrieved 2026-12-04
Each object in the analogy carries its hardware name in parentheses the first time it appears, so the analogy and the mechanism are read together. The last sentence states a real property of caches (whole-line granularity) in office terms.

> "As an aside: as a programmer, it's easy to ignore how much cache bandwidth is needed to fetch instructions, but it's quite a lot. For example, when not running code from the uOp cache, all Intel Core i7 CPU cores can fetch 16 bytes worth of instructions from the L1 instruction cache, every cycle, and will in fact keep doing so as long as instruction execution is keeping up with decoding. At 3GHz, we're talking on the order of 50GB/s per core here, just for instruction fetches"

Checked: https://fgiesen.wordpress.com/2016/08/07/why-do-cpus-have-multiple-cache-levels/ (raw HTML via curl), retrieved 2026-12-04
He turns a per-cycle spec into a per-second bandwidth in one step (16 bytes times 3 GHz) and states it as an order of magnitude, not false precision. He names the blind spot as one he shares with the reader ("as a programmer").

> "Hardware doesn't work like that. Pieces aren't magically connected through an invisible ether. Modules A and B aren't abstract concepts; they're physical devices, actual tiny machines, that take up actual physical area on a silicon die. Chips have a "floor plan", and that's not a vague nod or an in-joke; it's an actual 2D map of what goes where. If you want to connect A to B, you need to run an actual, physical wire between them."

Checked: https://fgiesen.wordpress.com/2016/08/07/why-do-cpus-have-multiple-cache-levels/ (raw HTML via curl), retrieved 2026-12-04
Short flat sentences correct a software engineer's assumption with physical facts: area, wires, a floor plan. The repeated "actual" is the writer's insistence and reads as one person pressing a point he cares about.

## Dan Luu, "Branch prediction"

Source: https://danluu.com/branch-prediction/

> "One way you might design a CPU is to have the CPU do all of the work for one instruction, then move on to the next instruction, do all of the work for the next instruction, and so on. There's nothing wrong with this; a lot of older CPUs did this, and some modern very low-cost CPUs still do this. But if you want to make a faster CPU, you might make a CPU that works like an assembly line."

Checked: https://danluu.com/branch-prediction/ (raw HTML via curl), retrieved 2026-12-04
He starts from the simplest design and says plainly that it is a legitimate one still in use before moving to the faster one. Being fair to the baseline is how he earns the reader's trust for the comparison that follows.

> "If we predict that every branch is taken, we might get 70% accuracy, which means we'll pay the the misprediction cost for 30% of branches, making the cost of of an average instruction (0.8 + 0.7 * 0.2) * 1 + 0.3 * 0.2 * 20 = 0.94 + 1.2. = 2.14. If we compare always predicting taken to no prediction and perfect prediction, always predicting taken gets a large fraction of the benefit of perfect prediction despite being a very simple algorithm."

Checked: https://danluu.com/branch-prediction/ (raw HTML via curl), retrieved 2026-12-04 (the doubled "the the", "of of" and "1.2." are in the source)
The arithmetic sits inside the sentence with every operand visible, and the conclusion is stated only after the number is on the page. "Might get" marks the 70% as an estimate without any display of caution.

> "Compared to a one-bit scheme, a two-bit scheme can have half as many entries at the same size/cost (if we only consider the cost of storage and ignore the cost of the logic for the saturating counter), but even so, for most reasonable table sizes a two-bit scheme provides better accuracy."

Checked: https://danluu.com/branch-prediction/ (raw HTML via curl), retrieved 2026-12-04
The comparison is held at equal cost, and the parenthesis states exactly what the equal-cost assumption leaves out. That is a qualification a reader can check, and it shows an engineer who knows where his own model is simplified.
