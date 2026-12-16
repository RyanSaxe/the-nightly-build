# editor brief: reinforcement-learning/tuning-and-evaluation-seeds (01)

Inputs:
- ../../editorial-direction.md — standing directions (house, press, lesson template, series)
- ../../commission.md — the assignment, decisions after research, recent-pattern notes
- ../../writing-coach/01/voice-guide.md — the pinned series voice
- ../../researcher/01/evidence.md — the claim set (open on first concern)
- ../../writer/01/brief.md — the exact writer brief
- ../../writer/01/draft-handoff.md — original-work sentence, checks for you to rerun
- the article: /home/user/the-nightly-build/.nb-work/reinforcement-learning/tuning-and-evaluation-seeds/library/reinforcement-learning/tuning-and-evaluation-seeds.html
- the code and outputs: /home/user/the-nightly-build/.nb-work/reinforcement-learning/tuning-and-evaluation-seeds/code/
Output: editor/01/editorial-review.md
Proof:  /home/user/the-nightly-build/nb check /home/user/the-nightly-build/.nb-work/reinforcement-learning/tuning-and-evaluation-seeds/library/reinforcement-learning/tuning-and-evaluation-seeds.html --series reinforcement-learning --repo /home/user/the-nightly-build

Work from these inputs. Do not tour the repository, the Git history or the
archive for background. Where something you need is missing, ask me.

This round's focus:
- The series allows at most two experimental results outside a project
  lesson. The draft has a small three-copy illustration, copies.py and
  search.py. Decide whether the illustration counts as a third result and cut
  or fold if it does.
- Rerun every printed listing exactly as printed with `uv run` and check each
  number on the page and in each inline SVG against printed output; rerun the
  seed checks the handoff lists.
- The derivation (σ/√n·e_k, the √(1−ρ) factor for shared seeds) must be
  correct as stated, with its assumptions on the page.
- Compare headline, dek, headings, opener and closer against the
  recent-pattern notes in the commission.
- Prose length near the template's cut line: cut where it helps.
- Check the rendered page at phone and desktop width in light and dark
  (nb preview + Playwright, preinstalled).
Edit directly; you may change and rerun code and update the page to match.
After direct edits run `nb stamp` and the proof to BLOCK: 0. State clearly
at the top of the review whether any change is still required of the writer.
