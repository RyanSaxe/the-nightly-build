# Evidence record: daily-brief/2026-12-03 (researcher 01)

Checked 3 December 2026, 06:20 UTC. The record supports a full slate: a word with a traceable coinage, five national news candidates with opened primaries (the House roll call, the engrossed bill text, a Berkshire release, the Supreme Court transcript, the Army announcement, an SEC exhibit, a USDA release), and two technology developments with opened primaries (an Anthropic repository README and an OpenAI preprint). It is thinnest in three places. First, two stories were still moving at the time of checking: Nidal Hasan's execution (set for Saturday 5 December, with an emergency Supreme Court application pending) and Jensen Huang's public Senate hearing (10:00 a.m. ET Thursday 3 December). The writer must recheck both before drafting. Second, the NSA press release, advisory and joint statement answered every request with a 403, so the technology item built on them rests on quoted secondary reporting and one cryptographer's reading. Third, the Tenth Circuit order in the Hasan case was never opened. Several pages were read through a fetch tool that returns a model-written summary, not the page text. Each source's Locators line says which kind of read it was. Reopen a summary-read source before quoting from it.

## Ranked candidates

Chosen for what happened, not volume of attention, per the series prompt. The six recommended items are first in each group.

**Word of the Day (recommended): thagomizer.** Spares: mugwump, bikeshedding. `nb history` found no earlier run of any of the three in any series. It did find that ultracrepidarian, petrichor, mondegreen, eucatastrophe, serendipity and defenestration have run, so they are out.

**News, ranked by importance**
1. Hasan's execution is back on for 5 December after the Tenth Circuit reversed the stay (running story; the 1 December brief ran the stay). Volatile: recheck.
2. Congress sends the Epstein Files Transparency Act II to the President (House 419 to 4 on 1 December, Senate unanimous on 2 December). Stable.
3. Huang's closed-door House interview (1 December), the Nvidia general counsel's contradicting interview (2 December), and the public Senate hearing (3 December). Volatile: recheck.
4. Spare: the Supreme Court hears the AR-15 ban cases (2 December). No decision; the ruling is expected by summer.
5. Spare: Warren Buffett dies at 96 (1 December). Strong primary.
6. Spare: Major League Baseball locks out its players (2 December).
7. Spare: USDA and HHS propose school-meal rules and a draft definition of ultra-processed food (2 December).
8. Weakest: Trump says the US does not need an Iran agreement (1 December). Not new in kind, see Contradictions.

**Technology, ranked**
1. NSA, ONCD and CISA tell national security system owners to accelerate the move to post-quantum cryptography, citing disclosures from "frontier" AI companies (2 December). Caution: the paper-level story behind it already ran as the 1 December Feature `feature/anthropic-lattice-algorithms`. The new development is the government response, not the lattice result. Do not retell the attack.
2. OpenAI's preprint proving the matching lower bound, so the matrix multiplication exponent is 9/4 for formal arithmetic circuits (dated 24 November, one day before the window). Self-published, no peer review found.
3. Spare: Amazon Ergo open-weights model (1 December).
4. Spare: Nvidia Kyber Galaxy orbital system with SpaceX (1 to 2 December). A plan for a 2027 launch.
5. Spare: Google's "Cogentic" paper set, including factoring and discrete-log claims (6 papers dated 25 November, 2 more on 2 December). Titles only; no authorship, review or verification statement.

Gaia Data Release 4 is excluded by the orchestrator's instruction (today's Feature) and was not researched.

## Sources

### Word of the Day

URL:         https://palaeo-electronica.org/2011_2/255/255.pdf
Kind:        primary for the word's scientific use. Heinrich Mallison, Museum für Naturkunde Berlin, in a peer-reviewed journal, uses the word. It does not own the coinage claim.
Establishes: "Thagomizer" is in the technical literature, in quotation marks, as of 2011. The paper does not mention Gary Larson or the origin.
Paraphrase:  The abstract says stegosaurs "probably used their spiked tails as 'thagomizers' for defense." A figure caption calls an Allosaurus vertebra "thagomized."
Locators:    Palaeontologia Electronica 14.2.10A (July 2011), Mallison, "Defense capabilities of Kentrosaurus aethiopicus Hennig, 1915". Abstract, line 14 of the extracted text; figure caption near line 1120. Read directly (PDF text).
Quote:       "thagomizers" (the scare quotes are the evidence that it was still informal)

URL:         https://en.wikipedia.org/wiki/Thagomizer
Kind:        secondary. A tertiary compilation. Nothing in it is firsthand.
Establishes: Only that the following is the standard account. It is the sole source I found for the strip's caption and for Carpenter's first scientific use.
Paraphrase:  Gary Larson coined the word in a 1982 The Far Side strip. The caption is "Now, this end is called the thagomizer...after the late Thag Simmons." Kenneth Carpenter, then of the Denver Museum of Nature and Science, first used it scientifically in 1993, describing a fossil at the Society of Vertebrate Paleontology annual meeting. Transcribed /ˈθæɡəmaɪzər/. Later uses: the Smithsonian, Dinosaur National Monument, The Complete Dinosaur (Galton 1999, p. 302), BBC Planet Dinosaur.
Locators:    "Origin," "Scientific adoption," "Pronunciation." Read via fetch summary.
Quote:       "Now, this end is called the thagomizer...after the late Thag Simmons." (as quoted there; the strip itself was not opened)

URL:         https://www.smithsonianmag.com/legacy_blog/watch-out-for-that-thagomizer/
Kind:        secondary. Riley Black, Science Correspondent, Smithsonian.com, 30 March 2011.
Establishes: Describes the cartoon (a caveman points to a slide of a Stegosaurus tail and names it for "the late Thag Simmons") and says paleontologists "couldn't help but informally use it." It gives no date, no caption text and no first scientific user.
Paraphrase:  Independent of Wikipedia on the cartoon's content, silent on the rest.
Locators:    Article body. Read via fetch summary.

