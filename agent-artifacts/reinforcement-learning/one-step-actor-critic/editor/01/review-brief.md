# editor brief: reinforcement-learning/one-step-actor-critic (01)

Inputs:
- `editorial-direction.md` (artifact root): standing directions, lesson template, series prompt
- `commission.md` (artifact root): topic, one idea, case, and the post-research decisions that govern
- `writer/01/brief.md`: the exact writer brief
- `writing-coach/01/voice-guide.md`: the pinned series voice, read first
- `researcher/01/evidence.md`: open when a concern calls for it
- `writer/01/draft-handoff.md`: the writer's checks and original-work sentence (open at the end, per your skill)
- the lesson: /home/user/the-nightly-build/.nb-work/reinforcement-learning/one-step-actor-critic/library/reinforcement-learning/one-step-actor-critic.html
- the writer's code and build files: /tmp/claude-0/-home-user-the-nightly-build/523213fe-ddff-504c-9ee2-ed29e7053b9a/scratchpad/rl/ (code/, build/)

Output: `editor/01/editorial-review.md` in the artifact root. Keep any code you write outside the artifact root (the scratchpad above); the editor folder may hold only review-brief.md and editorial-review.md.

Proof:  /home/user/the-nightly-build/nb check /home/user/the-nightly-build/.nb-work/reinforcement-learning/one-step-actor-critic/library/reinforcement-learning/one-step-actor-critic.html --series reinforcement-learning --repo /home/user/the-nightly-build

Work from these inputs. Do not tour the repository, the Git history or the archive for background. Where something you need is missing, ask me.

You may read earlier lessons with `./nb history --show reinforcement-learning/<slug>` to check what the course taught. Recent-pattern notes are in the commission: recent lesson headlines ended on "unbiased" / "exact gradient", deks led with a numeric before/after, headings used "What X changes in", "Where X drops out" and a question, derivations opened "We'll show that", lessons began "We start on the switched corridor". Per the series prompt, run every printed listing exactly as printed (extract from the page, `uv run` in a clean folder) and check each chart against the printed output; you may change and rerun code and update the page. Rerun at least one of the writer's seed checks and the removal test. Test hardest: the derivation of the bias term against the evidence record's version, the headline's "only beside the door" claim, and whether the page states the γ=1 choice where I is concerned. If you edit the page directly, edit the HTML itself (the writer's build/template.html is a convenience, not the source of record) and run `./nb stamp` and the proof until BLOCK 0.
