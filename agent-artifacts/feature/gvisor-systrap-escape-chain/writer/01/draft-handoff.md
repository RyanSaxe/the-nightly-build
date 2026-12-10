# Draft handoff: feature/gvisor-systrap-escape-chain (writer 01)

## Original work

The article draws Xint's prose-and-code chain as a map on gVisor's documented layers. Each bug sits on the layer it crossed, with its fix. It sets the result against gVisor's "two kernels" claim: the patches show every bug is in gVisor's own Go code, and the host-side steps are ordinary kernel features. It also turns the chain into the four conditions an operator can check (image, platform, DirectFS, device cgroup).

## Proof

`nb check ... --series feature --repo /home/user/the-nightly-build` (links on): BLOCK 0, WARN 0, PUBLISHABLE. 1195 words (band 600-1200, strict), 3 flex sections, 23 sources (1 secondary). Stamped 2026-12-10.

The count is 5 words under the hard cap. Any editor addition needs a matching cut. The SVG text, citation numerals and source titles all count toward it.

Visuals checked at 390 px and 1280 px in light and dark: Fig. 1 (inline SVG), the conditions table (reduced to two columns so the prose column fits a phone without sideways scrolling) and the timeline. No overlaps, every arrow reaches its box, and the page does not scroll sideways on a phone.

## Judgments the editor should check

- The orientation heading "No host-kernel bug" and the sentence "the chain asks the host kernel for nothing it was not built to do" give the researcher's reading (evidence, Contradictions §3). The body labels it as a reading: "Read against those patches ... Neither Xint nor gVisor puts it in those terms." If the editor wants display text kept to attributed facts only, swap the heading for something like "gVisor's own code, end to end".
- The 16 October panic-to-error change is reported only as what the diffs show, with the commit cited [13]. The article does not say it caused the range. It says only that the change first shipped in the first affected release.
- The diagram gives the effects of Bugs 2 and 3 only as the record supports them (a PID read from a register, 56; listener FD owner unchecked, 317). It does not say what each one gains on its own, because the record does not say. Following the commission, it fills in neither precondition (how the setup failure is forced, or where the block-device directory comes from). The prose says both are unstated.
- No third-party gVisor user is named. GKE Sandbox appears only through Google's own documentation, next to the absence of a bulletin.

## Open evidence questions for the orchestrator

- Bugs 2 and 3: the record gives what each fix changes and the 56/317 values, but not Xint's §3.2–3.3 account of what each step gives the attacker before Bug 4 (for example, how FD 317 comes to hold the block-device directory). If the researcher can add Xint's own wording, both the diagram and the "bookkeeping" paragraph could say what each crossing gains. That was the voice guide's ask, and right now it is met fully only for Bugs 1 and 4.
