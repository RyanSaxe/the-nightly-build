# Editorial review: feature/gvisor-systrap-escape-chain (editor/01)

## Correct

Thesis, from the draft alone: four bugs in gVisor's own Go code (three in systrap, one in DirectFS) take an attacker's container image to host root in the default configuration of the 20261019.0 to 20261109.0 releases, and no host-kernel bug is involved. The claims under it:

1. Each bug sits on a named gVisor layer and has a gVisor fix. This held. I reopened #18072, #18073, #18074 and #15597. Every changed file is under `pkg/sentry/platform/systrap` or the DirectFS path.
2. systrap and DirectFS were defaults in every affected release. This held: `flags.go` at release-20261109.0 has default `systrap` and `directfs` true. Release pages give 22 Oct for 20261019.0 and 11 Nov for 20261109.0.
3. The chain contradicts gVisor's stated two-kernel model. The quote from the intro page held. The draft labels the "nothing it was not built to do" reading as its own ("Neither Xint nor gVisor puts it in those terms"), which is right.
4. CVE status, managed-service exposure and the #15597 bypass are unknown. This held against NVD (no "systrap" results), the advisories page ("There aren't any published security advisories"), the Google bulletin index (latest GCP-2026-094) and the GKE Sandbox page (no platform, DirectFS or release named).

Breaks and fixes:

- The dek said the two defaults were "shipped between 22 October and 11 November". Both have been defaults since 2023 (DirectFS blog; platform docs). Only the affected releases came out in that window. I rewrote the dek.
- The draft said the Sentry runs under "a chroot". The cited intro page says "system call filtering, namespacing, cgroups, pivot_root(2)". I fixed the prose and the diagram label.
- In the draft, Bug 4's mechanism came from #15597's general description: a reopen by name, and a type check that lets a same-type replacement through. Xint §3.4 describes something else in the chain. The open goes through the hijacked cached parent FD. A writable block-device FD exists before the type check rejects it, and the attacker maps it in that window. I rewrote the paragraph and the diagram box from §3.4.
- The table section was titled "Four conditions at once" and captioned "What the chain needed". Nobody has established that the chain needs all of them. KVM exposure is "not established" (CSA), `--directfs=false` is "not vendor-validated" (CSA), and Xint does not say the device cgroup stops the chain. I retitled it "The settings it ran under" and recaptioned it "The affected releases as shipped". I dropped the image row because it is a precondition, not a setting. This narrows the claim to what the record supports. It does not hide thin reporting: the table's cells still say what is unknown.
- The close said "only the device cgroup holds if gVisor's own code is wrong" as the article's own claim. The source is the #16485 commit message, so I attributed the claim to the commit.
- The close said the #15597 bypass "has no public fix". The record supports only "no public commit is identifiable as its fix", so I used that wording.
- Source 3 pointed at the paginated releases listing. That page no longer shows release-20261019.0 and will drift. I split it into the release-20261019.0 and release-20261109.0 tag pages, which I opened (22 Oct 18:36; 11 Nov 19:34). The 20261019.0 page also lists "Stop panicking in createSysmsgThreadLocked", so it now supports the 16 October sentence. Sources renumbered, 24 in total.
- The GKE Sandbox and bulletin hrefs 301 to docs.cloud.google.com. I changed both to the final address.
- Heading "No host-kernel bug": decided against it. That is the researcher's reading, and a heading has no room to label it as one. The replacement, "Every fix is a gVisor patch", can be checked against the four commits. The body keeps the labelled reading. In the diagram, "no host-kernel bug" became "no host-kernel fix" for the same reason.

The kind audit held: CSA is the only secondary. OSV mirrors the CNA record, so marking it primary is fair. No link is dead. The github.com 403s come from the sandbox, and WebFetch reached every github.com page.

## Reads well

