# Commission: feature/gvisor-systrap-escape-chain

Run: scheduled edition of 2026-12-10, authorized by `nb duty` (open section, no
commissions). Template: article. Strict: 600-1200 words, 2-4 flex sections, at least five
sources. Writer at high effort (series override).

## Topic

Theori's Xint team published on 8 December 2026 a chain of four gVisor bugs that takes a
malicious container from inside the sandbox to root on the host, in gVisor's default
configuration: three in systrap (gVisor's default system-call interception platform) and
one in DirectFS. gVisor fixed them in release-20261130.0 (2 December). Candidate primary
documents: the Xint write-up (https://xint.io/blog/4-vulnerabilities-that-enabled-a-gvisor-escape),
the gVisor release notes and fix PRs (#18072, #18073, #18074, #15597), gVisor's own
architecture and security documentation (Sentry, Gofer, systrap, DirectFS). The Cloud
Security Alliance note is secondary.

## Angle

Show the escape as a path across gVisor's boundaries: which component each bug sits in,
what each step gains, and which isolation layer the next step crosses. The reader runs AI
agents and code interpreters in sandboxes like this, so the piece should leave them able
to say which of gVisor's defences the chain went through and which configuration choices
(platform, DirectFS on or off) it depended on. The original work: a drawn map of the chain
against gVisor's documented architecture, which the write-up gives only in prose and code.

## Decisions

- Lead with what happened and what it reached (host root, default configuration), then
  the mechanism. Visuals: (1) a diagram of the chain across container, Sentry, systrap
  stub processes, Gofer/DirectFS and host; (2) a timeline from report to fix to
  disclosure; optionally (3) a table of bug, component, fix PR.
- Say plainly what is not known: no CVEs assigned (confirm), whether managed services ran
  affected builds, the status of the reported DirectFS-fix bypass. Do not speculate about
  which products were exposed. Attribute any such claim to whoever made it.
- Xint is an AI-assisted security firm. Report only what it says about how the bugs were
  found; do not frame the piece around AI discovery unless the write-up does so firsthand.
- If the researcher finds the write-up's technical claims contradicted by the patches or
  gVisor's docs, record it; the patches govern.

## Neighbouring articles tonight

Daily brief (news, six items) and an RL lesson on vector environments. The brief has been
told not to run this story.

## Recent-pattern notes (last several features)

- Headlines lately are long "<Actor/finding> <verb> ..." sentences of 12-20 words, often
  with a figure. Shorter is fine.
- Deks pack two or three facts with commas; several end on a clause beginning "so" or
  "once". Vary.
- Section headings recently mix figures and "X, then Y" constructions ("A deadline rush
  off Jiangsu, then fewer, larger turbines"; "Fifteen hours after the failover, two hours
  to reach every region"). Avoid that shape.
- The 2026-11-27 feature (Microsoft 365 outage) is the most recent incident-postmortem
  piece; do not copy its chronological structure.

## Decisions log

- Correction to the topic paragraph: only bugs 1-3 were fixed in release-20261130.0
  (2 Dec). The DirectFS fix (#15597) and the device-cgroup restriction (#16485) shipped
  in release-20261116.0 (17 Nov). The evidence record governs dates and versions.
- Fix PR credit line: unverified in merged commits. Do not say gVisor credited Xint or
  Theori; attribute discovery to Xint's own write-up.
- Users of gVisor: do not name third-party users or speculate about their exposure. Google's
  own documented gVisor-based services (e.g. GKE Sandbox) may be named as users where the
  record supports it, with the fact that no Google bulletin exists as of 10 Dec. If the
  piece names any third-party user, it must name Anthropic among them and disclose that
  this paper is written by Anthropic's Claude; the default is to name none.
- Unsourced preconditions (how stub setup is made to fail; where the directory with the
  block-device node comes from): state them only as Xint states them. The diagram labels
  those steps as Xint describes and fills nothing in.
- The 16 Oct change that introduced bug 1 is the researcher's reading of the diffs; the
  article may report it only as what the diffs show, with the commit cited.
- Writer query (what bugs 2 and 3 gain): researcher asked to append Xint §3.2-3.3 in
  Xint's words as an evidence addendum. The editor works it in from the record; it does not
  warrant a writer round unless it changes the argument.
