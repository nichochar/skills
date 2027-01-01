---
name: ultra-adversarial-writing-review
description: "Swarm-review a draft or outline with ~20 adversarial subagent critics in two voting rounds, then rewrite it with the winning suggestions. Use when asked for an ultra/adversarial/swarm review."
metadata:
  tags: [Communication]
---

# Ultra-adversarial writing review

Run a panel of critics, each channeling a great writer, over a piece of writing. Collect their votes, keep what wins, and produce an improved version. Quality matters more than time or tokens.

## 1. Brief

- Read the piece. Write a shared brief file with: the author, audience, venue, style goals, constraints (e.g. employer sensitivity), and the piece itself or its outline. Include the options up for a vote (titles, hooks, structures) verbatim.
- Write a ballot file with fixed headings: Verdict and 1–10 score; Critique (300–600 words); votes on title, hook and structure; their own rewrites of the title, hook and close; best existing line; one new line; what to keep; what to cut; target length; the single most important change.

## 2. Round 1: independent critique (subagents, in parallel)

- Launch \~20 subagents at once, one per reviewer. Mix the lenses: essayists (Paul Graham, Zinsser, Orwell, Didion, McPhee, Vonnegut), speechwriters (Peggy Noonan, Ted Sorensen), marketers (Ogilvy, Eugene Schwartz, Seth Godin), teachers and explainers (Feynman, Pinker, Barbara Minto, Chip & Dan Heath), storytellers (Michael Lewis, Gladwell, Morgan Housel), practitioners (Ben Thompson, DHH). Swap in lenses that fit the genre.
- Each reviewer is adversarial, works independently, channels the writer's principles without inventing quotes, uses only facts in the brief, and writes the result to its own file.
- If subagents aren't available, run the reviewers one after another yourself, in separate passes, without letting earlier reviews color later ones.

## 3. Tally and shortlist

- Count the votes (2 points for a first choice, 1 for a second). Note which points are unanimous, which are split, and the sharpest single-reviewer ideas.
- Build a finalist ballot: the top options plus the best new titles, hooks, closes and lines the reviewers proposed, and the contested questions written as explicit choices.

## 4. Round 2: ranked re-vote

- The same reviewers rank the finalists (3/2/1 points), answer each contested question, and give a final note of 50 words or less.

## 5. Synthesize and rewrite

- Apply the winners. Where the panel splits, make the call yourself and say why.
- Fold the most-repeated fixes (factual accuracy, cuts, tone) into the piece itself, not just a list of notes.
- Produce the improved piece in its original location or format: edit the doc in place if it lives somewhere, otherwise deliver a new version. Mark rejected material as archived rather than deleting it.
- Add a short verdict section at the top: a decision table with vote counts, the top lines, and the notes nearly everyone repeated. Add an appendix with each reviewer's one-line takeaway.
- Say plainly that the critiques are simulated, channeling each writer's principles, and are not their real opinions.

## 6. Report back

Give the user the link, the three or four biggest changes, any fixes they must make before publishing, and one question if a decision is still theirs.