What bugs 2 and 3 gain now comes from the researcher's addendum, in Xint's terms. The attacker's own filter traps the injected call, so RAX still holds 56 or 317. 56 registers "an attacker-controlled process as the new stub". 317 gets two owners, the double close lands on a cached DirectFS FD, and Xint gives the hijack only as a conditional, so the article keeps it as one. The steps Xint leaves out stay out: how the process becomes PID 56, where the directory comes from, how the setup failure is forced. The draft's "Bugs 2 and 3 are in the Sentry's bookkeeping" said where the bugs are but not what they do. That was the flattest stretch against the voice guide's "what the attacker holds before and after", and it now walks each step.

Cuts, for length (the additions cost about 130 words against a 1200 cap) and for content:
- "Bug 4 happens on the side of that trade". It reworded the quoted 2023 trade-off without adding to it. I replaced it with the plain fact that, with DirectFS on, the Sentry opens host files itself.
- The 24 Oct timeline item. Its heading and body both said who found the bugs, so I merged them.
- I shortened the 16 October panic history to one sentence, still reported as what the diffs show.
- I shortened the figure caption, the duplicate-report line and the GKE sentence.

Neither the briefing nor the voice-guide quotes leaked into the draft. The ending was the most likely place for a borrowed shape, and it states the device cgroup's own limit.

Against the recent record, the headline is shorter than the 12-08 and 11-27 ones and has no figure. The dek no longer ends on a "so" or "once" clause, and no heading uses the "X, then Y" shape.

## The experience

At 390 and 1280 px in light and dark, the page has no sideways scroll. Every diagram label fits its box, and every arrow reaches its box. Diagram boxes 2 to 4 now say what each step gains, not just which check failed, so the map carries the chain on its own. The table is shorter and says only what is known.

Beyond its sources, the piece places each of Xint's four bugs on the gVisor layer it crossed, with its fix. From the patches it shows that the escape beat gVisor's "break both kernels" model with no host-kernel bug, which leaves the device cgroup as the one fix the host kernel enforces, and that fix covers only sandboxes created with a device cgroup. That matches the writer's original-work sentence, which also counts the image as a condition and leaves out the device-cgroup conclusion.

## Edits

- Dek (nb-meta and dekline) rewritten. The defaults were not shipped in the October–November window.
- Orientation heading: "No host-kernel bug" → "Every fix is a gVisor patch".
- Sentry sandboxing: "seccomp, namespaces and a chroot" → "seccomp, namespaces, cgroups and pivot_root", in the prose and the diagram.
- Diagram: host-kernel note changed to "no host-kernel fix". The Bug 2, 3 and 4 box text was rewritten from Xint §3.2–3.4, and the aria-label updated to match.
- Figure caption shortened.
- Bug 1 paragraph: the panic history cut to one sentence attributed to the diffs, and source 3 added to it.
- Bugs 2 and 3 paragraph rewritten from the addendum: the trap mechanism, what 56 and 317 each gain, Xint's conditional hijack, and the unstated steps.
- Bug 4 paragraph rewritten from Xint §3.4: open through the cached parent FD, type check after, writable mapping that outlives the FD. The #15597 same-type sentence was removed.
- Section "Four conditions at once" → "The settings it ran under". The section label and id now match. The caption was narrowed and the image row removed.
- DirectFS 2023 quote trimmed to its two clauses. The follow-on sentence was replaced.
- Timeline: the 24 Oct heading and body merged. The 3 Nov and 2 Dec bodies tightened.
- CVE paragraph: the GKE sentence split and tightened.
- Closing paragraph: the bypass wording narrowed, and the device-cgroup guarantee attributed to its commit. The last sentence now ends on the coverage gap.
- Sources: the releases listing replaced by the release-20261019.0 and release-20261109.0 tag pages. The two Google Cloud hrefs moved to docs.cloud.google.com. Sources renumbered, 24 in total.
- `nb stamp`: 1194 words, 5 minutes, 24 sources. Proof with links: BLOCK 0, WARN 0, PUBLISHABLE.

## Decision

Approve. The argument was right from the start, and every break was fixable from the record and the sources.
