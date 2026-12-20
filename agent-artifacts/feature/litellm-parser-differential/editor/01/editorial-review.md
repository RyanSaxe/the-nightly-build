# Editorial review: feature/litellm-parser-differential (editor/01)

## Correct

Thesis, from the draft alone: for one spelling of Content-Type, LiteLLM's proxy ran its key checks against a body it had read as empty and then acted on the same bytes parsed as JSON, and the advisory says any virtual key could use that to reach the proxy's environment and master key. Under it:

1. The trigger needs a parameter. LiteLLM's helper lowercases and calls the form parser, python-multipart returns the type as written once a ";" is present, and Starlette's exact comparison misses and leaves the body unread. A bare mixed-case type does not trigger it.
2. The pre-fix docstring on `_is_form_content_type()` already described this split for an older trigger, and the function's own lowercasing reopened it.
3. A second route exists through w3rf (spend-log injection to proxy_admin, then a custom_code sandbox escape), with pr9m as the no-key form of its first step only.
4. Every 16 December fix release is one patch short of the 18 December fixes, and 1.109 to 1.111 have no fixed release for either batch.

How each held:

- Claim 1. I fetched http_parsing_utils.py at v1.112.8 from raw.githubusercontent.com, plus python-multipart 0.0.32 and Starlette 1.3.1 at their tags. I also downloaded both wheels from PyPI and diffed them against the tag files, which are byte-identical. `parse_options_header` lowercases only on the no-";" branch (line 202), and `_get_form` compares exact bytes at 282 and 296 and returns an empty `FormData()` at 310. Rerank reads `request.body()` and calls `meteorjson.loads` at line 71. Claim 1 holds. I changed one phrase. Without a boundary, a bare Multipart/Form-Data goes to the form parser and LiteLLM's `_read_form_data` turns the failure into a 400, so "is parsed as a form" became "goes to the form parser".
- Claim 2. The docstring quotations match the v1.112.8 file at lines 113–118 word for word, apart from the code backticks.
- Claim 3. I opened the w3rf and pr9m advisories through WebFetch. Fig. 2's boxes match: the precondition "a database and spend or error logging left at the default", step 2 exposing the master key, salt key, database URL and provider credentials, and pr9m's ranges. The pr9m quotation "This advisory is not a separate vulnerability." is on the page. Fig. 2 draws pr9m inside the w3rf start box with arrows on to step 2, so I rewrote the caption to say pr9m is the no-key form of step 1 only. That keeps the figure from reading as one stated no-key path to code execution.
- Claim 4. The 6g5v ranges on the live advisory match the table. PyPI upload times match the record. One break: the draft said a proxy "upgraded on the 16th or 17th" is still exposed, but 1.108.33 was uploaded at 02:44 UTC on 18 December, which is the evening of the 17th in Pacific time. It now says "upgraded to any 16 December release". "Run unbroken from 1.109.0 to 1.112.9" became "to below 1.112.9", which is the advisory's bound. "Still has to move" now says what the reader needs: an 18 December release.

Quotations. The brief asked me to check the three short advisory quotations against the live pages. GitHub's web pages return 403 to curl here, but WebFetch reached all three advisories and the index. "Only routes that read the body again in the handler were affected." and "This advisory is not a separate vulnerability." are on the pages. "Even one limited to a single model" is not: the 6g5v page reads "A caller with any valid virtual key, including a key limited to a single model". That came from the researcher's paraphrase. It was printed as a quotation in the opening paragraph, so I removed the quotation marks and paraphrased it as "any valid virtual key, including one limited to a single model". Fig. 2's box keeps "even one limited to a single model" as unquoted paraphrase. The record should carry the advisory's real wording. WebFetch passes text through a summarising model, so the two quotations I kept are confirmed by that tool and not by raw HTML.

Vero. The post says "we reported", not that Benjamin did, and the value went to "a server the researchers control", not "his listener". I rewrote both to match the page. I added one sentence from LiteLLM's v1.112.8 auth_utils.py: user_config is third on the same blocklist, after api_base and base_url. That ties Vero's environment read to the same skipped check without claiming the advisory says so. The researcher's Limits section allows this framing.

Hrefs. Sources 4 and 5 pointed at PyPI project pages, which do not show the cited lines. Both now point at the tag source on the repositories that PyPI lists as each project's Source (Kludex/python-multipart, Kludex/starlette), anchored to the cited lines. Those files are identical to the wheels the researcher read, so what each citation is cited for has not changed. The locators now say so. The LiteLLM blob paths for http_parsing_utils.py, rerank endpoints.py and auth_utils.py at v1.112.8 resolve through raw.githubusercontent.com and match their locators. The commit page for abb0a82e matches the title, the test rows and /v1/rerank, and it changed the rerank and pass-through files.

