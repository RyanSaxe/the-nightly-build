# Commission: feature/solar-polarity-detector-ageing

Authorized by `nb duty` for 2026-12-19: open series, no commissions queued. One article. Template `article`. Strict word band 600–1200, 2–4 flex sections, at least five sources.

## Topic decision

A scout considered three candidates. The Microsoft 365 outage of 12–13 November was rejected because the paper already published `feature/microsoft-365-gateway-cascade` (27 November) from the same final report. The Project Zero Linux IP-fragmentation race (18 December) was rejected for lack of numbers to show. Chosen: Wang and Fouhey, "MAGiDiff: Sampling the Photospheric Vector Field from UV/EUV Filtergrams", *The Astrophysical Journal* 1012:275, published 30 November 2026 (https://iopscience.iop.org/article/10.3847/1538-4357/aeb01a).

## The angle to test

The model infers the sign of the Sun's photospheric magnetic field from ultraviolet images, which carry no direct polarity signal. Hale's law flips leading-spot polarity each solar cycle, so knowing the date gives away much of the polarity. The authors show that the images leak the date: a ResNet-50 tells cycle 24 from cycle 25 at 98.5% accuracy, and replacing the AIA 304 Å channel with its mean drops that to about 50%, which they put down to that channel's loss of sensitivity over the mission. Their controls (polarity prior on and off; sign-randomized; train on cycle 24, test on cycle 25) measure how much of the polarity skill is the shortcut.

The researcher's job includes trying to break this: in particular, whether the cycle-24-to-25 result (89.7% on 16,201 samples) shows the model does not lean on the date, since a date shortcut learned on cycle 24 would give cycle 25's flipped polarities wrong. The article reports whichever reading the paper's numbers support. If the shortcut turns out to be a minor side result, the article's finding becomes what the controls do show; tell me before the writer is briefed.

Readers build ML systems in production. They know shortcut learning in general; what they don't have is this case's physics and its controls. Teach Hale's law, what AIA filtergrams and HMI vector magnetograms are, and why a detector ageing gives a model a clock, in that order, only as much as the argument needs.

## Visuals the evidence may support

A diagram of Hale's polarity law across cycles 24 and 25; a drawing of the leak (detector sensitivity over time → image statistics → date → polarity); the paper's ablation numbers as a comparison; the AIA 304 Å degradation curve from a calibration source if one can be cited. Build each section around one.

## Recent patterns to break (last five features)

- Headlines are long single-clause claims, often with a number or time span ("Debris lay at Shap for 90 minutes after…", "Counting bank holidays adds a tenth…"). Deks name an institution and a number joined by "and" or "which". Vary the build.
- Several recent openings name the investigating body in the first sentence with its report date. Open on the finding instead.
- Do not frame the piece with the Clever Hans horse; it is the stock shortcut-learning opener.

## Neighbours in this edition

Daily Brief (US news and technology; it will not carry this paper) and an RL lesson on bandits and UCB. No overlap.

## Roles

- writing-coach 01: claude-sonnet (capable), effort low.
- researcher 01: inherit, effort high.
- writer 01: inherit, effort high.
- editor 01: inherit, effort high, required.

## Decision after research 01 (supersedes "The angle to test")

The evidence does not support "the polarity skill is partly a date shortcut". Decided finding: MAGiDiff's ultraviolet images carry a clock (a separate ResNet-50 tells 2016 from 2024 at 98.5%, and blanking 304 Å takes that to chance while blanking 1700 Å does nothing), and the polarity model gets 86.7% with no date or latitude given, but none of the paper's controls tests whether the polarity model reads that clock. The article lines up each control against what it can and cannot rule out, names the test that would settle it (no-prior accuracy split by test year or cycle, or the 304 Å ablation run on the polarity model), and states the competing explanation (defaulting to the majority cycle's Hale pattern) fairly. The authors' own wording is "may be doing this": quote it, and do not say they claimed more.

- The 89.7% cycle-24-to-25 result is given the cycle indicator and trains on sign-flipped pairs; present it as testing generalization with the prior, not as evidence for or against the shortcut.
- The AIA calibration point (V10 holds the 304 Å correction flat from 18 June 2018; the paper does not name its version) is conditional; state it as conditional or leave it out.
- The target is Hinode/SOT-SP vector magnetograms resampled onto the HMI grid, not HMI vector magnetograms.
- A chart from the researcher's computed degradation series is allowed only if the caption says it was computed from the AIA team's table and names the version.
- The paper is a solar-physics result; the original work here is the audit of its controls. Be fair to the authors: the polarity result is real and the paper is explicit that the clock link is speculative.
- Correction (editor 01): the authors' "may be doing this" (Sec. 4.3.1) refers to the cycle classifier picking up 304 Å noise, not the polarity model reading the clock. The record's summary and contradiction 2 carry the same misreading; the article now attributes the quote correctly and supersedes both.
