# researcher brief: feature/trainium3sr-decode-split (01)

Inputs:
- /home/user/the-nightly-build/.nb-work/feature/trainium3sr-decode-split/agent-artifacts/feature/trainium3sr-decode-split/editorial-direction.md — the standing directions
- /home/user/the-nightly-build/.nb-work/feature/trainium3sr-decode-split/agent-artifacts/feature/trainium3sr-decode-split/commission.md — topic, the finding to test, visuals and boundaries
Output: /home/user/the-nightly-build/.nb-work/feature/trainium3sr-decode-split/agent-artifacts/feature/trainium3sr-decode-split/researcher/01/evidence.md

Work from these inputs. Do not tour the repository, the Git history or the archive for background. Where something you need is missing, ask me.

A scout already located: https://www.aboutamazon.com/news/aws/aws-trainium3sr-ai-inference-chip (1 Dec 2026); https://www.aboutamazon.com/news/aws/aws-re-invent-2026-ai-news-updates; https://newsletter.semianalysis.com/p/the-everything-store-now-sells-annapurna (analyst estimates of Trn3SR SRAM/bandwidth/rack); https://developer.nvidia.com/blog/?p=114202 (LP30/LPX, March 2026); https://www.cerebras.ai/blog/cerebras-is-coming-to-aws (March 2026). Reopen and verify each; resolve the Nvidia URL to its canonical page. Add DistServe (OSDI 2024), Splitwise (ISCA 2024) and MegaScale-Infer (2025) with locators for the prefill/decode and attention/FFN reasoning, and Cerebras CS-3 SRAM/bandwidth from Cerebras's own spec. Record Ergo's parameter count/active parameters and precision if AWS published them, since the bytes-per-token arithmetic needs them; if not, record that as a limit. Look for anything that contradicts the bandwidth-bound framing (e.g. large-batch decode, speculative decoding).
