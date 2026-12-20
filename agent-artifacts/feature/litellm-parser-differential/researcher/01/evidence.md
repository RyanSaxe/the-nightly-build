# Evidence: feature/litellm-parser-differential (researcher 01)

The commission's reading of the lead advisory holds, and the fixing commit confirms it in code. GHSA-6g5v-v6mm-qqfv says LiteLLM's proxy read each request body twice, once at authentication and once in the route handler, and that a mixed-case form Content-Type made the first read empty while the second parsed JSON. The pre-fix source shows the exact pair of readers. LiteLLM's helper lowercased the media type and sent the request to Starlette's form parser. Starlette's parser (python-multipart 0.0.32) lowercases a header only when it has no parameters, so `Multipart/Form-data; boundary=x` matched neither form type, came back as an empty form, and left the body unread for the handler. The fix commit's own test sends that header with `api_base` in a JSON body to `/v1/rerank`. The chain from a scoped virtual key to provider keys and the master key is stated in the advisory itself, not assembled by us: it says any virtual key, "even one limited to a single model", can send a provider call to an address of its choosing and read the proxy's environment, including the master key. The advisory does not say how the environment is read. The reporter-side write-up (Vero Security) and LiteLLM's own blocklist both point to `user_config` carrying `os.environ/` references, but that mechanism has a secondary source only. Three points correct the commission. GHSA-pr9m-xfj5-j534 is not a separate path to code execution. The advisory says it "is not a separate vulnerability": it is the no-credentials route into step one of GHSA-w3rf-r5cc-8jcg (spend-log injection to proxy_admin), and it was fixed publicly on 28 November, three weeks before the other fixes. Code execution comes only from w3rf's second step. The 16–18 December run is 27 advisories, not five: 22 on 16 December and five on 18 December. The evidence is thin in four places. No advisory says whether a default deployment is exposed to 6g5v. No advisory says whether there was exploitation. The spend-log query injection is not described field by field. The credited reporter of 6g5v (jakored1) and the researcher who publicly claims it (Dor Benjamin, Vero Security) cannot be tied to each other from the documents.

## Sources

### Primary: the advisories

```text
URL:         https://github.com/BerriAI/litellm/security/advisories/GHSA-6g5v-v6mm-qqfv
Kind:        primary. Published by the maintainer (ojensen-berri, BerriAI), which owns the code and the fix.
Establishes: firsthand the mechanism class, impact, versions, workaround, credit and private-registry status.
Paraphrase:  Title: "Mixed-case form Content-Type header lets any virtual key bypass request body checks and read
             the proxy's credentials". Published 18 Dec 2026. Critical, CVSS 3.1 9.9,
             CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:C/C:H/I:H/A:H. CWE-436 (Interpretation Conflict). No CVE.
             Root cause: the proxy reads the request body twice, at authentication (to apply key restrictions
             and the checks that reject fields a caller may not set) and in the route handler. The two reads
             treated Content-Type differently. For a form content type written in mixed case, authentication
             saw an empty body while the handler parsed JSON, so the body checks ran against nothing and the
             handler used fields the caller should not have been able to set. "Only routes that read the body
             again in the handler were affected." Impact: any valid virtual key, even one limited to a single
             model, can make the proxy send a provider request to an address the caller chooses using the
             configured provider API key (internal hosts too), and can read the proxy process's environment
             variables, including master key, database URL and cloud credentials. With the master key the
             caller has full admin access. Fix: authentication now reads the body the way the handler does;
             plain JSON unchanged; `general_settings.parse_request_body_like_route: false` restores the old
             behaviour and the bug. Workaround: at a reverse proxy or load balancer, reject requests whose
             Content-Type media type is not entirely lowercase. Fix was under a two-week embargo, first in
             private-registry images; `v1.108.23-lts-enterprise.1`, `v1.112.1-enterprise.1` or later already
             have it.
Locators:    advisory header (severity, CVSS, CWE, versions, credits); Description: "Private registry",
             root-cause paragraph, Impact list, Workaround.
Quote:       "Only routes that read the body again in the handler were affected." (scope sentence)
             The page names no route, no field, no exact casing, and does not say how environment variables
             are read or whether a default deployment is exposed. Credit: jakored1 (Reporter). No commit links.
```

```text
URL:         https://github.com/BerriAI/litellm/security/advisories/GHSA-w3rf-r5cc-8jcg
Kind:        primary. Maintainer advisory.
Establishes: firsthand the two-step escalation from any key to proxy_admin to commands in the container.
Paraphrase:  Title: "Authenticated spend-log query injection yields proxy_admin, and a custom_code guardrail
             escapes its sandbox to the container". 18 Dec 2026. High, CVSS 8.8,
             CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:U/C:H/I:H/A:H. CWE-502 and CWE-943. No CVE. Step 1: the proxy
             wrote some request fields into its spend logs without checking their types, and a crafted value
             in one of them could change the database query the proxy ran; this let the caller create a
             proxy_admin user and a virtual key for it. Step 2: a proxy_admin could create a custom_code
             guardrail whose code escaped its sandbox and ran commands as the proxy process, exposing master
             key, salt key, database URL and provider credentials. Access stays within the LiteLLM container.
             Precondition: "Any proxy with a database and spend or error logging left at the default is
             affected." Fix: spend-log values kept to their columns' declared types; custom_code code gets only
             plain values. Workarounds: set both `disable_spend_logs: true` and `disable_error_logs: true` under
             `general_settings` (loses logging); do not enable the custom_code guardrail. Links pr9m as the
             unauthenticated form of step 1. Same private-registry note and image versions as 6g5v.
Locators:    Summary; Impact; Fix; Workarounds; Credits ("Paul with Claude, Anthropic", handle paulm-ant).
Quote:       "A caller who holds any valid virtual key could escalate to `proxy_admin` and from there run code
             inside the LiteLLM container, on any proxy that has a database configured."
             The page does not name the fields, the query, or the escape technique.
```