`data-nb-kind`. Twelve are primary: maintainer advisories, commits, maintainer source, library source and the PyPI release record. Vero is secondary, with a note scoping it as primary only for its own timeline and lab demonstration. That is right, and the piece claims no independent corroboration it lacks.

The headline, dek and subheads match their owning documents.

## Reads well

- Cut and rewritten: "This is a parser differential: one request, two code paths, two readings of its body." This came from the briefing. It is the commission's wording clause for clause, and the three-part rhythm was all it added. The term is now defined from the article's own nouns: two parsers read the same bytes, and when they disagree the checks inspect one body while the handler acts on another.
- Cut: "The handler never consults the header." It repeats Fig. 1's first box.
- Moved: "The field the check missed, api_base, is the first entry on its blocklist." It said little in section 2 and now carries a point in the Vero paragraph, where user_config's place on the same list matters.
- Cut: "The pre-fix source had described this failure, for an older trigger, substring matching on 'form'." The sentence was awkward, and its content is now carried by the docstring quotation that follows.
- Merged: the second-person "promise" sentence is now one clause, "The function's own lowercasing breaks that promise once a parameter follows".
- "At sign-in" became "at authentication". The article used "authentication" everywhere else, and "sign-in" is only the commit title's word.
- "No public source names the injected field" was a broader claim than anyone checked. It now says what the cited documents do not say: "The advisories do not name the injected field…"
- The reader who arrived from a link met "LiteLLM's proxy" before learning what it is. The gateway sentence now comes second.
- Recent-record check: the headline is a short two-verb clause with no number. The dek is not the institution, figure and which/after mould. No heading opens on a number or a quoted phrase. The opener states the finding, not the attacker's path. The closer ends on a configuration fact, not a settling test. Nothing repeats the last five features.
- I lifted nothing toward the exemplars' wording. The draft already runs at the voice guide's register: dry, with exact names and limits stated in the sentence that has them.

## The experience

The page leads with the request, then two stacked flow panels that sit side by side on a desktop, then the route diagram, then the version table. I looked at all three at 390 px and 1280 px in light and dark. Labels clear their boxes, arrows reach their targets, and nothing scrolls the page sideways (scrollWidth equals the viewport in all four runs). On a phone the Content-Type line in the request listing scrolls inside its code block, which is acceptable for a literal header. No component needed adding or cutting. The one change in weight is operational. The closing section gave only 6g5v's workaround under "for a proxy that cannot upgrade", which left w3rf open for anyone who followed it. It now adds w3rf's workaround: turn off spend and error logs and do not enable custom_code.

What the piece gives beyond its sources: it narrows the advisory's "mixed case" to mixed case followed by a parameter by reading three codebases together, shows that the check written to prevent this split is the one that produced it, and works out from the advisory ranges that every 16 December release, including 1.114.0, is still exposed to the 18 December pair, with no fixed release at all on 1.109 to 1.111. That matches the writer's original-work sentence. The headline, "checked an empty body and obeyed the real one", is defended by Fig. 1.

## Edits

- Opening paragraph: the gateway definition moved to the second sentence. "Even one limited to a single model" was unquoted and paraphrased to match the live advisory. The 46-word impact sentence was tightened.
- Second orientation paragraph: the commission-derived definition was replaced, and "two" became "two such handlers".
- Section 2 prose: cut "The handler never consults the header" and moved the api_base blocklist sentence out. The python-multipart and Starlette sentences became one. "Is parsed as a form" became "goes to the form parser".
- Docstring paragraph: the opening was recast, "sign-in" became "authentication", and "the same way" was dropped from the encodings sentence.
- Fig. 1 caption trimmed. Fig. 2 caption now says pr9m is the no-key form of step 1 only, and the semicolon was removed.
- Vero paragraph: changed to "we reported" and "a server Vero controlled", the 45-word sentence was split, the user_config blocklist sentence was added (cites auth_utils.py), and "the two" became "that handle to Vero".
- pr9m paragraph: added what pr9m covers, with the pr9m citation, and narrowed "no public source" to "the advisories".
- Version paragraph: "upgraded on the 16th or 17th" became "upgraded to any 16 December release". "To 1.112.9" became "to below 1.112.9". "Still has to move" became "still needs an 18 December release".
- Workaround paragraph: added w3rf's workaround (cites the w3rf advisory), and "the fix" became "the 6g5v fix".
- Sources 4 and 5: hrefs moved from PyPI project pages to line-anchored tag source on GitHub, and locators updated.
- Sources renumbered in order of first appearance after the blocklist citation moved. auth_utils.py is now 10, w3rf 7, pr9m 8 and Vero 9.
- Ran `nb stamp`: 1,192 words, 13 sources, 5 minutes. Proof: BLOCK 0, WARN 0, PUBLISHABLE.

## Decision

approve. The argument holds against the code and the live advisories, and every break was fixable by editing from the record and the opened sources.