URL:         https://bikeshed.com/
Kind:        primary for the 1999 email and its date, secondary for the history of the term. It points to Poul-Henning Kamp's own write-up (phk.freebsd.dk/sagas/bikeshed), which I did not open.
Establishes: Kamp's FreeBSD mailing-list email is dated Saturday 2 October 1999, subject "A bike shed (any colour will do) on greener grass...". It credits C. Northcote Parkinson's Parkinson's Law for the example of a board that approves an expensive power plant with little debate and argues at length over a bike shed.
Paraphrase:  The page dates the book to "the early 1960'ies"; Parkinson's Law as a book is generally dated 1958, so do not take a date from this page. Not enough to say Kamp coined "bikeshedding"; he applied Parkinson's example.
Locators:    Page body. Read via fetch summary. The word is a spare only because the coinage claim is not established.

Mugwump: search results only (Etymonline, Britannica, Encyclopedia.com, Wikipedia). I did not open any of them. They agree on an Algonquian (Natick) word for a "great man" that John Eliot used in his Bible translation (dated 1661 to 1663 depending on source) and on Charles A. Dana's New York Sun reviving it in 1884 for Republicans who would not back James G. Blaine. They say the link from Eliot to Dana is inferred, not documented. Treat it as unverified until someone opens the Sun and a dictionary.

### News: Hasan execution

URL:         https://www.army.mil/article/295989/army_sets_execution_date_for_convicted_murderer_nidal_hasan
Kind:        primary. U.S. Army Public Affairs, 7 October 2026.
Establishes: The original order. Acting Secretary of the Army Adam Telle signed it on 6 October 2026. It orders execution by firing squad at Fort Hood, Texas, at 1 p.m. CST on 3 December 2026. President Trump approved the sentence on 2 October 2026 after the appellate process.
Paraphrase:  The page has no update for the new date.
Locators:    Announcement text. Read via fetch summary.