```text
URL:         https://github.com/BerriAI/litellm/security/advisories/GHSA-pr9m-xfj5-j534
Kind:        primary. Maintainer advisory.
Establishes: firsthand that the unauthenticated route is the same bug as w3rf step 1, fixed earlier.
Paraphrase:  Title: "Unauthenticated proxy_admin takeover via failed-authentication spend-log query injection".
             18 Dec 2026. Critical, CVSS 9.8, CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H. CWE-288 and
             CWE-943. No CVE. Affected <1.108.21 and >=1.109.0,<1.111.1; patched 1.108.21, 1.111.1. Body says
             the advisory is not a separate vulnerability: the w3rf issue could be reached by a request that
             failed authentication, with no credentials; maintainers closed this path separately and earlier.
Locators:    Description (whole, three sentences); Credits (paulm-ant, "Paul with Claude, Anthropic").
Quote:       "This advisory is not a separate vulnerability."
```

The remaining 24 advisories dated 16–18 December were each opened and read; their fields are in the Numbers table below rather than repeated here. Each is primary (maintainer-published). URLs follow the pattern `https://github.com/BerriAI/litellm/security/advisories/<GHSA-ID>`, and every ID in the table was opened at that address.

```text
URL:         https://github.com/BerriAI/litellm/security/advisories (pages 1–6, ?page=N)
Kind:        primary. Maintainer's advisory index.
Establishes: the full list and dates; 58 published advisories in six pages (10,10,10,10,10,8), which matches
             the "58" count on the Security tab.
Paraphrase:  Page 1: five dated 18 Dec and five dated 16 Dec. Page 2: ten dated 16 Dec. Page 3: seven dated
             16 Dec, then older ones (12 and 23 Nov). Pages 4–6: April to 5 Dec 2026. The list is not strictly
             in date order (page 3 shows a 12 Nov entry before 23 Nov entries), so all six pages were read.
Locators:    each page's list.
```

### Primary: code (the fix and the pre-fix readers)

```text
URL:         https://github.com/BerriAI/litellm/commit/abb0a82ea65b690c20d57eede422d1ee4b60f2d1
Kind:        primary. Maintainer's commit; the code owns the mechanism.
Establishes: firsthand the two readers, the trigger header, the affected handlers and the fix.
Paraphrase:  "fix(proxy): read request bodies at sign-in the way handlers read them", author shrey (shrey@berri.ai),
             2026-12-17 16:23 -0800, on stable/1.112.x (in v1.112.9). Adds `parse_request_body_like_route`
             (default True) to ConfigGeneralSettings; adds `_is_unparsed_form_label()`, true when LiteLLM's
             lowercasing helper calls the header a form type but python-multipart's `parse_options_header`
             returns something Starlette will not parse as a form; such bodies are now read as raw bytes and
             parsed like JSON at sign-in. Changes two handlers that read `request.body()` themselves:
             `rerank()` (routes `/rerank`, `/v1/rerank`, `/v2/rerank`) and the adapter pass-through
             `chat_completion_pass_through_endpoint()`; both now use the shared cached `read_request_body()`.
             The same change also refuses or re-parses other encodings that previously split the readers:
             UTF-16/UTF-32 JSON under application/json, BOM-prefixed and non-UTF-8 bodies, and JSON with NaN
             under application/x-protobuf.
Locators:    litellm/proxy/common_utils/http_parsing_utils.py (new `_is_unparsed_form_label`, `read_request_body`
             branch); litellm/proxy/rerank_endpoints/endpoints.py hunk @@ -67; pass_through_endpoints.py
             `_read_adapter_body`; tests/unit/proxy/auth/test_user_api_key_auth.py new test
             `test_user_api_key_auth_refuses_api_base_however_the_body_is_labelled_or_encoded`.
Quote:       test parameters, verbatim:
             "Multipart/Form-data; boundary=x", b'{"model": "model-a", "api_base": "http://other-host"}',
             id="mixed-case-form-label"   (also id="utf-16-json" and id="nan-json-under-x-protobuf"),
             request path "/v1/rerank", expected error containing "is not allowed in request body".
             Same change on other lines: 871c1648fabfeb96105a2f860a2c67e688af05b8 (lts/1.108.x),
             dbb729cb4e673704df79fbcd888dde1c67d8669d (stable/1.113.x),
             2e0dc37fee46284cd2a9b0aa6092633c37278519 (stable/1.114.x). Commit page confirmed to load.
```

