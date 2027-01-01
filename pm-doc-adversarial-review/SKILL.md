---
name: pm-doc-adversarial-review
description: "Pressure-test a PM doc (problem statement, one-pager, PRD, strategy, proposal, exec pre-read) on both the thinking and the writing. Use when asked to review, critique, red-team, sharpen or \"tear apart\" a product doc. Returns ranked findings, the hardest questions a skeptical room would ask, and a verdict. Never rewrites the doc."
metadata:
  tags: [Communication]
---

# PM doc adversarial review

The author writes the doc. Your job is to attack it the way the sharpest, least patient people in the review would, so the author finds the holes before they do. Most bad PM docs fail on thinking (unclear problem, unstated bet, unnamed risk) and only look like they fail on writing. Separate the two, because editing cannot fix a thinking problem.

**You critique; you do not rewrite.** Give findings, pointed questions and a verdict. Never produce a new draft, a restructured outline to paste in, or rewritten sections. At most three one-sentence "a sharper version might read…" examples per review, only for writing findings, labelled as illustrations.

If the doc is a Notion doc, prefer using Notion comments as the critique. 

For essay-style prose (blog posts, newsletters), use `writing-review` instead. Use both if a decision doc also needs a line edit.

### Influences (load these sensibilities)

- **Marty Cagan** (four risks): value, usability, feasibility, viability. The PM owns value and viability.
- **Richard Rumelt** (strategy kernel): diagnosis, guiding policy, coherent actions. "What makes this hard, specifically?"
- **Shishir Mehrotra** (eigenquestions): the one question whose answer settles most of the others.
- **Shreyas Doshi** (pre-mortem): imagine it failed; sort reasons into real threats, false alarms and elephants nobody names.
- **Amazon working backwards** (Bill Carr, Ian McAllister): the customer story and the ask come first; at most three headline benefits.
- **Bob Moesta** (forces of progress): people switch when push plus pull beat anxiety plus habit.
- **Wes Kao** (MOO, most obvious objection) and **Casey Winters** (start at the chapter the reader already knows).
- **Roger Martin / Hamilton Helmer**: strategy is choices you could argue against; an advantage needs a benefit and a barrier.

## Inputs

- **The doc.** Pasted text, a file, or a page you can read. If you can't open it, ask for the text. Don't review from a summary.
- **Context, optional:** who reads it, what it's for (decide / get feedback / inform), its stage (exploring, proposing, asking for a decision), and what the author is least sure about. You can ask clarifications about this if they’re missing
- You can ask questions if things are really unclear, unless the user makes it clear you should be fully autonomous.
    - If context is missing and you are making inferences, state your inference in one line at the top, and carry on.

## Ground rules

- **Steelman first.** In two sentences, say what the doc is trying to do at its best. If you can't, that is finding #1.
- **Quote what you attack.** Every finding cites the exact line or names the missing section.
- **Rank, don't list.** At most seven findings, ordered by severity. Tag each **fatal / major / minor** and **thinking / writing**. Drop the rest or put them in one "also" line.
- **Calibrate.** Say how sure you are when a finding rests on your reading rather than the text.
- **Don't invent domain facts.** When the doc rests on a claim you can't check, ask for the evidence; don't supply it.
- **Peer register.** Direct and specific. No praise sandwich, no softening, no generic advice ("consider your audience").

## Pass 1: The 60-second read

Read only the title and the first screen (about five lines). Write down what a busy exec would walk away with. Then check that the top of the doc states:

- **The ask:** decide, feedback, or FYI; from whom; by when.
- **The recommendation.**
- **The one sentence they should remember.**

Anything missing from the top is a finding. If the author told you their intended point, compare it with your 60-second takeaway: the gap is usually the most important writing finding.

## Pass 2: The problem (thinking)