URL:         https://www.cbsnews.com/news/fort-hood-shooter-nidal-hasan-execution-firing-squad-appeals-court/
Kind:        secondary. CBS News, evening of 2 December. It quotes Telle's social media post and the Tenth Circuit order but is not either.
Establishes: A three-judge Tenth Circuit panel cleared the way "for now." The Army then moved the execution to Saturday 5 December at 1 p.m. CT (2 p.m. ET). Hasan's lawyers filed an emergency application at the Supreme Court late Wednesday.
Paraphrase:  The panel wrote that Hasan "has not made a strong showing that he is likely to succeed on the merits of his two intended claims." It called his argument that a military judge should have let him argue that his acts threatened the Taliban "patently frivolous." It said the orders approving and scheduling the execution "were facially neutral and do not reflect unconstitutional animus." Attorney General Todd Blanche said the district court "abused its discretion when it stayed a righteous execution." If carried out it would be the first military execution since 1961. Telle's post, as quoted: execution "will now take place at Fort Hood, Texas on Saturday, December 5th 2026 at 1 p.m. CT," "due to court proceedings and to allow for survivor and family witness travel."
Locators:    Paragraphs 1 to 9. Read directly (page text).
Quote:       "patently frivolous" (the Tenth Circuit's own words; reopen the order to confirm before use)

URL:         https://www.pbs.org/newshour/nation/fort-hood-gunman-nidal-hasans-execution-by-firing-squad-can-proceed-us-appeals-court-rules
Kind:        secondary. Associated Press story by Jeffrey Collins, carried by PBS News, 2 December 2026, 6:03 p.m. ET.
Establishes: The Tenth Circuit, in Denver, reversed "U.S. District Judge Tony Mattivi's" Monday order, three days before the scheduled execution. This copy predates the Army's new date and says it was unclear whether the military could still act by Thursday.
Paraphrase:  The panel said "The government's interest in implementing Hasan's sentence is magnified by the heinous nature of his crimes" and that unduly delaying would undercut the death penalty's retributive and deterrent aims. Mattivi had written "We are a nation of laws." AP says it would be the first U.S. military execution since 1961 and the first by firing squad since World War II. Hasan killed 13 and injured "about 30."
Locators:    Whole story. Read via fetch summary.

Not opened: the Tenth Circuit order, the Supreme Court application and docket, Telle's post. The Hasan district docket (Hasan v. Sergent, No. 5:26-cv-03460, D. Kan., per a CourtListener search result) returned 403.

### News: Epstein Files Transparency Act II

URL:         https://clerk.house.gov/evs/2026/roll333.xml (human page: https://clerk.house.gov/Votes/2026333)
Kind:        primary. Office of the Clerk, U.S. House of Representatives.
Establishes: The House vote.
Paraphrase:  Roll call 333, 1 December 2026, 6:00 p.m. ET. Legis-num "H R 185." Question: "On Motion to Suspend the Rules and Pass, as Amended" (2/3 yea-and-nay). Result: Passed. Yeas 419, nays 4, not voting 10. Republicans 208 to 4 (6 not voting), Democrats 210 to 0 (4 not voting), the one Independent yea. The four nays, all Republicans: Higgins (LA), McClintock (CA), Rutherford (FL), Sessions (TX).
Locators:    vote-metadata and recorded-vote elements. Read directly (XML).

URL:         https://www.govinfo.gov/content/pkg/BILLS-119hr185eh/html/BILLS-119hr185eh.htm
Kind:        primary. Government Publishing Office, H.R. 185 as engrossed in the House.
Establishes: What passed. The vehicle is H.R. 185 (introduced 3 January 2025 by Mr. McGovern as "To advance responsible policies") amended to carry the Epstein Files Transparency Act II. "Passed the House of Representatives December 1, 2026."
Paraphrase:  Section 2 adds a new section 4 to the Epstein Files Transparency Act (Public Law 119-38). (a) A state attorney general, district attorney or other authorized state officer may sue the Attorney General of the United States for unlawful withholding or redaction, as may a victim, in D.D.C. or the relevant district court, with expedited handling. (b) A victim may demand unredacted records about the victim or the victim's family, including FD-302 files. (c) State officers receive unredacted records for investigations. (d) Classified records are available to them under court-approved procedures. (e) Any Member of Congress may demand unredacted access within 7 calendar days and a remedy or written justification within 30 days, with a right to sue. (f) DOJ and FBI personnel who conceal, destroy, falsify or misrepresent covered records face prosecution under 18 U.S.C. 1001, 1505, 1519 and 2071, with the mens rea those statutes require. Section 2(b) of the original Act is amended so the Attorney General "may not invoke any common law privilege, including the deliberative process privilege, attorney-client privilege, attorney work-product privilege, or law enforcement privilege." Section 2(c)(1) of the original Act is amended by striking subparagraph (E), the withholding for properly classified national-defense or foreign-policy information, and "All redactions" becomes "Each redaction" in the written-justification requirement.
Locators:    Sec. 2(a) new Sec. 4(a) to (g); Sec. 2(b) to (d). Read directly (page text), and diffed against the introduced H.R. 9694 text. The two differ only in the caption, the Touhy-regulation citation formatting, and one added phrase in new Sec. 4(a)(5) ("or any person").

URL:         https://www.govinfo.gov/content/pkg/PLAW-119publ38/html/PLAW-119publ38.htm
Kind:        primary. Public Law 119-38, the original Epstein Files Transparency Act, H.R. 4405, noted "Nov. 19, 2025."
Establishes: The baseline the new bill amends. Sec. 2(a): the Attorney General must publish all unclassified Epstein-related records within 30 days. Sec. 2(c)(1)(E) is the classified-information withholding the new bill would strike.
Locators:    Secs. 2(a) to (c). Read directly.

URL:         https://www.democrats.senate.gov/2026/12/02/wrap-up-for-wednesday-december-2-2026
Kind:        primary for the floor action, with a stake. It is the Senate Democratic Caucus's floor log, not the Congressional Record, which I did not find for 2 December.
Establishes: The Senate passed H.R. 185 on Wednesday 2 December.
Paraphrase:  Under "Legislative Business, Passed the following bills" it lists "H.R.185, Epstein Files Transparency Act II." It lists no roll call vote for it, so passage was by voice or unanimous consent. NPR calls it unanimous.
Locators:    "Legislative Business."  Read directly.

URL:         https://www.npr.org/2026/12/02/nx-s1-6061936/jeffrey-epstein-transparency-house-congress
Kind:        secondary. NPR, 2 December 2026.
Establishes: Context and reaction, none of it firsthand. The Senate acted a day after the House. Sen. Jeff Merkley (D-Ore.) took the bill to the floor and fast-tracked the vote. NPR says it is unclear whether Trump will sign. White House spokeswoman Lauren Bis did not answer and said Trump "has done more for Epstein's victims than anyone before him." DOJ called the legislation "deeply flawed" and said parts of it "would punish career attorneys for doing their jobs." Rep. Thomas Massie (R-Ky.), the sponsor, said attorneys who think their job is to break the law "will be punished."
Locators:    Paragraphs 1 to 12. Read directly. NPR's photo caption calls the bill H.R. 9694, which is Massie's introduced number. The passed vehicle is H.R. 185.

URL:         https://www.npr.org/2026/12/01/nx-s1-6060151/jeffrey-epstein-files-transparency-survivors
Kind:        secondary. NPR, 1 December 2026.
Establishes: How the House vote was forced. Lawmakers used a discharge petition to go around GOP leadership. DOJ says it complied with the 2025 law and released millions of pages. Massie said in August that DOJ "continues to unlawfully withhold over 3 million Epstein files." New Mexico Attorney General Raúl Torrez has sued DOJ for unredacted files.
Locators:    Paragraphs 2 to 14. Read directly. NPR's discharge-petition account was not checked against a House record.

### News: Nvidia and Jensen Huang

URL:         https://www.cbsnews.com/news/nvidia-lawyer-tim-teter-contradicted-jensen-huang-interview/
Kind:        secondary. CBS News, 2 December 2026. It reports statements by committee members, who are the parties to the interview and have a stake.
Establishes: What lawmakers say, not what the witnesses said, because the interviews were closed and no transcript is public.
Paraphrase:  Rep. Brian Mast (R-Fla.), chairman of the House Foreign Affairs Committee, said Nvidia general counsel Tim Teter contradicted CEO Jensen Huang in his closed interview on Wednesday, a day after Huang's "nearly 12-hour interview." Mast said Huang frequently answered "I don't know" or "I don't recall." Rep. Gregory Meeks (D-N.Y.), the committee's top Democrat, said Teter testified that Alice Huang asked Huang for a job at Nvidia during his trip to China with President Trump and that Teter urged him not to hire her. Rep. John Moolenaar (R-Mich.), chairman of the House China Committee, said Teter described a "secret agreement" between Nvidia and China "not to onshore critical technology to the United States as a condition of its acquisition of Mellanox," and said Huang's account of the Singapore firm Megaspeed needs "reconciliation" with Teter's. Nvidia spokesperson John Rizzo said Teter's testimony "builds upon Jensen's extensive testimony yesterday."
Locators:    Paragraphs 1 to 16. Read directly. Alice Huang, a former Megaspeed executive, is not related to Jensen Huang so far as any source says. The shared surname is a trap in headlines.

URL:         https://www.cbsnews.com/news/nvidia-ceo-jensen-huang-opening-statement-senate-banking-committee/
Kind:        secondary as a report, primary as the reprint of Huang's prepared statement. The Senate Banking page lists the testimony as downloadable, but the download returned the site's HTML, not the document.
Establishes: Huang's prepared Senate statement, which CBS reproduces in full. These are words he has said he will deliver, not testimony given.
Paraphrase:  "It is my belief that NVIDIA has not sold restricted chips to any customer it believed was diverting or would divert chips to China." "I did not believe Megaspeed was diverting chips to China." "During my interactions with Alice Huang, I did not believe she was a Chinese intelligence asset or a spy." "I was unfaithful to my wife." New measures: a Chief Compliance Officer and a Vice President of Global Intelligence, a board National Security and Export Control Oversight Committee, and a tracking technology called Fleet Intelligence. Mast told CBS Huang "adjusted his opening statement" from the House version.
Locators:    Full statement. Read directly.

URL:         https://www.banking.senate.gov/hearings/protecting-americas-ai-advantage-oversight-of-us-export-controls
Kind:        primary. Senate Committee on Banking, Housing, and Urban Affairs.
Establishes: The hearing exists and its title.
Paraphrase:  Full committee hearing "Protecting America's AI Advantage: Oversight of U.S. Export Controls." Thursday 3 December 2026, 10:00 a.m., open session, hybrid, webcast. Sole witness: "Mr. Jensen Huang, President and Chief Executive Officer, NVIDIA." The fetch summary gave the room as Hart 216. A search result gave Dirksen 106. Do not name a room.
Locators:    Hearing page. Read via fetch summary.

URL:         https://www.sec.gov/Archives/edgar/data/0001045810/000104581026000090/nov23pressrelease.htm
Kind:        primary. NVIDIA press release filed as an exhibit to a Form 8-K, 23 November 2026.
Establishes: Huang's status. He resigned as president, CEO and director on 11 November (per a search result for the earlier 8-K, https://www.sec.gov/Archives/edgar/data/0001045810/000104581026000082/nvidiaannouncesceotransiti.htm, not opened). The board voted unanimously on 23 November to reinstate him.
Paraphrase:  The board was "satisfied with respect to Mr. Huang's candor and ability to lead," received "input from senior levels of the United States government," and is "confident that Mr. Huang's reinstatement poses no national security risk." Harvey C. Jones remains board chair. Colette Kress was interim CEO and continues as CFO. An independent-director committee investigating "recent reporting that Mr. Huang has been the target of a foreign intelligence effort" will proceed to conclusion.
Locators:    Whole release. Read directly.

URL:         https://www.npr.org/2026/12/02/g-s1-156566/up-first-newsletter-jensen-huang-california-storms-warren-buffett-senate-majority-leader
Kind:        secondary. NPR Up First newsletter, 2 December.
Establishes: Closed-door questioning of "nearly 12 hours" on 1 December before the House Foreign Affairs and China Select Committees. Lawmakers plan to release a transcript. Congress is weighing three bipartisan bills to restrict chip and chipmaking-equipment transfers to China. In the interview Huang said he does not believe Alice Huang is a Chinese intelligence asset and does not believe he shared sensitive information with her.
Locators:    First item. Read directly.

Not opened: the House committees' own statements, any transcript. CBS lists "Lutnick to give Senate testimony about Nvidia on December 17" (video page title only, not opened).

### News: Supreme Court, AR-15 bans

URL:         https://www.supremecourt.gov/oral_arguments/argument_transcripts/2026/25-238_a86c.pdf
Kind:        primary. Official transcript (Heritage Reporting Corporation, "Official - Subject to Final Review"), argued 2 December 2026, 10:05 a.m.
Establishes: Who argued, what justices asked and said.
Paraphrase:  Consolidated Nos. 25-238 (caption on the transcript: Khaya v. Cook County, Illinois) and 25-566 (Grant v. Higgins, Ronnell Higgins in his official capacity as Commissioner of the Connecticut Department of Emergency Services and Public Protection). Counsel: Peter A. Patterson for petitioners (page 4); Solicitor General D. John Sauer for the United States as amicus supporting petitioners (page 60); Elizabeth B. Prelogar for respondents (page 105); Patterson in rebuttal (page 160). 162 pages. Chief Justice Roberts to Patterson: "then common use doesn't seem to make much sense" (page 10, lines 9 to 14). Justice Barrett to Patterson: "you leave the legislature without a lot of options to respond to what you conceive as a social problem" (pages 49:21 to 50:4). Justice Gorsuch on lethality: "you might have thought rifle was unusually lethal compared to a musket or that a revolver was unusually lethal compared to the single-shot pistol" (page 85, lines 5 to 12).
Locators:    Pages as cited. Read directly (pdftotext).
Quote:       The three quoted passages above. The transcript is not yet final.

URL:         https://www.supremecourt.gov/qp/25-00238qp.pdf and https://www.supremecourt.gov/qp/25-00566qp.pdf
Kind:        primary. Court question-presented sheets.
Establishes: The questions. No. 25-238: "Whether the Second and Fourteenth Amendments guarantee the right to possess AR-15 platform and similar semiautomatic rifles." No. 25-566 adds "that are in common use for lawful purposes, including the most popular rifle in the country, the AR-15." Certiorari granted 30 June 2026, one hour of consolidated argument. Order of 24 November 2026 in No. 25-238: "Respondents' request that the Court dismiss the case as moot is deferred pending oral argument."
Locators:    Whole sheets. Read directly.

URL:         https://www.npr.org/2026/12/02/nx-s1-6061846/supreme-court-gun-case-ar15-connecticut-illinois
Kind:        secondary. NPR, 2 December 2026.
Establishes: A reporter's read: the conservative majority "seemed inclined to bar state and local governments from adopting bans on semi-automatic weapons like the AR-15," but "no slam dunk for either side." Roberts and Barrett "at times seemed skeptical" of the petitioners. A decision "is expected by summer."
Locators:    Paragraphs 1 to 4 and last paragraph. Read directly.

### News: Warren Buffett

URL:         https://www.berkshirehathaway.com/dec0126.pdf
Kind:        primary. Berkshire Hathaway Inc. press release, 1 December 2026, with an attached tribute from CEO Greg Abel.
Establishes: The death and the exact titles.
Paraphrase:  "Berkshire Hathaway Announces the Passing of Warren E. Buffett, its Chairman Emeritus." He "passed away peacefully today at the age of 96." Howard Buffett is "Chairman of Berkshire's Board of Directors" and says his father retired as chairman in September 2026. Greg Abel is Chief Executive Officer. Berkshire will honor him at the next annual meeting. Abel's tribute: he took control of Berkshire in 1965; "He lived to see the Dow climb past 50,000."
Locators:    Page 1 (release), tribute pages. Read directly.

URL:         https://www.npr.org/2026/12/01/nx-s1-1001421/warren-buffett-investor-obituary-berkshire-hathaway
Kind:        secondary. NPR obituary, 1 December, updated 2 December.
Establishes: Nothing beyond the release except that he "only stepped down as CEO at the end of 2025, at age 95 and as chair earlier this year."
Locators:    Opening paragraphs. Read directly.

### News: Major League Baseball

URL:         https://www.npr.org/2026/12/02/g-s1-156560/mlb-lockout-salary-cap
Kind:        secondary. Associated Press story carried by NPR, datelined Scottsdale, Ariz., 2 December 2026.
Establishes: The lockout began early Wednesday 2 December after the five-year collective bargaining agreement expired at 11:59 p.m. EST Tuesday. MLB froze transactions, planned to cancel the winter meetings and the major-league Rule 5 draft, and had sued the players' union the week before. AP calls it the sport's 10th work stoppage. Opening day is 24 March. Commissioner Rob Manfred: the lockout "is designed to motivate the parties to move towards each other at the bargaining table." "Union head Bruce Meyer" says the owners are "holding the game and the fans hostage to their desire for a salary cap." AP gives the union leader's title only as "union head."
Locators:    Paragraphs 1 to 5 and the Meyer quotations. Read directly. I did not open MLB's or the union's own statements.

### News: school meals and ultra-processed food

URL:         https://www.fns.usda.gov/newsroom/usda-0162.26
Kind:        primary. USDA Food and Nutrition Service newsroom, release of 2 December 2026.
Establishes: Secretary of Agriculture Brooke Rollins and Secretary of Health and Human Services Robert F. Kennedy, Jr. announced a proposed rule for school meals and a draft research definition of ultra-processed foods. Each gets 30 days of public comment.
Paraphrase:  The rule would require school meal programs to "prioritize protein, reduce added sugars, limit highly processed foods, promote whole foods, stop deep-fat frying." USDA cites "over nine billion meals served annually through federal child nutrition programs." The draft definition flags a food by ingredients on the label: certified food colors, nonnutritive sweeteners, chemical preservatives, or added ingredients that modify sweetness, flavor or texture, "with specified exclusions." It "does not decide that foods meeting the proposed definition are harmful." The release says it was drafted after 5,106 comments on a July 2025 request for information.
Locators:    Whole release. Read directly. It gives no sugar cap figure. NPR reports "sugar levels would be capped," with no number.

### News: Iran

URL:         https://www.cbsnews.com/live-updates/iran-war-trump-no-need-peace-deal-strait-of-hormuz-attacks-continue/
Kind:        secondary. CBS News live updates. The quoted remark is Trump's own.
Establishes: "President Trump said Tuesday he is no longer looking to make a deal with Iran to end the nine-month war," quoting him: "We don't think we need an agreement any longer." Tuesday was 1 December.
Locators:    First update. Read directly. I did not open a transcript, Truth Social, or a White House record of the remark.

### Technology: NSA advisory

URL:         https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/
Kind:        primary, not opened. Returned 403 to a browser-style request. I did not try other routes after one attempt to use a web archive copy was refused. The advisory PDF (https://media.defense.gov/2026/Dec/01/2004039413/-1/-1/0/CSA_Immediate_Actions_Push_Toward_PQC.PDF) and the joint ONCD, NSA and CISA statement (https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662453/joint-statement-from-oncd-nsa-and-cisa-on-recent-advances-in-cryptographic-and/) are also gated and unopened. URLs taken from Valsorda's post.
Establishes: Nothing I verified firsthand.

URL:         https://www.theregister.com/security/2026/12/02/nsa-pushes-post-quantum-cryptography-but-quantum-computers-not-the-cause/5314095
Kind:        secondary. Brandon Vigliarolo, The Register, 2 December 2026, 21:59 UTC. It quotes the primaries.
Establishes: What the documents say, as quoted. NSA advisory (Wednesday 2 December): PQC adoption should accelerate "immediately"; "Frontier [A]I companies have engaged with the U.S. government to responsibly disclose recent discoveries"; owners should "prioritize implementation of Commercial National Security Algorithm Suite 2.0 (CNSA 2.0)." The joint statement says "Our current assessment, in consultation with these technology companies, is that recent [A]I advances do not present..." (the quote is cut off in the fetch summary; reopen the article for the full sentence). The article says quantum computers are not named as a threat in the joint statement. Huntress's Bryson Byrd: "the paper does not mean encryption will break overnight."
Locators:    Article body. Read via fetch summary.

URL:         https://words.filippo.io/nsa-advisory/
Kind:        secondary, an informed reader's interpretation. Filippo Valsorda; his title is not on the page. Dated 2 December 2026.
Establishes: Which documents exist and how a practitioner reads them. Not what NSA knows.
Paraphrase:  The advisory is addressed to National Security Systems owners, operators and vendors, sets no deadline beyond "immediate," asks for an algorithm inventory against CNSA 1.0 and 2.0, and cites harvest-now-decrypt-later. Valsorda writes that 256-bit elliptic curves "are likely broken or significantly weaker than we thought," a reading he derives from the advisory's wording, not from a stated fact. He also writes that the lattice result "is completely theoretical." Treat the elliptic-curve inference as his guess. No source I opened says NSA named any algorithm as broken. A search summary of other coverage (Gizmodo, Security Magazine, not opened) says the advisory does not name affected systems.
Locators:    Throughout. Read via fetch summary.

URL:         https://github.com/anthropics/formal-math/tree/main/lattices
Kind:        primary for Anthropic's own claims. Anthropic is the author and has a stake, so use independent assessments for anything about significance. The researcher is also made by Anthropic, which is a reason to quote the independent assessors in the item.
Establishes: Four papers exist, dated November 2026.
Paraphrase:  The README says an internal research Claude model discovered the results and AI models wrote the Lean formalization. Paper 1: "Galactic quasi-polynomial quantum algorithms for integral and module lattices." Its README line: "The results are asymptotic, and the algorithms are not practical for the parameter sets of ML-KEM and ML-DSA." The other three papers are reductions.
Locators:    README, "The four papers." Read via fetch summary. The papers themselves were not opened.
Quote:       "The results are asymptotic, and the algorithms are not practical for the parameter sets of ML-KEM and ML-DSA."

URL:         https://cirg.org/statements/1/
Kind:        secondary, independent. The Cryptography Incident Review Group, 30 November 2026, credited to the group with no named signers. Fortune counts it as 21 cryptographers. Anthropic shared the results with several of its members beforehand, so it is not fully arm's length.
Establishes: An outside assessment. The attack needs "vastly more computation than the best previously known attacks," is "galactic," needs large-scale quantum computation, may improve, and migration to post-quantum cryptography should continue.
Locators:    Statement body. Read via fetch summary.

URL:         https://fortune.com/2026/12/01/elon-musk-rsa-encryption-rumor-anthropic-claude-post-quantum-lattice-cryptography/
Kind:        secondary. Fortune, 1 December 2026.
Establishes: Timeline and reactions. Anthropic published four theoretical papers on Monday 30 November. Elon Musk replied "I've heard this from a few people" on 29 November to a rumor that a lab had cracked RSA-2048; the papers are not about RSA. Scott Aaronson (University of Texas): "a major development in cryptanalysis, but not an imminent danger to current encryption." Steven Murdoch (University College London) said the result "is not about RSA."
Locators:    Throughout. Read via fetch summary. The summary left Fortune's dates partly inferred. Reopen before using a day of the week.

### Technology: matrix multiplication

URL:         https://github.com/openai/math/blob/main/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026/paper.pdf (raw file read from raw.githubusercontent.com; cite the GitHub address)
Kind:        primary. OpenAI is the author. It is a self-published preprint.
Establishes: The claim. Abstract: "We prove that the exponent of square matrix multiplication is 9/4 over every field. The upper bound was known. For each n ≥ 2, a formal arithmetic circuit multiplying two n × n matrices needs at least n^(9/4)/2 multiplication or division gates."
Paraphrase:  The model is formal arithmetic circuits, whose gates add, subtract, multiply, or divide by a nonzero rational function. The 9/4 upper bound was proved over the complex numbers by OpenAI and over every field by Amanov, van den Berg and Zuiddam. The new part is the matching lower bound. 111 pages. No statement of AI involvement or external review appears in the text.
Locators:    Abstract; Theorem 1.1; Corollary 1.2; reference list entry [48] (Shpilka, ECCC TR26-281). Read directly (pdftotext).

URL:         https://github.com/openai/math/blob/main/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026/README.md
Kind:        primary.
Establishes: The verification gap. The Lean formalization "proves the square exponent 9/4 for division-free circuits," while the paper's bound also counts division gates.
Locators:    "Lean formalization scope." Read via fetch summary.

URL:         https://scottaaronson.blog/?p=10379
Kind:        secondary. Scott Aaronson, blog post of 25 November 2026 (updated 26 November), written for his readers, and he states he has not checked the proofs.
Establishes: The reaction of one prominent theorist, not verification. He says his "working assumption by this point is that any proof that comes directly from OpenAI or Anthropic is correct barring information to the contrary."
Locators:    Post body, first 100,000 characters only (the post is about 204,000). Read via fetch summary.

A search result (not opened) lists independent Lean work by Sela Navot and Jeroen Zuiddam extending the upper bound to every field, and an exposition by Doğan, Lysikov, Sakabe and Walter. Neither independently checks the new lower bound as far as I could tell.

### Technology spares

URL:         https://www.aboutamazon.com/amazon-ergo
Kind:        primary and the vendor. Amazon Frontier Model Research, 1 December 2026.
Establishes: Amazon Ergo, "a fully open-weights model" for agentic coding work. All benchmark numbers are Amazon's own.
Paraphrase:  DeepSWE 74.2 (Kimi K3.1 Pro 77.9, Opus 5.5 71.3). On FMR-Bench, Amazon's held-out internal set, Ergo is 65.4 against Opus 5.5 at 85.3 and GPT-6 Astra at 80.8. Per-task time 14.3 minutes and cost $1.41. No license, parameter count, context length or per-token price on the page. Amazon says Ergo ranks first among US open-weights models on all seven coding benchmarks it reports, but its Terminal-Bench 4.0 table lists Kimi K3.1 Pro at 63.3 against Ergo's 46.2.
Locators:    Benchmark table and summary. Read via fetch summary, first 100,000 of about 655,000 characters.

URL:         https://blogs.nvidia.com/blog/ian-buck-gtc-dc-26/
Kind:        primary and the vendor. NVIDIA blog, Brian Caulfield, 1 December 2026, from a session at GTC Washington, D.C.
Establishes: NVIDIA says it will send "NVIDIA Kyber Galaxy," "a full Vera Rubin NVL72 system redesigned with SpaceX," into orbit in 2027, and pairs it with a Space Computing Platform (GeoNeMo, cuGeo, cuRF). Ian Buck, NVIDIA's vice president of hyperscale and high-performance computing, spoke. No SpaceX statement on the page.
Locators:    "Orbit and space announcements." Read via fetch summary.

URL:         https://www.nextplatform.com/compute/2026/12/02/nvidia-partners-with-spacex-to-launch-datacenters-into-space/5313880
Kind:        secondary. The Next Platform, 2 December 2026.
Establishes: Conflicts with the NVIDIA blog on size. See Contradictions.
Locators:    Article body. Read via fetch summary.

URL:         https://github.com/google-research/google-research/tree/master/cogentic_research_papers
Kind:        primary, a README index. "This is not an official Google product."
Establishes: Titles and dates only. "Unconditional Integer Factorization in Time L_N[1/3, O(1)]" and "Discrete Logarithms in Finite Fields of Fixed Characteristic in Sub-Quasi-Polynomial Time" are among six papers dated 25 November 2026. No authors, review status or practical-impact statement.
Locators:    README. Read via fetch summary. Nothing else about the papers is established.

URL:         https://deepmind.google/models/gemma/cellgemma/
Kind:        primary and the vendor.
Establishes: A model, built on Gemma 4 E4B, with "nearly 20,000 dedicated tokens for human genes." The page claims it is "the only model in our study to beat the population average across all 32 benchmark evaluations." No release date, license or numeric scores on the page.
Locators:    Product page. Read via fetch summary.

## Contradictions

- **Epstein bill number and what it does.** NPR's photo caption names H.R. 9694 (Massie's introduced bill, 15 July 2026). The House vote and Senate log name H.R. 185. The commission lead says a Senate vote would "force release of more Epstein-related files." The engrossed text does not order a new release. It gives states, victims and Members of Congress a right to sue, adds criminal penalties and strips two withholding grounds. DOJ says it already released "millions of pages" and the bill is "deeply flawed." Massie says over 3 million files are still withheld (NPR, quoting an August release not opened). Whether more files exist is each side's claim, not an established count.
- **Senate vote.** NPR says unanimous. The Senate Democratic log shows passage with no roll call. Unanimous consent or a voice vote is consistent with both, but no record I opened gives the tally or the form.
- **Hasan's court.** CBS calls the judge who paused the execution "a lower court judge in Washington, D.C."  AP's fetch summary names the judge as "Tony Mattivi" but not his court. A Death Penalty Information Center summary and the case number 5:26-cv-03460 (both seen only in search results) point to the District of Kansas. CBS is probably wrong. Confirm against the order before naming a court. The 1 December brief already named Judge Anthony Mattivi.
- **Hasan victims.** CBS says Hasan killed 13 and injured 31. AP says "about 30." Use 13 killed.
- **Hasan timeline.** Search results and the Army's own October page say 3 December. That date is superseded by Telle's 2 December post (Saturday 5 December), reported by CBS, ABC, NBC and others.
- **AR-15 case caption.** The Court's argument listing gives 25-238 as "Viramontes v. Cook County." The transcript and the question-presented sheet give "Khaya v. Cook County." The commission says the Court is "taking up" a ban. It took the case on 30 June 2026 and heard argument on 2 December.
- **Iran.** The commission lead says Trump said on 2 December that he no longer seeks a deal. CBS dates the remark to Tuesday 1 December. Search results also cite a 12 November Truth Social post saying "We don't need a deal with Iran" (CNBC, the Washington Post, Bloomberg; none opened). So the December remark repeats a position Trump took in November. Separately, CBS calls the war nine months old, while one search result says a memorandum of understanding ended it in June. I could not reconcile that.
- **Huang's status.** A search result had Huang as "former" CEO. The SEC exhibit says the board reinstated him on 23 November, and the Senate lists him as "President and Chief Executive Officer." He was out from 11 to 23 November. Any item must not call him former.
- **Kyber Galaxy.** NVIDIA's blog calls it "a full Vera Rubin NVL72 system." The Next Platform calls it a smaller version, about one-third the size, with 72 Rubin GPUs and 32 Vera CPUs. The NVIDIA blog gives no GPU count.
- **NSA release date.** The Register dates the advisory 2 December. The advisory's PDF path says 2026/Dec/01. I could not read the release. Use "this week" or recheck.
- **What Anthropic's attack is.** The Register's summary calls it a "theoretical quantum attack"; Valsorda reads the NSA wording as a classical attack on elliptic curves. CIRG and Anthropic describe a quantum algorithm for module-lattice problems, with no improved classical attack on mainstream lattice systems. They are different claims about different systems. The NSA documents name neither.
- **Matrix multiplication.** Nothing contradicts OpenAI's claim, but the gap between "the paper's lower bound" and "the Lean-checked, division-free case" is the main caution. Wikipedia reportedly calls it a formalized proof; the README's scope is narrower.

## Numbers

Figure: 419 yeas, 4 nays, 10 not voting; Republicans 208 to 4 with 6 not voting, Democrats 210 to 0 with 4 not voting, the Independent yea
Owner:  House Clerk roll call 333, https://clerk.house.gov/evs/2026/roll333.xml
Scope:  H.R. 185 as amended (Epstein Files Transparency Act II), motion to suspend the rules and pass, 1 December 2026, 6:00 p.m. ET. 2/3 required.

Figure: Execution Saturday 5 December 2026, 1 p.m. CT (2 p.m. ET), Fort Hood, by firing squad. Previously Thursday 3 December, 1 p.m. CST.
Owner:  Acting Secretary of the Army Adam Telle (post of 2 December, as reported by CBS; original order summarized at army.mil, 7 October)
Scope:  Subject to a pending emergency application to the Supreme Court as of 06:20 UTC 3 December.

Figure: "Nearly 12 hours" of closed questioning of Huang
Owner:  Rep. Brian Mast, as quoted by CBS; NPR repeats it. No committee transcript is public.
Scope:  1 December 2026, House committees.

Figure: Roberts, Barrett and Gorsuch quotes at pages 10, 49 to 50 and 85
Owner:  Supreme Court transcript, 25-238 and 25-566
Scope:  Argument of 2 December 2026, 162 transcript pages, one hour allotted for consolidated argument.

Figure: Buffett died at 96 on 1 December 2026. Took control of Berkshire in 1965. Retired as chairman in September 2026 (Howard Buffett's statement), as CEO at the end of 2025 (NPR).
Owner:  Berkshire Hathaway press release, https://www.berkshirehathaway.com/dec0126.pdf (CEO date from NPR only)
Scope:  The release says "Chairman Emeritus."

Figure: Lockout began after the agreement expired at 11:59 p.m. EST on 1 December. Opening day 24 March (2027). "10th work stoppage" (AP's count).
Owner:  AP via NPR; not confirmed against MLB or the union.
Scope:  Salary cap dispute. A search summary gave a proposed cap of $258.2 million for 2028 and a floor of $180.2 million. I did not find the document. Do not use.

Figure: School-meal and ultra-processed-food proposals: 30-day comment periods; "over nine billion meals" a year; 5,106 comments on the July 2025 request
Owner:  USDA release usda-0162.26
Scope:  Federal child nutrition programs.

Figure: Matrix multiplication exponent 9/4 = 2.25. Lower bound ⌈n^(9/4)/2⌉ nonscalar multiplication or division gates for n ≥ 2.
Owner:  OpenAI preprint, 24 November 2026
Scope:  Formal arithmetic circuits over every field. The Lean check covers division-free circuits.

Figure: Amazon Ergo: DeepSWE 74.2; FMR-Bench 65.4; $1.41 and 14.3 minutes per task
Owner:  Amazon, Amazon Frontier Model Research (self-reported)
Scope:  Amazon's own runs and held-out internal tasks.

## Limits

- Hasan: the Tenth Circuit order, the Supreme Court application and the Army's own post were not opened. The new date and the panel's wording rest on CBS and AP. The order may already have been overtaken by a Supreme Court action. Recheck at drafting.
- Huang: no transcript of either closed interview exists in public. Everything said about what Huang or Teter told the committees comes from committee members, who have a stake, speaking to reporters. His Senate testimony of 3 December had not happened at 06:20 UTC. Only the prepared statement is available.
- The Senate vote on H.R. 185: no record I could open gives the form or tally. Whether Trump will sign is unknown. NPR says it is unclear, and the White House did not answer.
- The Congressional Record for 1 and 2 December was not found.
- NSA: the three government documents behind the technology lead were gated. I cannot say what they name or exclude beyond the quoted lines. No source I opened says which AI company or which algorithms.
- The Anthropic papers were not opened. I read the repository README only. The lattice result's size and limits are covered by the 1 December Feature on the paper itself.
- OpenAI ω = 9/4: not independently verified. A 111-page claim from the author with a partial Lean check and one supportive blogger. I checked the abstract, the claim and the Lean scope note. I did not check the proof.
- Word: the strip itself, its exact date, and Carpenter's 1993 presentation rest on secondary accounts. The word is not in the one dictionary I searched for (Merriam-Webster returned nothing). Wiktionary lists it. The pronunciation is one IPA transcription from Wikipedia. Do not state "first appeared on [date]" beyond "1982."
- AP's "first by firing squad since World War II" was not independently checked.
- Dates inferred by fetch summaries (Fortune, The Register, Filippo) should be reopened before a day of the week is printed.
- I opened no wire or paywalled coverage from AP, Reuters, the Washington Post, the New York Times or Axios directly. AP's own site refused the request. The AP text came through PBS and NPR.
- Gaia Data Release 4 was excluded on instruction. The Nature Bennu paper and the WaPo report that Trump has asked allies about replacing Hegseth (anonymous sources) were seen as headlines only and not read.

## Source assets

None found. No chart or figure in the opened primaries carries an argument better than a sentence does. The Supreme Court transcript, the House roll call and the Berkshire release are text. The OpenAI preprint's figures were not inspected.

## Discarded

https://www.anthropic.com/research: served an older listing with no lattice post. Anthropic's own announcement was not found. The X post Fortune cites was not opened.
https://www.banking.senate.gov/download/huang-testimony-12-3-26: returned an HTML page, not the testimony. CBS's reprint was used.
https://www.npr.org/2026/12/02/nx-s1-6051338/snap-food-cuts-usda-broad-based-categorical-eligibility: read. The comment period ends 10 December, so the proposal predates the 1 to 3 December window. Rejected as not new.
https://www.npr.org/2026/12/02/nx-s1-6062911/trump-administration-proposes-new-school-lunch-rules-and-a-definition-of-ultraprocessed-food: read. The USDA release replaces it as the source.
Search results on the Epstein bill, Huang and Buffett that returned 2025 coverage (the original Act's 427 to 1 House vote and Senate passage in November 2025): rejected as a different event.
Gated or blocked, so unread and not rejected: the NSA press release, advisory PDF and joint statement; cisa.gov; congress.gov (a Cloudflare challenge, replaced by the govinfo text); the CourtListener Hasan docket; thefarside.com; usda.gov and hhs.gov (the FNS copy of the USDA release was used). Political.org and wisevoter.com appeared in Iran search results and were not opened.