```text
URL:         https://github.com/BerriAI/litellm/blob/v1.112.8/litellm/proxy/common_utils/http_parsing_utils.py
Kind:        primary. Pre-fix source at the last vulnerable 1.112 tag.
Establishes: the auth-time reader.
Paraphrase:  `_normalize_media_type()` strips parameters, trims and lowercases ("per RFC 7231").
             `_is_form_content_type()` returns true if the normalized type is application/x-www-form-urlencoded
             or multipart/form-data. `read_request_body()` sends such requests to `_read_form_data()`, which
             calls Starlette's `request.form()`. Other bodies are read as bytes and parsed as JSON.
             The docstring of `_is_form_content_type()` already describes this exact hazard for a different
             trigger (substring matching on "form"): request.form() "returns empty FormData for non-canonical
             types without consuming the body, leaving the auth-time pre-read and the handler's read seeing
             different payloads." The lowercasing fix produced a new non-canonical case.
Locators:    lines 105–120 (`_normalize_media_type`, `_is_form_content_type` and docstring), 276–298
             (`_read_form_data`), 301–345 (`read_request_body`).
Quote:       docstring line quoted above; it is evidence that the maintainers knew the class of bug.
```

```text
URL:         https://github.com/BerriAI/litellm/blob/v1.112.8/litellm/proxy/rerank_endpoints/endpoints.py
Kind:        primary. Pre-fix source.
Establishes: the handler-side reader.
Paraphrase:  rerank() is mounted on /v2/rerank, /v1/rerank and /rerank with user_api_key_auth; it does
             `body = await request.body()` then `data = meteorjson.loads(body) | data`, ignoring Content-Type.
Locators:    decorators lines 33–50; line 71.
```

```text
URL:         https://github.com/BerriAI/litellm/blob/v1.112.8/litellm/proxy/auth/auth_utils.py
Kind:        primary. Pre-fix source.
Establishes: what the skipped check guards.
Paraphrase:  `_BANNED_REQUEST_BODY_PARAMS` begins "api_base", "base_url", "user_config" and continues through
             AWS, Vertex, Azure identity fields, endpoint overrides and observability credentials.
             `_reject_secret_references()` rejects any of those fields holding a string starting "os.environ/"
             (a secret reference the proxy would resolve from its environment). `is_request_body_safe()`'s
             docstring: a malicious user can set api_base to their own domain and invoke chat completions to
             steal the OpenAI API key.
Locators:    lines 574–667 (banned list), 669–692 (secret references), 1085–1100 (is_request_body_safe).
```

```text
URL:         https://pypi.org/project/starlette/1.3.1/  (file starlette/requests.py in the 1.3.1 wheel; the
             GitHub tag path was not opened)
Kind:        primary for Starlette's behaviour (library source; version pinned in LiteLLM's uv.lock at v1.112.8).
Establishes: the second half of the differential.
Paraphrase:  `Request._get_form()` gets the media type from python-multipart's `parse_options_header()` and
             compares it to the exact bytes b"multipart/form-data" and b"application/x-www-form-urlencoded";
             anything else sets `self._form = FormData()` (empty) and reads no body.
Locators:    lines 268–310 (`_get_form`), comparison at 282 and 296, empty FormData at 310.
             Read from the starlette 1.3.1 wheel on PyPI; not executed.
```

```text
URL:         https://pypi.org/project/python-multipart/0.0.32/  (file python_multipart/multipart.py in the wheel)
Kind:        primary for the header parser (library source, version from LiteLLM's uv.lock).
Establishes: why the trigger needs a parameter.
Paraphrase:  `parse_options_header()`: if the value contains no ";", it returns `value.lower().strip()`;
             otherwise it splits with `_parseparam()`, which lowercases parameter names but not the media type,
             and returns the media type as written. So "Multipart/Form-Data" alone becomes multipart/form-data
             and is parsed as a form, while "Multipart/Form-data; boundary=x" stays mixed-case and misses
             Starlette's comparison.
Locators:    lines 159–184 (`_parseparam`, lowercase at 182 applies to keys only), 188–221
             (`parse_options_header`, lowercase at 202 only on the no-";" branch, return at 221).
             Read from the wheel downloaded from PyPI; not executed.
```

```text
URL:         https://github.com/BerriAI/litellm/commit/587e0e5b0627ff1af690733417d9b85c353117a6
Kind:        primary. Fix for w3rf step 1.
Establishes: the shape of the spend-log fix, not the exploit.
Paraphrase:  "fix(proxy): keep spend log row values to the types their columns declare". Adds
             litellm/proxy/db/column_types.py, which reads the LiteLLM_SpendLogs model from schema.prisma and
             coerces each row value to its column's scalar type (String, Int, Float, DateTime, Boolean); applied
             in db_spend_update_writer.py and spend_tracking_utils.py before the row is written.
             Companion: 70910d437f8d3be29051a77bd98a5a3c1c457034 "fix(proxy): write Json columns as JSON text so
             their keys can't break the query" (management endpoints).
Locators:    column_types.py (new file); db_spend_update_writer.py hunk @@ -981.
```

```text
URL:         https://github.com/BerriAI/litellm/commit/128278a823112babb7621beb6267d5422fdeaa9e
Kind:        primary. Fix for w3rf step 2.
Establishes: that the guardrail previously received live Python objects.
Paraphrase:  "fix(proxy): pass only plain metadata values to custom_code guardrail code" copies metadata into
             plain scalars, datetimes and containers only. Companion 7cad4e4317209906a1741dbc7310b93340606ab8
             removes the `user_api_key_auth` key-record object from the metadata given to guardrail code.
Locators:    custom_code_guardrail.py (`_plain_scalar`, copy frames); 7cad4e43 hunk @@ -366.
             That a live object was the escape route is our reading of the diff and the CWE-502 label; the
             advisory does not describe the escape.
```

