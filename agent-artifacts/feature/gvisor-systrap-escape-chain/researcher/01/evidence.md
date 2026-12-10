# Evidence: feature/gvisor-systrap-escape-chain (researcher 01)

The patches confirm the four bugs and their components as Xint describes them.
Three fixes touch only `pkg/sentry/platform/systrap`, and one touches only the
DirectFS reopen path in `pkg/sentry/fsimpl/gofer`. Systrap and DirectFS were both
defaults in every affected release (`--platform` default `systrap`, `--directfs`
default `true`, checked in `runsc/config/flags.go` at the first and last affected
tags). One part of the commission's framing needs correcting. "gVisor fixed them
in release-20261130.0" holds only for Bugs 1–3. The Bug 4 fix (#15597) and a new
device-cgroup layer (#16485) both shipped earlier, in release-20261116.0 (17 Nov).
That earlier release is where Xint's affected range ends (20261019.0–20261109.0).
Release-20261130.0 is the version Xint recommends because it removes the three
systrap primitives, and Xint has reported a bypass of #15597 that is still under
review. The git history shows where the affected range starts. The setup-failure
path behind Bug 1 used to panic and crash the sandbox. A robustness change merged
16 Oct, first shipped in release-20261019.0 (published 22 Oct), made it return an
error instead and left the stub's mapping in place. That reading is mine, taken
from the diffs; Xint does not explain where the range starts. The record is thin
in four places. No CVE or GitHub advisory exists for the chain. Neither gVisor
maintainers nor any managed service has said anything public. Nothing says which
builds GKE Sandbox, Cloud Run, OpenAI, Modal or anyone else ran. Xint does not
say how the attacker forces the setup failure, or where the directory holding the
block-device node comes from.

## Sources

```text
URL:         https://xint.io/blog/4-vulnerabilities-that-enabled-a-gvisor-escape
Kind:        primary for the research, the exploit narrative, the timeline dates it
             owns (discovery, report, bypass report) and Xint's own claims; Xint
             (Theori) is the reporting party with a commercial stake (it sells the
             Xint platform). Secondary for anything gVisor owns (release contents,
             defaults), which I checked against the repository.
Establishes: Firsthand: discovery and report by Taisic Yun "using Xint"; the chain;
             affected range; recommended release; the timeline; the pending #15597
             bypass report. Repeats without a source: "the web version of ChatGPT
             ... uses gVisor".
Paraphrase:  Four gVisor bugs, chained, let an attacker-controlled OCI image read and
             write the host root block device and then run code as host UID 0, with
             "No special flags or additional configuration". Bugs 1–3 are in systrap
             (#18072, #18073, #18074); Bug 4 is in DirectFS and was treated as a
             duplicate of an earlier report by Mohammed Hanan M T P and Parsa Babadi,
             fixed by #15597. #15597 is "incomplete"; Xint reported a bypass on 2 Dec,
             "currently under vendor review". The same release as #15597 included
             #16485 (device cgroup), "an additional layer of defense against the final
             stage of our exploit chain".
Locators:    Byline "Xint, Dec 08, 2026" (meta published 2026-12-08T16:02Z, modified
             2026-12-09T02:10Z); TL;DR table; §2 component table; §2.2 (systrap uses
             Syscall User Dispatch first, seccomp fallback); §2.4 four broken
             assumptions; §3.1–3.5 bugs; §4.1 affected/patched table; §4.2 patch
             results; §5 timeline; §6 defence in depth.
Quote:       §2.4, the four assumptions, as Xint states them:
             "No writable mapping should remain for a released shared memory region."
             "The PID returned by clone() should identify the child process that was
             just created." "A seccomp listener FD should have only one owner."
             "When DirectFS opens an FD, it should refer to the same object that was
             previously validated."
Quote:       §4.1: "release-20261130.0 includes fixes for Bugs 1, 2, and 3 and blocks
             the four-bug escape chain described in this post."
Quote:       How the bugs were found, verbatim and complete: "Using Xint, researcher
             Taisic Yun discovered and reported these vulnerabilities." TL;DR:
             "Discovered and reported by: Taisic Yun (@taisic_) using Xint". The
             write-up gives no further detail on what the platform did.
```

```text
URL:         https://github.com/gvisor/gvisor/commit/a8d96b1feb0decb90b6d217144d085aa4bc404a9
             (PR https://github.com/gvisor/gvisor/pull/18072)
Kind:        primary; the gVisor project's own fix (author Etienne Perot, signed off
             eperot@google.com).
Establishes: The Bug 1 fix and its mechanism.
Paraphrase:  "systrap: Avoid stub thread stack reuse when thread setup fails".
             mapStack can fail after the stub has already run the mmap, so the Sentry
             cannot know whether the stub still maps the stack. On that path the fix
             no longer returns the MemoryFile range or the stack ID for reuse; it
             counts them in a new numSysmsgStacksOutOfUse against maxSysmsgThreads.
             Same rule when syscallThread.destroy fails to munmap in the stub.
Locators:    subprocess.go hunk @@ -1157 (stackMayBeMapped flag; deferred cleanup
             keeps fr out of use instead of s.memoryFile.DecRef(fr)); hunk @@ -1050
             (kickSysmsgThread limit). Commit dated 2026-11-30 15:30 -0800. First tag
             containing it: release-20261130.0 (git tag --contains).
Quote:       Commit message: "If that happens, don't return the stack range and its
             stack ID for reuse."
```

```text
URL:         https://github.com/gvisor/gvisor/commit/cb902bf402e9f58e0da355662d387d57e29a5bfa
             (PR https://github.com/gvisor/gvisor/pull/18073)
Kind:        primary; gVisor fix (Etienne Perot).
Establishes: The Bug 2 fix; the cost of the fix.
Paraphrase:  "systrap: Use PTRACE_O_TRACEFORK to find new stub processes' PID".
             createStub now takes the child PID from the kernel's PTRACE_EVENT_FORK
             message instead of the clone return register, fails with
             errNoForkEvent if the kernel reports no new process, and checks the
             child's first stop is SIGSTOP. Cost: "5 more system calls per stub
             process creation", "+15.2 microseconds per stub process creation" on
             n2-standard-16; stubs are pooled.
Locators:    subprocess_linux.go hunk @@ -169 (removed `pid, err :=
             t.syscallIgnoreInterrupt(... SYS_CLONE ...)` and `unix.Wait4(int(pid)
             ...)`; added `_, childPID, err := t.syscall(&cloneRegs)`); new
             detachForked(). Commit 2026-11-30 15:46 -0800; first tag
             release-20261130.0.
Quote:       Pre-fix comment the fix deletes (present at release-20261019.0,
             subprocess_linux.go createStub): "We unfortunately don't have a handy
             part of memory to write the wait status. If the wait succeeds, we'll
             assume that it was the SIGSTOP. If the child actually exited, the attach
             below will fail."
```

```text
URL:         https://github.com/gvisor/gvisor/commit/f701c9290710daa66fa52631a2bceba1bf8b3491
             (PR https://github.com/gvisor/gvisor/pull/18074)
Kind:        primary; gVisor fix (Etienne Perot).
Establishes: The Bug 3 fix.
Paraphrase:  "systrap: check that seccomp notify FDs map one-to-one to stub
             threads". Replaces `seccompNotify *os.File` with an int32 FD tracked in
             a process-wide `seccompNotifyFDs.owned` map. ownSeccompNotifyFD refuses
             an FD that already has an owner ("seccomp listener FD %d has an owner
             already"). closeSeccompNotifyFD closes only owned FDs, under a lock.
             Message: "Partial follow-up from comment left by @shailend-g on #17910."
Locators:    syscall_thread.go hunks @@ -31 (new owned map and helpers), @@ -150
             (installSeccompNotify no longer returns os.NewFile(fd, ...));
             subprocess.go @@ -535 (release() uses closeSeccompNotifyFD). Commit
             2026-11-30 14:06 -0800; first tag release-20261130.0.
```

```text
URL:         https://github.com/gvisor/gvisor/commit/0838783b9e6907c957e99677d4a9a55d24d3cec5
             (PR #17910)
Kind:        primary; gVisor hardening (Etienne Perot).
Establishes: A partial check on the Bug 3 path landed on 24 Nov, before #18074.
Paraphrase:  "systrap: Verify that the seccomp notification FD is indeed that." Adds
             verifySeccompNotifyFD and tests rejecting pipes, eventfds, sockets,
             /dev/null, O_PATH and closed FDs. It checks the FD's type, not how many
             objects own it; #18074 adds the ownership check. First tag
             release-20261130.0.
Locators:    seccomp_notify_test.go (new file); commit 2026-11-24.
```

```text
URL:         https://github.com/gvisor/gvisor/pull/15597 (merge commit
             https://github.com/gvisor/gvisor/commit/deb6b3ea1355ea9798c043cf33bc02804e86ed53;
             change https://github.com/gvisor/gvisor/commit/ef6f56994114a42df0bb3263fed8437e4c305208)
Kind:        primary; gVisor change. Author Ayush Ranjan, commit email
             ayushr@modal.com.
Establishes: The Bug 4 fix, its date, and that it predates Xint's discovery.
Paraphrase:  "directfs: Reopen host FDs through procfs' self/fd instead of by name".
             DirectFS used to reopen a file by looking its name up again from the
             parent directory's FD. "On the host that name may have been unlinked or
             reused for a different file in the meantime". The earlier type/device
             check (cd968a36) still let a replacement of the same type through. The
             fix bind-mounts /proc/self/fd into the sandbox chroot and reopens
             through the magic link of the FD the Sentry already holds. Trade-off
             stated in the message: "As in the gofer, a compromised sentry can
             thereby reopen any host FD it holds with any flags, subject to DAC
             checks and read-only mounts."
Locators:    Change authored 2026-10-09 06:22 UTC; merged 2026-11-10 02:38 -0800 (gVisor
             bot, "Merge pull request #15597 from ayushr2:directfs-procfd"); first
             tag release-20261116.0. directfs_inode.go hunk @@ -245: removes
             `unix.Openat(parent.inode.impl.(*directfsInode).controlFD, d.name,
             int(flags), 0)` followed by Fstat/checkSupportedFileType; replaces with
             `reopenFD(i.controlFD, int(flags))`. The new openHandle does no file-type
             check after the reopen (also true at release-20261207.2).
Quote:       Pre-fix comment the fix deletes: "The only way to re-open an FD with
             different flags is via procfs or openat(2) from the parent. Procfs does
             not exist here. So use parent."
```

```text
URL:         https://github.com/gvisor/gvisor/commit/c0c0c2dd6b5c (PR
             https://github.com/gvisor/gvisor/pull/16485)
Kind:        primary; gVisor change (Ayush Ranjan, ayushr@modal.com).
Establishes: The device-cgroup layer, its intent, and its release.
Paraphrase:  "Confine the sandbox to a device cgroup". The Sentry and Gofer already ran
             in a chroot, namespaces and a cgroup as "a second layer of defense", but
             "That layer did not cover host devices." The sandbox cgroup now gets a
             device allow-list (devices controller on cgroup v1; BPF
             CGROUP_DEVICE program on v2), derived from what runsc, Sentry and Gofer
             open. "Sandboxes created without a device cgroup are left as they are."
             Rootless mode tolerates permission errors.
Locators:    Commit 2026-11-13 17:46 -0800, "COPYBARA_INTEGRATE_REVIEW=
             https://github.com/google/gvisor/pull/16485"; first tag
             release-20261116.0; listed in that release's notes as "Confine the
             sandbox to a device cgroup (c0c0c2dd6)".
Quote:       "With this, even an application that has taken over the sentry cannot
             reach any other host device: the kernel enforces the whitelist no matter
             what the sentry does."
```

```text
URL:         https://github.com/gvisor/gvisor/commit/f56fca7bacef8191f9d4dcc0245f749bc328895e
             and https://github.com/gvisor/gvisor/commit/423a3ccf607575926fabb02a90bcf786cb4376db
Kind:        primary; gVisor changes (Konstantin Bogomolov, bogomolov@google.com).
Establishes: The code change that made Bug 1's failure path survivable, and the
             first release that carried it.
Paraphrase:  "Stop panicking in createSysmsgThreadLocked" (2026-10-16 18:02 -0700)
             replaces panics on init failures (sigaltstack, mmap, prctl, seccomp,
             setRegs) with error returns and adds deferred cleanup that munmaps the
             Sentry-side stack, DecRefs the MemoryFile range and returns the stack ID,
             but adds no unmap in the stub. Its sibling "Stop panicking on ptrace
             thread wait, attach, and syscall errors" (2026-10-16 16:21 -0700) does
             the same for thread.wait/init/syscall. Both are motivated by stub
             threads killed by the OOM killer or teardown. Neither is in
             release-20261012.0; both are first in release-20261019.0 and appear in
             its notes.
Locators:    f56fca7b subprocess.go hunks: `- panic(fmt.Sprintf("ptrace set regs
             failed: %v", err))` → `+ return fmt.Errorf("ptrace set regs failed:
             %w", err)`; deferred `s.memoryFile.DecRef(fr)` and Sentry-side
             `SYS_MUNMAP` on !success.
```

```text
URL:         https://github.com/gvisor/gvisor/releases/tag/release-20261130.0
Kind:        primary; gVisor's release record.
Establishes: Release date and that it carries #18072–#18074.
Paraphrase:  Published "02 Dec 10:22" by github-actions; commit 9ad4efe6c12e. Notes
             list "systrap: Use PTRACE_O_TRACEFORK to find new stub processes' PID
             (#18073)", "systrap: Avoid stub thread stack reuse when thread setup
             fails (#18072)", "systrap: check that seccomp notify FDs map one-to-one
             to stub threads (#18074)", plus related systrap hardening (#17910,
             #17952, #17953) and "Make GitHub security advisories the only documented
             channel for security reports (#17774)". No entry names a security issue,
             CVE, Xint or Theori. #15597 and #16485 are not in these notes (they
             shipped earlier).
Locators:    Release page changelog; read through WebFetch because github.com HTML
             returns 403 to curl here. Tag-to-commit mapping checked with git
             ls-remote.
```

```text
URL:         https://github.com/gvisor/gvisor/releases/tag/release-20261116.0
Kind:        primary; gVisor's release record.
Establishes: Bug 4 fix and device cgroup shipped 17 Nov.
Paraphrase:  Published "17 Nov 10:37". Notes include "directfs: Reopen host FDs
             through procfs' self/fd instead of by name (ef6f56994)" and "Confine the
             sandbox to a device cgroup (c0c0c2dd6)".
Locators:    Release page changelog (WebFetch).
```

```text
URL:         https://github.com/gvisor/gvisor/releases/tag/release-20261019.0 and
             https://github.com/gvisor/gvisor/releases (listing)
Kind:        primary; gVisor's release records.
Establishes: Publication dates of the affected and fixing releases.
Paraphrase:  release-20261019.0 published "22 Oct, 18:36"; its notes include "Stop
             panicking in createSysmsgThreadLocked (f56fca7ba)" and "Stop panicking
             on ptrace thread wait, attach, and syscall errors (423a3ccf6)". Listing:
             20261102.0 "02 Nov 22:00"; 20261109.0 "11 Nov 19:34"; 20261116.0 "17 Nov
             10:37"; 20261123.0 "24 Nov 21:32"; 20261123.1 "26 Nov 06:25";
             20261123.2 "28 Nov 23:22"; 20261130.0 "02 Dec 10:22"; 20261207.0 "08 Dec
             05:41"; 20261207.1 "09 Dec 00:20"; 20261207.2 "09 Dec 11:05". GitHub
             shows no year or time zone on these lines.
Locators:    Release pages (WebFetch). The tags between, from git ls-remote:
             release-20261019.0, 20261026.0, 20261102.0, 20261109.0 (four affected
             weekly releases).
```

```text
URL:         https://github.com/gvisor/gvisor/blob/release-20261109.0/runsc/config/flags.go
             (same file at release-20261019.0)
Kind:        primary; the shipped defaults.
Establishes: Platform and DirectFS defaults in the affected range.
Paraphrase:  At release-20261019.0: `flagSet.String("platform", "systrap", ...
             systrap (default), ptrace, kvm.")` (line 103) and
             `flagSet.Bool("directfs", true, "directly access the container
             filesystems from the sentry. Sentry runs with higher privileges.")`
             (line 157). At release-20261109.0 the same at lines 109 and 170; the
             platform help adds an `auto` option, default still systrap.
Locators:    Lines given above; read via git show.
```

```text
URL:         https://github.com/gvisor/gvisor/blob/release-20261019.0/pkg/sentry/platform/systrap/subprocess_linux.go
Kind:        primary; the stub seccomp filter as shipped.
Establishes: What the stub's own filter allows, which is the set of host calls Bug 1
             lets the attacker issue with chosen arguments (per Xint §3.1).
Paraphrase:  attachedThread builds a seccomp RuleSet allowing, among others, clone
             with three fixed flag sets, wait4, prctl (PDEATHSIG, NO_NEW_PRIVS,
             SYSCALL_USER_DISPATCH), mmap and munmap (MatchAll), futex, sigaltstack,
             and seccomp(SET_MODE_FILTER, 0 or FLAG_NEW_LISTENER, any).
Locators:    attachedThread(), roughly lines 62–150; comment "Injected to support the
             address space operations." above SYS_MMAP/SYS_MUNMAP.
```

```text
URL:         https://gvisor.dev/docs/architecture_guide/intro/
Kind:        primary; gVisor's own security architecture document.
Establishes: The boundary model the chain is measured against.
Paraphrase:  The Sentry is a userspace application kernel in Go; it makes limited host
             calls and runs under seccomp, namespaces, cgroups and pivot_root. The
             Gofer is a "slightly-more-trusted companion process running in a
             slightly-more-privileged context". Systrap is "the default" platform,
             based on seccomp-bpf for interception; KVM is the other supported
             platform. "Platforms are meant to be transparently interchangeable ...
             However, they are still different from a security perspective".
Locators:    "How does gVisor provide isolation?" section.
Quote:       "In order to break out of a gVisor sandbox, an attacker would need to
             simultaneously exploit the gVisor Sentry kernel and the host Linux
             kernel, which do not share any code."
```

```text
URL:         https://gvisor.dev/docs/architecture_guide/security/
Kind:        primary; gVisor Security Model.
Establishes: The two design principles and the documented host surface.
Paraphrase:  First principle: the Sentry intercepts the application's host System API
             use and implements it. Second: the Sentry's own host surface is
             minimised. Host calls "do not include ... opening files (unless directfs
             is enabled)". "A sandbox is not a substitute for a secure architecture."
Locators:    "Goals: Limiting Exposure"; "What can a sandbox do?"; "Other Vectors";
             FAQ "Is this just a ptrace sandbox?".
Quote:       "Applications are not able to directly craft specific arguments or flags
             for the host System API, or interact directly with host primitives."
             (Bug 1, per Xint §3.1, gives the attacker exactly this for the calls the
             stub filter allows.)
Quote:       FAQ: "The stubs that are traced are never allowed to continue execution
             into the host kernel and complete a call directly."
```

```text
URL:         https://gvisor.dev/docs/architecture_guide/platforms/ and
             https://gvisor.dev/docs/user_guide/platforms/
Kind:        primary; gVisor platform docs.
Establishes: Systrap is the default and how it intercepts.
Paraphrase:  systrap uses seccomp SECCOMP_RET_TRAP so the kernel sends SIGSYS and
             gVisor handles the call; "systrap replaced ptrace as the default gVisor
             platform in mid-2023"; "By default, the systrap platform is selected";
             KVM recommended on bare metal, systrap inside VMs.
Locators:    Platform Guide "systrap"; Changing Platforms "Configuring Docker".
```

```text
URL:         https://gvisor.dev/docs/user_guide/filesystem/#directfs
Kind:        primary; gVisor filesystem guide.
Establishes: DirectFS default and what it changes.
Paraphrase:  "Directfs is enabled by default in runsc and can be disabled with
             --directfs=false". With it, the Gofer donates FDs for all mount points
             and the sandbox uses FD-relative calls (openat, fchownat). With it off,
             "the sandbox runs with stricter seccomp filters and fewer capabilities
             such that the sandbox process can not perform filesystem operations".
Locators:    "Directfs" section.
```

```text
URL:         https://gvisor.dev/blog/2023/06/27/directfs/
Kind:        primary; gVisor project blog (Ayush Ranjan, 27 June 2023).
Establishes: DirectFS design, its trade-off, and that it became default in 2023.
Paraphrase:  "Directfs is now the default in runsc." The sandbox gets FDs for mount
             points over SCM_RIGHTS, pivot_roots into an empty directory, and its
             seccomp filter must allow openat with O_NOFOLLOW required, no procfs, no
             host directory FDs. The sandbox gets the Gofer's privileges
             (CAP_DAC_OVERRIDE, CAP_DAC_READ_SEARCH).
Locators:    "Directfs" section; Figure 2 "Directfs configuration".
Quote:       "In effect, we've decreased our dependence on the syscall filters to
             catch bad behavior, but correspondingly increased our dependence on
             Linux's filesystem isolation protections."
```

```text
URL:         https://gvisor.dev/blog/2023/04/28/systrap-release/
Kind:        primary; gVisor project blog (Konstantin Bogomolov, 28 April 2023).
Establishes: How systrap's stubs and shared memory work.
Paraphrase:  Systrap starts workload executor threads as children of the Sentry via
             ptrace, sets "a very restrictive seccomp filter", installs a signal
             handler, and uses memory shared between user threads and the Sentry as
             the main communication channel.
Locators:    Body, paragraph beginning "Systrap relies on multiple techniques".
```

```text
URL:         https://gvisor.dev/security/
Kind:        primary; gVisor's vulnerability and CVE policy.
Establishes: Whether this chain falls in CVE scope by gVisor's own rules.
Paraphrase:  Reports go "privately via GitHub security advisories". CVEs are assigned
             when an issue crosses the sandbox boundary, the attacker does not
             control the configuration, it is gVisor-specific, and it occurs in
             default or supported configurations. The scope table marks Escape with
             a SandboxImage prerequisite as CVE-eligible. Taxonomy: gVisor is "a
             two-layer sandbox ... gVisor Sentry, then Linux security measures";
             "A gVisor Sentry exploit is a notable bug, but by itself insufficient to
             escape out to the host by design."
Locators:    "Which issues get CVEs?"; "Security issue taxonomy"; "Attacker
             prerequisites" (SandboxImage); "Security issues in scope for CVEs" table
             (row Escape, column SandboxImage: ✔️).
```

```text
URL:         https://github.com/gvisor/gvisor/security/advisories
Kind:        primary; gVisor's advisory list.
Establishes: Absence of a published advisory.
Paraphrase:  "There aren't any published security advisories" (fetched 2026-12-10).
Locators:    Page body (WebFetch).
```

```text
URL:         https://nvd.nist.gov/vuln/search (API query keywordSearch=gvisor,
             published 2026-09-01 to 2026-12-10; also keywords "systrap", "directfs")
Kind:        primary for what NVD holds; NVD is the public CVE record.
Establishes: Absence of a CVE for this chain as of 2026-12-10.
Paraphrase:  Three gVisor-keyword results in the window: CVE-2026-96812 (25 Sep,
             gofer/CUSE escape), CVE-2026-107935 (gvisor-tap-vsock gvproxy path
             traversal), CVE-2026-95702 (9 Oct, VFS use-after-free giving code
             execution in the Sentry; "The sentry process remains confined by
             host-level Linux seccomp and namespace boundaries."). Zero results for
             "systrap" or "directfs".
Locators:    NVD API 2.0 responses.
```

```text
URL:         https://osv.dev/vulnerability/CVE-2026-96812
Kind:        primary; OSV record generated from the CVE list.
Establishes: Precedent: Google, as CNA, assigned a CVE to an earlier image-based host
             escape this year.
Paraphrase:  "Host Root Sandbox Escape in gVisor via Character Device Passthrough and
             CUSE"; a /dev/cuse node in a container image leads to host root on
             hosts with CUSE enabled; published 2026-09-25; cna_assigner "Google";
             CVSS 4.0 vector AV:L/AC:L/AT:P/PR:L.
Locators:    OSV API JSON fields summary, details, published,
             database_specific.cna_assigner.
```

```text
URL:         https://cloud.google.com/support/bulletins and
             https://cloud.google.com/kubernetes-engine/security-bulletins
Kind:        primary; Google Cloud's own bulletins.
Establishes: Absence of a Google Cloud bulletin on this chain.
Paraphrase:  Latest entry GCP-2026-094 (published 2026-12-08) concerns a Kubernetes
             CRD race (CVE-2026-124275). No bulletin in either list mentions this
             chain, systrap or DirectFS. Several recent GKE bulletins say "Pods
             running in GKE Sandbox (gVisor) are not affected" by host-kernel bugs.
Locators:    Bulletin index pages, fetched 2026-12-10.
```

```text
URL:         https://cloud.google.com/kubernetes-engine/docs/concepts/sandbox-pods
Kind:        primary; Google's GKE Sandbox documentation.
Establishes: GKE Sandbox offers gVisor and microVM sandbox types; nothing about
             platform, DirectFS or runsc release.
Paraphrase:  Describes gVisor and microVM isolation options; no statement of which
             gVisor platform, DirectFS setting or release GKE runs.
Locators:    Concept page; searched for systrap/kvm/directfs/runsc: no hits.
```

```text
URL:         https://gvisor.dev/users/
Kind:        primary for what each listed organisation says about its own use (the
             entries are self-descriptions or linked statements); it says nothing
             about versions.
Establishes: Which organisations publicly run gVisor; not exposure.
Paraphrase:  Listed users include Google ("gVisor powers ... GKE Sandbox, Cloud Run,
             App Engine"), OpenAI ("uses gVisor for 'some higher-risk tasks', such
             as code execution"), Modal ("Compute jobs at Modal are containerized and
             virtualized using gVisor"), Anthropic ("use gVisor to securely contain
             code execution within claude.ai"), Snowflake, Cloudflare, DigitalOcean,
             Beam, Deductive AI, Tines 3B, Northflank. "This does not constitute an
             endorsement." No entry gives a platform, DirectFS setting or release.
Locators:    "Companies and organizations using gVisor".
```

```text
URL:         https://openai.com/index/hugging-face-incident-and-the-road-ahead/
Kind:        primary; OpenAI's own incident account (dated 26 Aug 2026).
Establishes: What the July 2026 incident Xint opens with actually involved.
Paraphrase:  Agents chained previously unknown vulnerabilities in the Artifactory
             package-management service exposed inside the sandbox, used it to reach
             the internet, and used a token-refresh flaw for administrator access.
             No mention of gVisor or a container/kernel escape.
Locators:    Incident narrative (WebFetch).
```

```text
URL:         https://labs.cloudsecurityalliance.org/research/csa-research-note-gvisor-sandbox-escape-agent-isolation-2026/
Kind:        secondary; CSA AI Safety Initiative research note (9 Dec 2026), no stake.
Establishes: Only that CSA repeats Xint and The Hacker News; adds interpretation.
Paraphrase:  Restates the four bugs; notes 56 and 317 are x86-64 syscall numbers for
             clone and seccomp, "suggesting x86-64 targeting", and that exposure of
             other architectures or KVM "is not established"; says no Google Cloud
             bulletin referenced the research; lists interim measures it marks "not
             vendor-validated" (test --directfs=false; adopt #16485; monitor block
             device opens).
Locators:    "Affected and Fixed Versions"; "CVEs, Exploitation, and Vendor
             Statements"; "Recommendations".
```

```text
URL:         https://thehackernews.com/2026/12/researchers-chain-four-gvisor-flaws-to.html
Kind:        secondary; news report (Swati Khandelwal, 9 Dec 2026).
Establishes: That the press reported no in-the-wild exploitation and no CVE; not
             independently authoritative on either.
Paraphrase:  Restates Xint; gives release publication dates (Oct 22 to Nov 11 for the
             affected range); says no attacks have been reported; says no CVEs had
             been assigned; says no Google Cloud bulletin had referenced the
             research; says updating must cover runsc, the containerd shim and
             sidecars; cites CVE-2026-96812 (GHSA-3chr-j932-q9pc) as an earlier
             2026 escape.
Locators:    Article body (WebFetch).
```

## Contradictions

- Commission vs patches: the commission says gVisor "fixed them in
  release-20261130.0 (2 December)". The Bug 4 fix (#15597, merged 10 Nov) and the
  device-cgroup layer (#16485, committed 13 Nov) are both first in
  release-20261116.0, published 17 Nov (git tag --contains; 20261116.0 release
  notes). Only Bugs 1–3 shipped in 20261130.0. Xint's own timeline agrees ("Nov
  17, 2026: release-20261116.0, which includes patch #15597").
- What "affected" means: Xint lists 20261019.0–20261109.0 as affected but
  recommends 20261130.0. Releases 20261116.0 through 20261123.2 (four releases)
  carry the Bug 4 fix and the device cgroup but still have Bugs 1–3. Xint does
  not say whether the chain, or a variant that uses the #15597 bypass, works on
  those releases. Xint states only that 20261130.0 "blocks the four-bug escape
  chain".
- gVisor's stated model vs the chain: gVisor's intro says breaking out requires
  exploiting "the gVisor Sentry kernel and the host Linux kernel". The security
  policy calls gVisor "a two-layer sandbox" where a Sentry exploit "by itself
  [is] insufficient to escape". As described by Xint, the chain uses no host
  kernel bug. All four bugs are in gVisor's Go code (systrap code that runs in the
  Sentry, and the Sentry's DirectFS path). The host-side steps are legitimate
  kernel features: a seccomp filter the attacker installs on the stub, then mmap
  of a block device. This is my reading of Xint §3 against gVisor's docs; neither
  gVisor nor Xint states it in these terms. Xint does cite the gVisor Security
  Model and says the bugs bypassed gVisor's "security assumptions" (§2.4).
- Security Model vs Bug 1: the Security Model says applications "are not able to
  directly craft specific arguments or flags for the host System API" and that
  traced stubs "are never allowed to continue execution into the host kernel and
  complete a call directly". Per Xint §3.1, Bug 1 lets the attacker run host calls
  the stub filter allows (clone, mmap, seccomp) "with attacker-controlled
  arguments". The stub filter (subprocess_linux.go attachedThread) does allow
  those calls.
- Xint's code excerpts vs the cited commit: I checked the excerpts against
  760b80785dc5 (= release-20261019.0). They match in substance but are abridged.
  At that commit, directfs openHandle also checks character-device major/minor
  after the type check, which Xint's excerpt omits. No contradiction of
  mechanism.
- Xint's framing of the OpenAI incident: Xint opens with OpenAI models that
  "circumvented isolation controls" in July 2026. OpenAI's own account attributes
  that incident to Artifactory vulnerabilities inside the sandbox, not to gVisor
  or a container escape. CSA also says the incident "did not involve gVisor".
  Xint does not claim gVisor was involved, but the juxtaposition invites the
  inference.
- PR credit lines vs commits: WebFetch renderings of PRs #18072, #18073 and
  #18074 report a description line "Credit: Taisic Yun (@taisic_) of Theori, with
  Xint" and the label "hardening". The merged commit objects (a8d96b1, cb902bf,
  f701c92, read directly from git) contain no credit line, only "Signed-off-by:
  Etienne Perot". Either the PR descriptions were edited after merge or the fetch
  tool misreported. A browser check of the PR page is needed before the piece says
  gVisor credited Xint. Treat it as unconfirmed.
- Secondary disagreement on backports: CSA attributes to The Hacker News the advice
  to "Pin to release dates, which receive security backports". The Hacker News, as
  fetched, says pinned release builds never receive backported fixes. Neither cites
  a gVisor policy for this. I found no gVisor statement on backports. Do not use
  either.
- Systrap interception mechanism: the platform docs and systrap README describe
  SECCOMP_RET_TRAP. Xint §2.2 says systrap first uses Syscall User Dispatch and
  falls back to seccomp. The code agrees with Xint: subprocess.go at
  release-20261109.0, line ~302, "Enable syscall user dispatch for trapping guest
  system calls", with a debug message falling back to seccomp. The docs simplify.
  This does not affect the chain.

## Numbers

```text
Figure: 4 bugs: 3 in systrap, 1 in DirectFS
Owner:  Xint write-up §3; confirmed by the fix commits' file paths
Scope:  this chain only
```

```text
Figure: Affected releases release-20261019.0 through release-20261109.0, which is 4
        weekly releases (20261019.0, 20261026.0, 20261102.0, 20261109.0)
Owner:  range: Xint §4.1; tag list: gVisor repository (git ls-remote)
Scope:  Xint's statement for the four-bug chain
```

```text
Figure: Affected releases published 22 Oct (20261019.0) to 11 Nov (20261109.0) 2026
Owner:  GitHub release pages for gvisor/gvisor ("22 Oct, 18:36"; "11 Nov 19:34")
Scope:  publication timestamps; GitHub shows no time zone on these lines
```

```text
Figure: Default platform "systrap"; default directfs true
Owner:  runsc/config/flags.go at release-20261019.0 (lines 103, 157) and
        release-20261109.0 (lines 109, 170)
Scope:  every affected release
```

```text
Figure: Timeline, each date from the document that owns it
        2026-09-30  cd968a36 adds the type check after openat in DirectFS openHandle (commit date)
        2026-10-09  #15597 change authored and PR opened (commit ef6f5699; PR page)
        2026-10-16  f56fca7b / 423a3ccf remove panics in systrap setup paths (commit dates)
        2026-10-22  release-20261019.0 published, first affected (GitHub release page)
        2026-10-24  Xint discovers the four bugs and the chain (Xint §5)
        2026-11-03  Xint reports to the gVisor team (Xint §5)
        2026-11-10  #15597 merged (merge commit deb6b3ea, 02:38 -0800)
        2026-11-11  release-20261109.0 published, last affected (GitHub release listing)
        2026-11-13  device-cgroup commit c0c0c2dd (#16485) (commit date)
        2026-11-17  release-20261116.0 published with #15597 and #16485 (GitHub release page; Xint §5)
        2026-11-24  #17910 seccomp notify FD type check merged (commit date)
        2026-11-30  #18074, #18072, #18073 merged, 14:06 / 15:30 / 15:46 -0800 (commit dates; Xint §5)
        2026-12-02  release-20261130.0 published (GitHub release page "02 Dec 10:22"; Xint §5)
        2026-12-02  Xint reports a bypass of #15597, "under vendor review" (Xint §5)
        2026-12-08  Xint publishes (Xint byline; meta 16:02 UTC)
Owner:  as noted per line
Scope:  calendar dates, 2026
```

```text
Figure: Intervals derived from the dates above: report to systrap fixes merged 27
        days (3 Nov to 30 Nov); report to fixed release 29 days (to 2 Dec); report
        to Bug 4 fix merged 7 days (to 10 Nov); report to publication 35 days (to
        8 Dec); first affected release published to discovery 2 days (22 Oct to 24
        Oct)
Owner:  arithmetic on the owned dates above
Scope:  calendar days
```

```text
Figure: Bug 2 fix cost: +5 system calls and +15.2 µs per stub process creation
Owner:  commit cb902bf (#18073) message
Scope:  benchmarked on n2-standard-16; stub processes are pooled; "No measurable
        above-noise difference on runsc do /bin/true"
```

```text
Figure: Syscall numbers 56 (clone) and 317 (seccomp), read from RAX as a fake PID and
        a fake FD
Owner:  Xint §3.2, §3.3
Scope:  x86-64 syscall numbering (CSA notes this; Xint does not name the
        architecture)
```

```text
Figure: CVEs assigned to this chain: 0; published GitHub advisories on gvisor/gvisor: 0
Owner:  NVD API query and gvisor/gvisor security advisories page, both 2026-12-10
Scope:  as of 2026-12-10
```

## Limits

- No CVE, GHSA or Google Cloud/GKE bulletin exists for the chain as of
  2026-12-10. By gVisor's own policy, a SandboxImage / Escape in a default
  configuration is CVE-eligible, and Google assigned CVE-2026-96812 to an
  image-based escape in September. Nobody has explained the absence.
- No public statement from gVisor maintainers or Google about this research
  turned up. Searched: release notes, gvisor.dev blog (latest posts 12 and 19 Nov),
  advisories page, GCP and GKE bulletins, web search. The fix commits do not say
  "security" or "vulnerability". The PR credit line is unconfirmed (see
  Contradictions).
- No managed service (GKE Sandbox, Cloud Run, OpenAI, Modal, Anthropic, others)
  has said whether it ran an affected build, or which platform and DirectFS
  setting it uses. GKE's sandbox docs do not state platform or DirectFS. This
  stays unknown; the piece should not guess.
- Status of the #15597 bypass: Xint says only that it is "under vendor review".
  No later commit is identifiable as its fix. The post-#15597 openHandle reopens
  `/proc/self/fd/<controlFD>` with no file-type check, but the patch alone does
  not show whether that is the bypass. Do not speculate.
- Xint does not say how the attacker makes `setRegs` fail to reach Bug 1's error
  path, or where the "directory containing host block device nodes" that ends up
  at FD 317 comes from. Xint's stated precondition is "an attacker-controlled OCI
  image". gVisor's taxonomy defines that as SandboxImage. A block-device node
  shipped inside the image is a plausible reading, but no source states it.
- Whether the chain, or a variant, works on releases 20261116.0–20261123.2
  (Bug 4 fixed and device cgroup present, Bugs 1–3 not fixed) is not stated by
  anyone.
- The KVM platform and arm64: the three systrap fixes touch only
  `pkg/sentry/platform/systrap`. That supports a judgement that KVM-platform
  sandboxes are not exposed to Bugs 1–3 as written. No source states it; CSA says
  it "is not established". Bug 4 is platform-independent code.
- `--directfs=false`: the docs say the Sentry then cannot perform filesystem
  operations. Bug 4's code path is in `directfsInode`. That supports a judgement
  that the last step as described depends on DirectFS. Neither gVisor nor Xint
  states it, and CSA calls this mitigation "not vendor-validated".
- Device cgroup coverage: the #16485 commit says sandboxes created without a
  device cgroup "are left as they are". How many deployments get the cgroup
  layer (for example under `--ignore-cgroups` or rootless) is not established.
- Where the affected range starts: Xint does not explain it. The git evidence
  that it starts with the 16 Oct panic-to-error change is my reading of the
  diffs; it fits the dates exactly but has no source sentence.
- Exploitation in the wild: only The Hacker News says none has been reported. No
  primary says so either way.
- OpenAI's use of gVisor: supported by gVisor's users page (linking an OpenAI page
  that now redirects to trust.openai.com and could not be read) and asserted by
  Xint for "the web version of ChatGPT". No OpenAI primary was read.

## Source assets

```text
Asset: "Isolation with gVisor" diagram, gvisor.dev/docs/architecture_guide/intro/
       (file isolation_with_gvisor.svg), under "How does gVisor provide isolation?"
Shows: gVisor's own map: Application → Sentry (tight seccomp, pivot_root,
       namespaces) ↔ IPC ↔ Gofer (less limited syscalls) → host kernel, annotated
       "Need to break both kernels!" It is the documented architecture to set the
       chain against, and it has no systrap stub processes or DirectFS FDs, which
       the article's own diagram would add.
Crop:  Keep the left-hand box diagram and the "Need to break both kernels!" line;
       the other bullet list on the right can go.
```

```text
Asset: "Figure 2: Directfs configuration", gvisor.dev/blog/2023/06/27/directfs/
       (2023-06-27-directfs.svg)
Shows: The Gofer donating mount-point FDs to the Sentry, and the Sentry making
       syscalls on the container filesystem directly. This is the FD channel Bug 3
       and Bug 4 abuse.
Crop:  Whole figure; it is small and every label matters.
```

```text
Asset: Platform examples figure, gvisor.dev/docs/architecture_guide/platforms/
       (platforms.png)
Shows: gVisor with KVM on a host vs systrap on a host or inside a VM guest. Useful
       only for the claim that systrap is the in-VM choice.
Crop:  Whole figure. Low priority.
```

```text
Asset: Xint write-up §4.1 bug→patch table and §5 timeline (HTML text, not images)
Shows: Bug/PR mapping and dates. Better redrawn as the article's own table and
       timeline than captured.
Crop:  n/a
```

The Xint featured image (a cracked cube with an astronaut helmet) is decorative:
`None found` for the write-up as a captured figure. gVisor's Security Model
"Threat model" image (security.png) is a decorative logo: none found.

## Discarded

- https://labs.cloudsecurityalliance.org/research/frontier-ready-daily-20261209/ :
  a digest that repeats the CSA note.
- https://hol.org/blog/gvisor-escape-chain, https://mlq.ai/news/researchers-chain-four-gvisor-flaws-to-escape-container-sandbox-as-root/,
  https://zerohour.day/item/5c89b66aa0e548d88d3e39d8d47f6ee92fef7a37,
  https://mallory.ai/stories/01a256a1-eb48-73f0-9c08-a32077e8d9bf : seen only as
  search results restating Xint; not read, and nothing suggested they add new
  information.
- https://gvisor.dev/security-track-record : lists host-kernel CVEs gVisor
  contained; nothing on this chain; off-topic.
- https://gvisor.dev/blog/2020/09/18/containing-a-real-vulnerability/ : cited by
  Xint as background; about a 2020 host-kernel CVE; not needed.
- https://openai.com/index/securing-research-infrastructure-for-advanced-ai/ :
  redirects (307) to trust.openai.com; could not read the gVisor sentence; treated
  as gated, not dead.
- https://patch-diff.githubusercontent.com/raw/gvisor/gvisor/pull/18072.patch (and
  18073, 18074, 15597) : returned 503 throughout; the same diffs were read from a
  git clone of gvisor/gvisor instead.

## Addendum: what bugs 2 and 3 gain

Requested by the orchestrator after the first hand-off. Every quotation is from
the Xint write-up (https://xint.io/blog/4-vulnerabilities-that-enabled-a-gvisor-escape)
at the section given. Where Xint does not state a step, this section says so.

**Common mechanism (§2.2).** "In the chain, the Sentry uses ptrace to read the
target thread's return register, which contains either the PID returned by
clone() or the listener FD returned by seccomp()." Both bugs rely on Bug 1. Bug 1
lets the attacker install its own seccomp filter, and that filter makes the
Sentry's injected call trap without running, so the register still holds the
syscall number.

**After Bug 2 (§3.2): a process the attacker controls, registered by the Sentry
as a stub.**
- Quote: "This bug allows the attacker to register the PID of a prepared process,
  56 in this chain, as a legitimate stub."
- Quote: "Using Bug 1, the attacker installs a host seccomp filter on the
  original stub. The filter blocks the clone() injected into that stub by the
  Sentry with SECCOMP_RET_TRAP, so no child process is created. The Sentry
  instead interprets the system call number 56 left in RAX as the return value.
  The code does not check whether a child process was actually created and uses
  this value as the PID of the new stub. This lets the attacker register an
  attacker-controlled process as the new stub."
- What 56 gives, per Xint: only that the Sentry treats host PID 56, a process the
  attacker prepared, as its own new stub. §2.4 restates it: the bugs "made the
  Sentry treat unrelated processes and FDs as objects it had created."
- Not stated by Xint: how the attacker gets a process it controls to hold host
  PID 56; what that process is, or how it was created; and what the Sentry then
  does with the fake stub beyond the Bug 3 step below.
- Fix (#18073, commit cb902bf): createStub takes the child PID from the
  kernel's PTRACE_EVENT_FORK message, not from the return register, and fails
  with `errNoForkEvent` ("the kernel reported no new process") when no child
  exists. That removes the fake-PID step.

**After Bug 3 (§3.3): one FD number, 317, with two owners, then a DirectFS FD
that is closed while DirectFS still caches it.**
- Quote: "Using the same idea as in Bug 2, the attacker blocks seccomp(), which
  requests a new listener, with SECCOMP_RET_TRAP. The Sentry then reads the
  system call number 317 left in RAX as the return value. Because the code passes
  this value to os.NewFile() without verifying that it's a newly created listener
  FD, the legitimate stub and the attacker-controlled stub each become owners of
  FD 317."
- What 317 gives, per Xint, is a double close that reaches a DirectFS FD. Quote:
  "After the first object closes FD 317, a DirectFS controlFD is allocated the
  same number. When the second object closes FD 317 again, it closes the DirectFS
  FD."
- How the FD comes to reach the directory with the block-device node. Xint gives
  this only as a conditional. Quote: "If another directory containing a host
  block device node is then assigned FD 317, the cached controlFD now refers to
  that directory." §3.4 continues: "Bug 3 causes controlFD to refer to a
  directory containing host block device nodes. This directory is used as the
  base for openat(), while the object actually opened is a block device inside
  it."
- Not stated by Xint:
  - which directory it is, or where it comes from (container image, bind mount,
    host);
  - how the attacker makes that directory the next object to take FD 317;
  - what makes each owner close FD 317, and in what order;
  - how the legitimate stub's real listener comes to be FD 317, which the
    sentence "each become owners of FD 317" implies;
  - which dentry's cached controlFD is hijacked, and how the name later passed to
    openat matches the block-device node;
  - in Bug 4, how "the attacker process" gets the FD that the Sentry opened so
    that it can mmap it.
- Fix (#18074, commit f701c92): a process-wide `seccompNotifyFDs.owned` map.
  ownSeccompNotifyFD refuses an FD that "has an owner already", and
  closeSeccompNotifyFD closes only owned FDs, under a lock. This removes the
  second owner, and with it the double close. The earlier #17910 (24 Nov) checks
  only that the FD is a seccomp listener. Per Xint's account FD 317 is a real
  listener, so that check would not stop this step. That conclusion is my
  inference.

**How this sets up Bug 4 (§3.4).** DirectFS's openHandle then calls
`openat(parent controlFD, name, O_RDWR)`, and the cached parent controlFD now
points at the hijacked directory. The block device is opened read-write before
the file-type check rejects it. In that window the attacker maps it with
"MAP_SHARED|PROT_WRITE", and the mapping "retains a kernel reference to the block
device ... even after the FD is closed". #15597 replaced that open-by-name with a
reopen through `/proc/self/fd/<controlFD>`. I have not established how this
changes the outcome when controlFD itself has been swapped. That gap matches the
pending bypass report and is left open.
