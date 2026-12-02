# Commission: daily-brief/2026-12-02

Run date: Wednesday 2026-12-02 (scheduled, `nb duty`, rolling slug = UTC date).
Template: brief. Six items in the series prompt's order: Word of the Day, three
news, two technology. Words 300 to 700 (strict). At least six sources.

## Selection

The orchestrator delegates item selection to researcher/01 under these rules and
approves the slate before the writer is briefed.

- News window: events of 30 November to 2 December 2026, or a change in that
  window on a running story. Rank by consequence, not attention. Favor the United
  States; a New York-region or international story takes a slot only when it
  outranks a national one.
- Do not repeat a story from the 29 November to 1 December briefs unless something
  material changed in the window, and then report only the change. Those briefs
  covered: Iran's use of Starlink (Post report); EPA water samples at the Iowa
  Army Ammunition Plant; Taiwan's nuclear referendum; Google Workspace MCP
  enforcement; Michael Nielsen's textbook; DR Congo Ebola deaths past 6,000;
  Spain's 29 November election; the Cryptography Incident Review Group; Floodgates
  speculative decoding; Judge Mattivi's 30 November stay of Nidal Hasan's
  3 December execution and the Justice Department's appeal; Trump's remark to
  Axios on an Israeli strike on Iran; Sara Brenner as acting FDA commissioner;
  Anthropic's capabilities-research hold and pretraining delay; the Canadian
  government's 30 November statement. An appeals ruling on the Hasan stay is a
  candidate only as the change.
- Technology: two recent developments (release, capability, research result).
  Do not pick a topic of the last fortnight's features (Anthropic lattice
  attack on ML-KEM, LLM novelty reporting, MLPerf GRPO, Microsoft 365 outage
  report, Epoch inference index, ToolTurns, Glasswing ledger, QuePaxa, FeMoco).
  Today's feature topic is pending; the orchestrator will flag a collision at
  slate approval.
- Word of the Day: a word with a documented story, ideally a coinage with a known
  inventor. Already used, do not repeat: ambigram, boojum, concordat, mandamus,
  apodictic, palimpsest, quiddity, quagmire, robot, eggcorn, bafflegab, nocebo,
  agnotology, psephology, sphexish, ecdysiast, mumpsimus, ultracrepidarian,
  eucatastrophe, agathokakological, phatic, scofflaw, zenzizenzizenzic, waldo,
  apophenia, frumious, grue, sprezzatura, snowclone, soliton, grawlix, aphantasia,
  dord, smellfungus, panjandrum, bovarism, vulcan, and the word-of-the-day
  series' anosognosia, boondoggle, bowdlerize, boycott, byzantine,
  defenestration, galvanize, gerrymander, hysteresis, kayfabe, laconic,
  limerence, luddite, maverick, mondegreen, ostracize, petrichor, procrustean,
  quisling, serendipity, shibboleth, silhouette, solastalgia, spandrel, umwelt,
  zugzwang. The researcher checks a candidate with
  `nb history <word>` before proposing it.

## Recent patterns to break

The last five lead headlines: a court halting an action ("A federal judge halts
..."), a count passing a threshold ("More than 6,000 people have died ..."), a
reported claim ending ", The Washington Post reports", a regulator action, a
proposal. Do not lead with another court-halts or threshold-count headline, and
do not end the headline on a ", X reports" tag. Recent deks name the judge or
official and their reasoning; vary that. Word-of-the-day items lately tell the
story through the inventor's own note quoted at length; tell this one plainly and
quote at most a phrase. Recurring phrasing to avoid as item closers: "No ruling
had been reported", "No replication has turned up", "a claim X has not
confirmed".

## Production

Policy (balanced, not required except editor): writing-coach capable/low,
researcher capable/high, writer capable/medium, editor inherit/high (required).
Actual model and effort recorded per role below.
- writing-coach/01: sonnet (capable), low
- researcher/01: sonnet (capable), high

## Slate decisions (after researcher/01)

- Approved: Word podsnappery (Dickens, Our Mutual Friend, book 1 ch. XI; the text
  is the owner). News, in this order: (1) the House's 249-176 passage of the
  Bipartisan American Affordability and Jobs Act on 1 December, sending the
  permitting bill to the President (a material change since the 20 November brief
  mentioned permitting); (2) the cause of the 13 November FAA ground stop, as a
  change on a running story (14 and 16 November briefs): L3Harris's 30 November
  statement and Administrator Bedford's 1 December testimony, each attributed to
  its owner; the router detail only as L3Harris states it; (3) Senate Democrats
  re-electing Schumer as leader over Van Hollen on 1 December, the 38-12 tally
  attributed to AP's sources. Tech: Astral's ty 1.0 (1 December, Astral's post);
  AT Protocol Spaces public beta (1 December, atproto.com post).
- Lead with the permitting bill unless a fresher 2 December development outranks
  it at writing time; the writer may swap one news item only for an item from 2
  December of clearly greater consequence, recording why in the handoff.
- Quotations: print one only where the writer or editor has read it verbatim on
  the live page; the researcher's "as returned" quotes came through a summarizing
  fetch and are paraphrase until confirmed.
- writer/01: sonnet (capable), medium
- editor/01: inherit, high
- editor/01 decision: approve after direct edits; orchestrator re-ran stamp and check.