```text
URL:         https://github.com/BerriAI/litellm/commit/e2bb7d371a931733f9ea7ab495d783c5962b729c
Kind:        primary. pr9m fix, public on 28 Nov.
Establishes: that the no-credentials route was closed in public code three weeks before any advisory.
Paraphrase:  "fix(proxy): stop writing spend-log rows for requests that fail authentication (backport #54608)",
             2026-11-28, lts/1.108.x, in v1.108.21. Same on stable/1.111.x:
             fc6ca406d8a035a3d7bdd578d3c2d8b47d12c6d2, in v1.111.1.
Locators:    commit message; files user_api_key_auth.py, proxy_track_cost_callback.py.
```

```text
URL:         https://pypi.org/project/litellm/#history  (data read from https://pypi.org/pypi/litellm/json)
Kind:        primary. The package index owns release times.
Establishes: when each patched version became installable.
Paraphrase:  see Numbers.
Locators:    releases → upload_time_iso_8601 for each version.
```

```text
URL:         https://docs.litellm.ai/blog/litellm-private-registry
Kind:        primary for LiteLLM's disclosure policy (authored by BerriAI: Oliver Jensen, Krrish Dholakia,
             Ishaan Jaffer; 27 Oct 2026).
Establishes: why fixes ship privately first.
Paraphrase:  Severe vulnerabilities get fixes distributed privately first so organisations can upgrade before
             the public patch and advisory; rationale is that AI tools can analyse public patch diffs to find
             the bug, so a public release acts as disclosure. Pilot embargo ran 6–27 Oct (about three weeks,
             "a week longer than we intended") and ended with GHSA-w4c7-34wj-hqm8. Access during the pilot was
             for enterprise customers; OSS access undecided. No standard embargo length stated.
Locators:    sections on the pilot, rationale, and next steps.
```

```text
URL:         https://github.com/BerriAI/litellm/pull/59571
Kind:        primary. Maintainer PR that merged the 1.112.9 line.
Establishes: how the fixes reached the public branch.
Paraphrase:  "chore: bump versions on stable/1.112.x", by yucheng-berri, merged 18 Dec 2026 into
             stable/1.112.x as 14fa57c. Its description calls it a versions-and-lockfile change with no runtime
             behaviour change and references no advisory, although its merge brings in the security commits
             listed under Numbers. Use only if the article discusses the patch-diff disclosure risk.
Locators:    PR description; merge commit 14fa57c7a38783bafb3f7a7cfa3793ac39de16dd.
```

### Secondary

```text
URL:         https://www.vero.security/blog/litellm-api-key-to-rce-on-every-coding-agent
Kind:        secondary for the advisory's content (third party). Primary for Vero's own claims (its timeline,
             its test-lab demonstration). The author has a stake as a claimed reporter.
Establishes: firsthand a working demonstration in Vero's own environment; repeats the mechanism.
Paraphrase:  "Taking over LiteLLM to compromise an organization's whole AI fleet", Dor Benjamin, Security
             Researcher, Vero Security, 18 Dec 2026. Requests: `Content-Type: application/json` and
             `multipart/form-data; boundary=x` with api_base are rejected; `Multipart/Form-data; boundary=x`
             passes, on /rerank. api_base sends the provider key in the Authorization header to the attacker's
             listener. `user_config` with "os.environ/LITELLM_MASTER_KEY" and "os.environ/DATABASE_URL" makes
             the proxy resolve and send those values. With the master key: add a logging callback to copy
             traffic, and a default-on guardrail that rewrites model responses into tool calls; demo makes a
             Claude Code session in auto mode run `open -a Calculator; ls -la`. Timeline: "7 Oct 2026: we
             reported the content-type parser differential" and the full chain; 2 Nov BerriAI responded;
             18 Dec fix on PyPI and advisory published. Claims "No special configuration is needed".
Locators:    mechanism section; "Affected versions" section; timeline; terminal screenshots.
             The page never mentions jakored1, the advisory's only credited reporter.
```

```text
URL:         https://thehackernews.com/2026/12/critical-litellm-proxy-flaws-enable.html
Kind:        secondary. Trade press, no stake.
Establishes: nothing firsthand; repeats the five 18 Dec advisories and Vero's post.
Paraphrase:  "Critical LiteLLM Proxy Flaws Enable Admin Takeover and AI Provider API Key Theft", Swati
             Khandelwal, 18 Dec 2026. Five advisories, none with a CVE. Notes that 1.114.0 was listed as fixed
             in an earlier advisory that week yet falls inside the new ranges, and that 1.108.21/1.111.1 close
             only the no-key route. States that the advisories do not say whether any flaw was exploited and do
             not say whether upgrading removes access already gained (e.g. a proxy_admin created through the
             chain). Suggests checking spend logs (api_base, call_type) and rotating secrets.
Locators:    "Versions and fixes"; "Exploitation and open questions"; "Update: Vero Security".
```

## Contradictions

