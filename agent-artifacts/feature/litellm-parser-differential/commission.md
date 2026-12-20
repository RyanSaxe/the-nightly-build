# Commission: feature/litellm-parser-differential

Authorized by `nb duty` for 2026-12-20: open series, no commissions queued. One article. Template `article`. Strict word band 600–1200, 2–4 flex sections, at least five sources.

## Topic decision

A scout opened four candidates. Rejected: the preliminary Azure Storage incident review of 13–14 December (a final review is due within two weeks and may revise it, and the paper's `feature/microsoft-365-gateway-cascade` sits close); the BICCN mouse-brain connectivity package in Nature (no single testable finding in the summary paper); the NTSB preliminary report on the Greenacres Learjet 60 crash (no cause stated; high risk of speculation). Chosen: the run of LiteLLM proxy security advisories published on GitHub on 16 and 18 December 2026 (https://github.com/BerriAI/litellm/security/advisories), led by GHSA-6g5v-v6mm-qqfv (CVSS 9.9).

LiteLLM's proxy is an open-source gateway many teams put in front of their model providers; it holds the providers' API keys and issues its own "virtual keys" to callers. Readers who build ML systems in production may run it.

## The angle to test

The scout's reading of the lead advisory: the authentication layer reads a request whose Content-Type is a mixed-case form type as having an empty body, while the route handler parses the same body as JSON, so the checks on restricted fields run against nothing (CWE-436, interpretation conflict). A holder of any virtual key, even one limited to one model, could then redirect the proxy's provider credentials or reach the master key. Two further advisories (GHSA-w3rf-r5cc-8jcg, CVSS 8.8; GHSA-pr9m-xfj5-j534, CVSS 9.8) describe request fields written unchecked to spend logs, reaching a database query that can create a proxy_admin, and one path that works without authentication, ending in code execution through a custom-code guardrail.

The researcher's job includes trying to break this reading: what each advisory actually states (affected versions, fixed versions, preconditions, whether a default deployment is exposed, what the attacker ends up holding), whether the fixing commits or pull requests can be opened and confirm the mechanism, and whether the chain from virtual key to provider secrets is one the advisories state or one we would be assembling. Record every advisory dated 16–18 December with its ID, CVSS, CWE, versions and one-line mechanism, since the scout saw only page 1 of 6 of the list. If the parser disagreement turns out to be described differently or the chain is our inference, tell me before the writer is briefed; the article reports what the documents support.

Readers know HTTP and auth middleware in general. Teach what a parser differential is in this case only as far as the argument needs: one request, two code paths, two readings of its body.

## Visuals the evidence may support

A two-path diagram of one request through the auth check and the route handler, each with its reading of the body; a ladder or table from a scoped virtual key to proxy_admin to code execution to provider secrets, each rung tied to an advisory; a version table of where each fix landed. Build each section around one.

## Recent patterns to break (last five features)

- Headlines are long single-clause claims with a number or a named document ("The MAGiDiff paper never tests…", "Debris lay at Shap for 90 minutes…", "Counting bank holidays adds a tenth…"). Use a shorter build; no CVSS score in the headline.
- Deks name an institution and a figure, then add a clause with "which" or "after". Vary the build.
- Section headings in the last three often begin with a number or a quoted phrase ("Fifty per cent, one step above…", "From 04:40 to 06:09:30", "Why 2022's excess grows by 4,306"). Avoid that.
- Do not open with "a single request" or a generic supply-chain framing; the last security features (PyPI Trusted Publishing, gVisor) opened on the attacker's path. Open on the finding.

## Neighbours in this edition

Daily Brief (US news and two technology items; it will be told not to carry the LiteLLM advisories) and an RL lesson on count-based exploration bonuses. No overlap.

## Roles

- writing-coach 01: model sonnet (capable), effort low.
- researcher 01: model inherit, effort high.
- writer 01: model inherit, effort high.
- editor 01: model inherit, effort high, required.

## Decisions after research 01 (supersede "The angle to test" where they differ)

- Decided finding: GHSA-6g5v-v6mm-qqfv is a parser differential. At authentication LiteLLM handed a request with a mixed-case multipart/form Content-Type carrying a parameter (for example `Multipart/Form-data; boundary=x`) to the form parser and read an empty body, while the rerank and adapter pass-through handlers parsed the same bytes as JSON, so the restricted-field checks never saw `api_base`. The fix commits show both readers. The article explains the mechanism from the commit, including that a bare mixed-case media type with no parameter does not trigger it, and that a pre-fix docstring already described the same split for an earlier trigger. The fix also realigned other encodings (UTF-16/32, BOM, non-UTF-8); one sentence at most.
- The consequence (any virtual key, "even one limited to a single model", reaching the proxy's environment and master key) is the advisory's own statement; attribute it to the advisory. How the environment is read (`user_config` and `os.environ/` references) rests on Vero Security's post; attribute it to Vero or leave it out. Do not say a default deployment is exposed; no advisory says so. Whether the key's model must be a rerank model is unknown; do not imply either way.
- GHSA-pr9m-xfj5-j534 is framed as the advisory frames it: not a separate vulnerability, but a way to reach the first step of GHSA-w3rf-r5cc-8jcg (spend-log query injection that creates a proxy_admin) without credentials on older lines, fixed publicly in 1.108.21 and 1.111.1 on 28 November, 20 days before the advisory. Code execution is w3rf's second step and needs proxy_admin. Do not present "no key to code execution" as one stated path. Do not draw or describe the injected query or field; no public source names them. The escape mechanism is the researcher's inference from diffs; leave it out or state it as an inference.
- Scale: 27 advisories in two days (22 on 16 December, 5 on 18 December), out of 58 on the list. A table or ladder may use the record's full table. Note that 1.114.0 fixes the 16 December set but is affected by the 18 December set; the version advice must be exact.
- Reporter: credit the advisory's handle (jakored1). Vero Security's Dor Benjamin says he reported the bug on 7 October and published a demonstration on 18 December; attribute that account to Vero and do not tie it to the handle.
- Unknowns stated plainly where relevant: exploitation in the wild, and whether upgrading removes a proxy_admin already created. One sentence; no speculation.
- Long quotations from advisory pages must be checked against the live page (the researcher's fetch tool caps quotes); if they cannot be checked, paraphrase with attribution.

## Decisions after editor 01

- The 6g5v advisory reads "including a key limited to a single model", not "even one limited to a single model"; this supersedes the wording quoted in the decisions after research 01 and in the evidence record. The article paraphrases it.
- The evidence record's note that the fix's tests include a mixed-case row without a parameter is wrong; the auth test in abb0a82e has only the row with a parameter. The article's claim about a bare mixed-case header rests on the library source.