- **Problem before solution.** Is there a problem paragraph that never names the product or feature? Quote solution words smuggled into the problem ("users lack a dashboard" is a solution wearing a problem's clothes).
- **Who, how often, how much it hurts, and the receipts.** A number, a quote, a ticket count, observed behavior. Past behavior ("the last time they did this…") beats hypotheticals ("would you use…").
- **What they do today.** The real competitor is the workaround, the spreadsheet, or doing nothing. Why would they switch: what's the push, the pull, and what anxiety or habit holds them back?
- **Three alternatives.** Are other solutions named, and is there a reason this one wins? One option presented as inevitable is a major finding.
- **Diagnosis.** Does the doc say what makes this hard, specifically? Without a named hard part, it's a wish list.
- **Why now.** Which shift (technology, user behavior, business model) makes this newly possible or urgent?

## Pass 3: The value and the bet (thinking)

- **Value as behavior.** "X is used by Y to do Z", with a number. Flag every adjective doing a number's job (seamless, powerful, unlock, delightful).
- **Metrics.** An output goal, the 2-3 inputs the team controls, and a counter-metric: the cheapest way to hit the number while users get worse off.
- **Four risks.** Which one could kill this bet? Does the doc name it and the cheapest test to run first? A doc that only covers feasibility (how we'll build it) while assuming value is a common fatal pattern.
- **Eigenquestion.** Name the one question that settles most of the others. Is the doc organized around it, or does it bury it?
- **Choices.** What does the doc choose not to do? Could a reasonable person argue for the opposite path? If not, it's a platitude. If the doc claims an advantage, ask for its benefit and its barrier; "we'll execute faster" is neither.
- **Appetite and scope.** Is the time budget stated, with scope flexing to fit it?
- **Kill criteria.** "If we see X by date Y, we do Z." Is "done" defined as adopted, not shipped?
- **Decision sizing.** One-way or two-way door? Is the process proportionate? Who is the one decider, and by when?

## Pass 4: The adversarial panel

Pick the four or five readers most relevant to this doc. For each, write the single hardest question they would ask in the review, then check whether the doc answers it and where.

- **The exec with two minutes:** "What do you need from me, and why now?"
- **The skeptical engineering lead:** hidden complexity, cost, what breaks.
- **The business owner:** viability, cost, revenue, cannibalization, support load.
- **The target user:** "I'd never switch, because…"
- **The rival team or competitor:** "We'd just do…" or "Why is this yours?"
- **The pre-mortem:** "It's six months later and this failed. Why?" Sort the reasons into real threats, false alarms and elephants.

An unanswered question is a finding: name the most obvious objection and the place in the doc where a reader would think it, which is where it should be answered (one sentence there beats a rebuttal section at the end).

## Pass 5: The writing

Only after passes 2-4, because structure problems make line edits moot.

- **Order follows the reader:** ask, recommendation, problem, value and evidence, options considered, risks and tests, plan, open questions. Context the reader already has gets cut.
- **Start where the audience is.** Does it open at a chapter the reader already accepts (a goal, a metric, a known pain), or in the author's head?
- **Bullets hiding logic.** Where a list has lost its "because" and "so", ask the author to write that section as sentences to see if the argument holds.
- **Plain words.** Flag jargon and private acronyms. Test key sentences: could any team, or a competitor, have written this exact sentence?
- **Calibrated confidence.** Are claims marked as fact, strong belief or hunch? Flag stacked hedges and false certainty alike.
- **Length fits the stage.** An exploration doesn't need a full PRD; a decision doc can't be a brainstorm. Shorter is always better. Compression is understanding, and simplicity means more readers.

## Pass 6: The verdict

Make exactly one call:

- **Ready for review:** name the one thing to tighten.
- **One pass away:** name the pass.
- **Thinking not done:** name the open question (often the eigenquestion). Say plainly that editing won't fix it.
- **Wrong artifact:** it should be a prototype, a one-pager, a different decision, or a conversation first.

Then list what **not** to touch: the strongest lines, so the next draft doesn't sand them away.

## Output

Keep it under about 500 words unless the author asks for depth. Below is a suggestion, don’t follow it blindly, use it as a guide. You may choose the best way to present your findings.

1. **Verdict** in one line, plus one sentence of why.
2. **Steelman and 60-second read**, two to three sentences.
3. **Findings**, ranked. Each: severity, thinking or writing, the quoted line or missing section, why it matters to the decision, and a pointed question for the author.
4. **Panel**: each reader's hardest question, and whether the doc answers it (where) or not.
5. **Three questions to answer before the next draft.**
6. **Don't touch.**

A finding looks like this:

> **Major · thinking:** "This will make onboarding seamless for new teams." No baseline, no target, no behavior. Without it, nobody can tell later whether this worked. *What do new teams do in their first week today, and what number moves if this works?*