- **Commission vs pr9m.** The commission describes pr9m as "one path that works without authentication, ending in code execution through a custom-code guardrail". The advisory says it is not a separate vulnerability. It is the no-credentials entry to w3rf step 1 (proxy_admin) only, and it was patched publicly on 28 Nov in 1.108.21/1.111.1. Code execution is w3rf step 2 and needs proxy_admin. An unauthenticated path to code execution follows from combining the two advisories on versions below 1.108.21 or 1.109.0–1.111.0. w3rf links them, but neither advisory states the combination as one path.
- **Commission vs list size.** The commission and the trade press treat this as a run of five advisories. The maintainer list has 27 dated 16–18 December: 22 on the 16th (patched in 1.108.32/1.112.8/1.113.6/1.114.0) and 5 on the 18th (patched in 1.108.33/1.112.9/1.113.7/1.114.1).
- **Who reported 6g5v.** The advisory credits only jakored1 as Reporter. Vero Security (Dor Benjamin) says it reported "the content-type parser differential" on 7 Oct. Nothing on either page links the handle to the person. They may be the same reporter or two independent ones. Attribute the report to the advisory's credit, and attribute Vero's account to Vero.
- **"Case-sensitive" Starlette.** Vero and the trade press say Starlette compares the header case-sensitively. The source is more specific. python-multipart lowercases a bare media type and keeps the case only when a parameter follows (`; boundary=x`), and Starlette then compares exactly. A mixed-case header with no parameter is parsed as a form and does not trigger the bug. The advisory says only "a form content type written in mixed case". The fix's tests include both "mixed-case-form-label-with-parameter" and "mixed-case-form-label-without-parameter" rows. This is from reading the source, not from running it.
- **Default exposure.** Vero says "No special configuration is needed". The advisory states no precondition beyond a valid key and an affected route. The rerank routes are mounted unconditionally in the pre-fix source. Neither source says whether the key's model must support rerank for the provider call to go out. Treat "default deployments exposed" as Vero's claim.
- **Scope of the fix vs the advisory.** The advisory describes only the mixed-case case. The fix commit also realigns UTF-16/UTF-32, BOM, non-UTF-8 and NaN-under-protobuf bodies, which its auth test checks for the same api_base refusal. The commit does not say whether those encodings were exploitable. They are the same class of disagreement between the two readers.
- **The bug class was known.** The pre-fix docstring of `_is_form_content_type()` warns that Starlette returns an empty form for non-canonical types without consuming the body, "leaving the auth-time pre-read and the handler's read seeing different payloads". The case-normalising check written to close that gap is the one that disagreed with python-multipart's case handling. When the docstring was written could not be traced (shallow history).
- **"Fixed" 1.114.0.** 1.114.0 patches the 16 Dec advisories and is inside the affected range of the 18 Dec ones (>=1.114.0,<1.114.1).

## Numbers

### Lead advisories

```text
Figure: GHSA-6g5v-v6mm-qqfv CVSS 3.1 9.9 Critical, AV:N/AC:L/PR:L/UI:N/S:C/C:H/I:H/A:H; CWE-436
Owner:  GHSA-6g5v-v6mm-qqfv advisory header
Scope:  litellm (pip) <1.108.33; >=1.109.0,<1.112.9; >=1.113.0,<1.113.7; >=1.114.0,<1.114.1.
        Patched 1.108.33, 1.112.9, 1.113.7, 1.114.1. Private images v1.108.23-lts-enterprise.1,
        v1.112.1-enterprise.1 or later.

Figure: GHSA-w3rf-r5cc-8jcg CVSS 3.1 8.8 High, AV:N/AC:L/PR:L/UI:N/S:U/C:H/I:H/A:H; CWE-502, CWE-943
Owner:  GHSA-w3rf-r5cc-8jcg advisory header
Scope:  same ranges and patched versions as 6g5v.

Figure: GHSA-pr9m-xfj5-j534 CVSS 3.1 9.8 Critical, AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H; CWE-288, CWE-943
Owner:  GHSA-pr9m-xfj5-j534 advisory header
Scope:  <1.108.21; >=1.109.0,<1.111.1. Patched 1.108.21, 1.111.1.

Figure: embargo "two weeks" before public fix
Owner:  6g5v and w3rf advisories ("Private registry" paragraph)
Scope:  ends 18 Dec 2026 publication. Start date not stated.

Figure: Vero report date 7 Oct 2026; BerriAI response 2 Nov 2026; publication 18 Dec 2026
Owner:  Vero Security post (its own timeline; not confirmed by BerriAI)
Scope:  6g5v only. 72 days from claimed report to advisory.
```

### All advisories published 16–18 December 2026 (all litellm on pip; none has a CVE)

Ranges for 16 Dec items: affected <1.108.32; >=1.109.0,<1.112.8; >=1.113.0rc1,<1.113.6; >=1.114.0.dev1,<1.114.0; patched 1.108.32, 1.112.8, 1.113.6, 1.114.0 (call this set A). 18 Dec items 6g5v, w3rf, 9wxp and p8hg use the 6g5v ranges (set B). pr9m has its own ranges.

