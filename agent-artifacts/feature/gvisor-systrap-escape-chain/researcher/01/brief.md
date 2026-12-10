# researcher brief: feature/gvisor-systrap-escape-chain (01)

Inputs:
- ../../editorial-direction.md — standing directions
- ../../commission.md — topic, angle, candidate primary documents
Output: researcher/01/evidence.md (paths relative to the artifact root
/home/user/the-nightly-build/.nb-work/feature/gvisor-systrap-escape-chain/agent-artifacts/feature/gvisor-systrap-escape-chain)

Work from these inputs. Do not tour the repository, the Git history or the archive for
background. Where something you need is missing, ask me.

Read the Xint write-up in full, then the gVisor release and the fix PRs and their diffs,
then gVisor's own docs on its architecture (Sentry, Gofer, platforms, systrap, DirectFS,
defaults). For each of the four bugs record: component, what it lets the attacker do, the
precondition, and the fix, with the passage or diff hunk. Record the disclosure timeline
with dates from the document that owns each date. Record what the defaults are (platform,
DirectFS) in the affected versions, and which versions are affected. Search for CVE IDs,
any statement from Google/gVisor maintainers, and any statement from managed services
that run gVisor; record absence as absence. Look for anything that breaks the angle.
Identify any figure in a primary document that could be captured with `nb asset`.
