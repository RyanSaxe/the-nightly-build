# Draft handoff: feature/litellm-parser-differential (writer 01)

## Original work

The article reads the pre-fix LiteLLM helper, python-multipart's header parser and Starlette's form check side by side. That narrows the advisory's "a form content type written in mixed case" to mixed case followed by a parameter, and shows that the lowercasing written to stop exactly this split, as its own docstring describes, is what produced it. It also works out from the advisory ranges that every release fixing the 16 December batch is one patch short of the 18 December fixes, with no fixed release at all on 1.109 to 1.111.

## Proof

`nb check ... --series feature --repo /home/user/the-nightly-build` with links checked: BLOCK 0, WARN 0. 1,173 words, 13 sources, 4 sections (orientation plus 3 flex).

I looked at both SVG figures and the version table in nb preview, at 390 px and 1280 px, in light and dark. There is no page-level horizontal scroll. The request listing's Content-Type line scrolls inside its code block on a phone. I left that because the header string has to stay unbroken.

## Choices the editor should know

- Advisory pages could not be fetched from this session (the GitHub proxy refused them). The only advisory quotations are three short excerpts from the evidence record: "even one limited to a single model", "Only routes that read the body again in the handler were affected." and "This advisory is not a separate vulnerability." The rest is paraphrased with attribution. The two docstring quotations were checked against the researcher's saved copy of http_parsing_utils.py at v1.112.8.
- The request listing is labelled illustrative. Its header, body and path are the fix commit's test values, and the layout is mine.
- Fig. 2 puts pr9m inside the w3rf start box ("no key, on older lines"). It does not draw a separate no-key path to code execution, per the commission.
- The private-registry embargo and disclosure-policy paragraph was cut for length, and its source went with it.
- The Vero claim that "no special configuration is needed" and the open question of whether the key's model has to be a rerank model are both left out, not stated either way.

## Open questions

None blocking.