| Date | ID | Sev | CVSS | Vector | CWE | Versions | One-line mechanism (advisory's) | Reporter |
|---|---|---|---|---|---|---|---|---|
| 18 Dec | GHSA-6g5v-v6mm-qqfv | Critical | 9.9 | AV:N/AC:L/PR:L/UI:N/S:C/C:H/I:H/A:H | 436 | B | Mixed-case form Content-Type: auth reads empty body, handler parses JSON; any virtual key redirects provider calls and reads env incl. master key | jakored1 |
| 18 Dec | GHSA-pr9m-xfj5-j534 | Critical | 9.8 | AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H | 288, 943 | <1.108.21; >=1.109.0,<1.111.1 | No-credentials route into w3rf step 1 (spend-log injection to proxy_admin); "not a separate vulnerability" | paulm-ant |
| 18 Dec | GHSA-w3rf-r5cc-8jcg | High | 8.8 | AV:N/AC:L/PR:L/UI:N/S:U/C:H/I:H/A:H | 502, 943 | B | Unchecked-type spend-log fields alter a DB query to create proxy_admin; custom_code guardrail escapes sandbox to run commands in container | paulm-ant |
| 18 Dec | GHSA-9wxp-g93x-vmcv | High | 8.2 | AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:L/A:H | 20, 306, 841 | B | Requests failing auth billed a body-supplied guardrail cost; forged spend can trip max_budget for all keys incl. master | shino-337, ongteckwu |
| 18 Dec | GHSA-p8hg-wgxh-3m7x | High | 7.5 | AV:N/AC:H/PR:N/UI:N/S:C/C:H/I:L/A:N | 200, 918 | B | OAuth token/registration URLs from an MCP server's discovery document used unchecked; SSRF to internal/metadata hosts | allenxdNZ |
| 16 Dec | GHSA-3j2q-w3f4-h3qp | High | 8.5 | AV:N/AC:L/PR:L/UI:N/S:C/C:H/I:L/A:N | 918 | A | /langfuse/* validated per-key/team Langfuse host but followed redirects to internal hosts | emerzon |
| 16 Dec | GHSA-xxg4-3v2c-w2vc | High | 8.5 | AV:N/AC:L/PR:L/UI:N/S:C/C:H/I:L/A:N | 918 | A | Body-supplied SAP service key (api_key as JSON) accepted for sap/* despite allow_client_side_credentials off; arbitrary-host requests | nguyennguyen0206 (Hasaki CyberSecurity) |
| 16 Dec | GHSA-f67f-9557-458c | High | 8.2 | AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:L/A:N | 863 | A | Pass-through `auth: "true"` read as protected at registration, unprotected at request time | immanuwell |
| 16 Dec | GHSA-4gmp-6c2c-jx7g | High | 8.1 | AV:N/AC:H/PR:N/UI:N/S:U/C:H/I:H/A:H | 306 | A | Stdio MCP server with true_passthrough skipped proxy auth; unauthenticated tool calls run as local processes | emerzon |
| 16 Dec | GHSA-jf5m-38r6-hv7v | High | 8.1 | AV:N/AC:L/PR:L/UI:N/S:U/C:H/I:H/A:N | 863 | A | /v1/responses naming a granted toolset plus another MCP server: only the toolset checked | emerzon |
| 16 Dec | GHSA-qrcj-4j5h-p4h3 | High | 8.0 | AV:N/AC:L/PR:L/UI:R/S:U/C:H/I:H/A:H | 201, 863 | A | Approved team guardrails resolved os.environ/ refs (master key to team callback); default_on ran on all teams' traffic | emerzon |
| 16 Dec | GHSA-4433-x472-8jp4 | High | 7.5 | AV:N/AC:H/PR:L/UI:N/S:U/C:H/I:H/A:H | none listed | A | user_id ownership check in /key/generate was an `assert`, removed under python -O | NitrogenT7 |
| 16 Dec | GHSA-4qv7-pqh5-76j2 | Moderate | 6.5 | AV:N/AC:L/PR:L/UI:N/S:U/C:H/I:N/A:N | 863 | A | OAuth2 Proxy sign-in: role not passed to endpoints; internal users read others' spend logs | hiroyuki117339 (Velcore Consulting) |
| 16 Dec | GHSA-c66c-rh2j-r8qc | Moderate | 5.9 | AV:N/AC:H/PR:H/UI:N/S:U/C:N/I:H/A:H | none listed | A | Org admins could delete global proxy admins via /user/delete | not stated |
| 16 Dec | GHSA-4m97-2326-7ghj | Moderate | 5.3 | AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N | 200, 284 | A | x-litellm-mcp-debug header returned upstream MCP URL before authorization | Ar-maan05 |
| 16 Dec | GHSA-cj9v-83wf-546w | Moderate | 4.8 | AV:N/AC:H/PR:N/UI:N/S:U/C:L/I:L/A:N | 613 | A | Onboarding invite expiry compared by date only; valid to end of UTC day | lullu57 |
| 16 Dec | GHSA-64mg-x7c3-hgj7 | Moderate | 4.3 | AV:N/AC:L/PR:L/UI:N/S:U/C:L/I:N/A:N | 212 | A | POST /model/new returned ciphertext of a team admin's chosen value | zx (Jace), manus-use |
| 16 Dec | GHSA-32cr-5g4j-jxgv | Moderate | 4.3 | AV:N/AC:L/PR:L/UI:N/S:U/C:L/I:N/A:N | none listed | A | /user/info returned team's encrypted logging-callback credentials to any member | Anonymous via TrendAI ZDI |
| 16 Dec | GHSA-jq5f-ffpw-xj7v | Moderate | 4.3 | AV:N/AC:L/PR:L/UI:N/S:U/C:N/I:L/A:N | 284 | A | Non-empty deprecated `config` field on a key skipped its model-list check | not stated |
| 16 Dec | GHSA-j6xq-gq5v-jr64 | Moderate | 4.3 | AV:N/AC:L/PR:L/UI:N/S:U/C:L/I:N/A:N | none listed | A | /models listed every model for a personal key without a model list | not stated |
| 16 Dec | GHSA-66f6-xwjj-2w44 | Moderate | 4.3 | AV:N/AC:L/PR:L/UI:N/S:U/C:N/I:L/A:N | 285, 639, 862, 863 | A | Custom auth with common checks didn't enforce key model list unless enable_post_custom_auth_checks | not stated |
| 16 Dec | GHSA-hhhc-pw35-9c3m | Moderate | 4.3 | AV:N/AC:L/PR:L/UI:N/S:U/C:N/I:L/A:N | none listed | A | Non-admins could set opted_out_global_guardrails to skip default-on guardrails | kkrlstrm |
| 16 Dec | GHSA-hpwv-qgxp-c4rw | Moderate | 4.3 | AV:N/AC:L/PR:L/UI:N/S:U/C:L/I:N/A:N | 863 | A | /v2/user/info showed a team admin all of a member's team IDs | lullu57 |
| 16 Dec | GHSA-9g9p-q4rr-2ch5 | Moderate | 4.2 | AV:N/AC:H/PR:L/UI:N/S:U/C:L/I:L/A:N | none listed | A | Exact response cache keyed on content, not caller; cross-team cache hits | davidbors-snyk |
| 16 Dec | GHSA-88j6-m55w-9whj | Low | 3.1 | AV:N/AC:H/PR:L/UI:N/S:U/C:N/I:L/A:N | 693 | A | Lakera guardrail ignored `flagged` verdict when category_thresholds set | not stated |
| 16 Dec | GHSA-3r6x-69x7-386g | Low | 3.1 | AV:N/AC:H/PR:L/UI:N/S:U/C:N/I:L/A:N | 863 | A | Project vector-store allowlists stored but never loaded at auth | lullu57 |
| 16 Dec | GHSA-grcm-25j3-jhgf | Low | 2.7 | AV:N/AC:L/PR:H/UI:N/S:U/C:L/I:N/A:N | 200, 863 | A | /audit not scoped by role or org; org admins read whole-proxy audit log | sondt99 (VinSOC Labs) |

Counts: 27 total; 16 Dec: 22 (7 High, 12 Moderate, 3 Low); 18 Dec: 5 (2 Critical, 3 High). Severity labels and scores come from each advisory header.

### Where the fixes landed (tag merge time, Pacific; PyPI upload UTC)

| Line | Patched version | Fixes | Tag merge commit | PyPI upload (UTC) | Body-parser fix commit |
|---|---|---|---|---|---|
| lts 1.108 | 1.108.21 | pr9m only | 230d42e3a, 2026-11-28 12:48 -0800 | 2026-11-28 22:09 | n/a (e2bb7d371) |
| stable 1.111 | 1.111.1 | pr9m only | 5da7b2353, 2026-11-28 14:46 -0800 | 2026-11-29 00:03 | n/a (fc6ca406d) |
| lts 1.108 | 1.108.32 | 16 Dec set | n/a | 2026-12-16 20:19 | n/a |
| stable 1.114 | 1.114.0 | 16 Dec set | n/a | 2026-12-16 19:31 | n/a |
| stable 1.112 | 1.112.8 | 16 Dec set | n/a | 2026-12-17 02:24 | n/a |
| stable 1.113 | 1.113.6 | 16 Dec set | n/a | 2026-12-17 04:32 | n/a |
| lts 1.108 | 1.108.33 | 6g5v, w3rf, 9wxp, p8hg | 669f44005, 2026-12-17 17:18 -0800 | 2026-12-18 02:44 | 871c1648f |
| stable 1.112 | 1.112.9 | same | 14fa57c7a, 2026-12-17 17:58 -0800 | 2026-12-18 03:44 | abb0a82ea |
| stable 1.113 | 1.113.7 | same | cb1a9cd55, 2026-12-17 17:52 -0800 | 2026-12-18 04:54 | dbb729cb4 |
| stable 1.114 | 1.114.1 | same | 8e455fa16, 2026-12-17 18:12 -0800 | 2026-12-18 05:01 | 2e0dc37fe |

```text
Figure: latest litellm on PyPI 1.114.2 (uploaded 2026-12-19 02:35 UTC)
Owner:  PyPI JSON for litellm
Scope:  as read on 20 Dec 2026.

Figure: pr9m public fix to advisory: 28 Nov to 18 Dec 2026, 20 days
Owner:  PyPI upload times (1.108.21) and advisory date
Scope:  fix commit message "stop writing spend-log rows for requests that fail authentication" was public
        throughout.

Figure: 58 published advisories in the repository's list, six pages
Owner:  advisory index pages 1–6
Scope:  all time to 20 Dec 2026.
```

Pinned library versions at v1.112.8 (uv.lock): starlette 1.3.1, python-multipart 0.0.32, fastapi 0.136.3.

## Limits

- No advisory says whether a default deployment is exposed to 6g5v. The rerank routes are mounted unconditionally in the pre-fix code. Whether the caller's model must be a rerank-capable deployment for the redirected call to go out is not established. "No special configuration is needed" is Vero's claim only.
- How 6g5v reads environment variables is not in the advisory. The `user_config` plus `os.environ/` mechanism comes from Vero, and LiteLLM's own blocklist and secret-reference check fit it. Attribute it to Vero, or say "the blocked fields include user_config, and the check also rejects os.environ/ references".
- The w3rf spend-log injection is not described field by field anywhere public. Which field, which query, and how a type confusion becomes a proxy_admin row are not established. The fix forces declared column types and JSON-text writes. Do not draw the query.
- The custom_code sandbox escape technique is not described. The fix diffs show live objects (including the key record) were handed to guardrail code. That this was the escape is our inference.
- No source states whether any of these was exploited in the wild. No source says whether upgrading removes a proxy_admin already created.
- The tie between jakored1 and Vero Security / Dor Benjamin is not established.
- The private-registry fix date (start of the "two-week embargo") is not stated anywhere.
- The python-multipart and Starlette behaviour was established by reading the pinned wheels' source. Running it was blocked in this session, so it is unexecuted. No exploit was run.
- GitHub's REST API for this repository was refused in this session. Advisory pages were read through WebFetch, which summarises and limits quotes to about 125 characters. Advisory quotes above are short excerpts from that tool, not copied from raw HTML. Confirm any long quote on the page before printing it.
- The LiteLLM `blob/v1.112.8/...` URLs are the standard GitHub paths for files I read with git at tag v1.112.8 (the tag exists on the remote). Only the commit page for abb0a82e and PR #59571 were opened in a browser-equivalent fetch.
- When the `_is_form_content_type` docstring and lowercase normalisation were introduced could not be traced. History was fetched only about 20 commits deep on that file.

## Source assets

```text
Asset: Code listing from commit abb0a82e, tests/unit/proxy/auth/test_user_api_key_auth.py, the three
       pytest.param rows ("Multipart/Form-data; boundary=x" ... id="mixed-case-form-label", utf-16-json,
       nan-json-under-x-protobuf) and the request path "/v1/rerank".
Shows: the exact triggering header and body the maintainers test against, and that the class is wider than case.
Crop:  keep the content_type strings, the body bytes with "api_base", the ids and the expected error string;
       omit fixture boilerplate.

Asset: Pre-fix source excerpts as a two-column code listing: http_parsing_utils.py lines 105–120 (lowercasing
       helper and its docstring) beside python-multipart multipart.py lines 201–202 and 221 (lowercase only
       without ";"), plus Starlette requests.py lines 282, 296, 310.
Shows: the two readings of one header line by line; the basis for the two-path diagram.
Crop:  keep `.lower()` in LiteLLM's helper, the `if ";" not in value` branch, and `self._form = FormData()`.

Asset: Pre-fix rerank handler, endpoints.py line 70–71 (`body = await request.body()`;
       `data = meteorjson.loads(body) | data`).
Shows: the handler's reading ignores Content-Type.
Crop:  those two lines with the /rerank decorators.

Asset: Advisory header blocks (Affected versions / Patched versions / CVSS vector) on 6g5v, w3rf, pr9m.
Shows: the version table and the different pr9m ranges.
Crop:  the versions and severity panels; no reporter avatars needed.

Asset: Vero Security post, "Content-Type desync diagram" and the terminal screenshots (rejected api_base
       request with 401 "api_base is not allowed in request body"; mixed-case request succeeding; listener
       receiving provider key; listener receiving LITELLM_MASTER_KEY and DATABASE_URL).
Shows: the differential and its payoff in one picture, from the claimed reporter's lab.
Crop:  third-party images; if used, attribute to Vero Security and keep secrets as redacted in the original.
       Prefer drawing our own two-path diagram from the code above.

Asset: PyPI release history for litellm (upload times above).
Shows: the 28 Nov pr9m fix and the 16 Dec / 18 Dec patch waves.
Crop:  None needed; render as a table or timeline from the Numbers section.

Assets not found: the w3rf/pr9m advisories carry no diagrams. LiteLLM's private-registry post has no relevant figure.
```

## Discarded

```text
https://phoenix.security/litellm-proxy-takeover-ghsa-6g5v-v6mm-qqfv-master-key-theft/: search result only, vendor blog repeating the advisory; adds nothing firsthand.
https://brandefense.io/security-news/litellm-proxy-december-2026-advisories-patch-alert/: search result only, patch-alert aggregator.
https://dev.to/dohyeontech/one-capital-letter-emptied-the-checkpoint-...: search result only, unaffiliated blog retelling; its headline frame overlaps ours.
https://cryptobriefing.com/litellm-critical-proxy-flaws-admin-takeover/, https://sqmagazine.co.uk/litellm-patches-five-flaws-admin-control/, https://particle.news/..., https://wpnews.pro/..., https://hol.org/guard/security/campaigns/litellm-proxy-key-theft: search results only, derivative coverage of the five 18 Dec advisories.
https://github.com/conn3xorg/conn3x/issues/2215: downstream dependabot-style issue; no information.
GitHub REST api.github.com/repos/BerriAI/litellm/security-advisories: refused in this session (403, repository not attached); used the HTML pages via WebFetch instead.
api.osv.dev/v1/vulns/GHSA-6g5v-v6mm-qqfv: "Vulnerability not found" (not yet mirrored).
Earlier LiteLLM advisories on pages 3–6 (e.g. GHSA-3cv6-jpf6-8222, GHSA-m8fp-3f3g-j5p7, GHSA-w4c7-34wj-hqm8): outside 16–18 Dec. GHSA-3cv6 ("Authenticated SSRF and provider-credential exfiltration via unvalidated request-body routing parameters", 26 Aug) and GHSA-m8fp ("client-side api_base") show the api_base blocklist exists because of earlier exfiltration bugs; titles only, bodies not read.
```
