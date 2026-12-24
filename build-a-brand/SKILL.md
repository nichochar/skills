---
name: "build-a-brand"
description: "Use when creating or redoing the brand for a product: explore logo directions, narrow them with the founders, polish the winner, present it, and put it in the product's code."
---

# Build a brand

The workflow that took [Very Good Bricks](https://verygoodbricks.com) from a placeholder design to a live, branded site in one day.

Five phases. Each ends with something the founders can look at and react to. They choose; you bring options, a pick and a reason. Skip ahead if a phase is already done.

| Phase | You make | They decide |
| --- | --- | --- |
| 1. Explore | About 10 directions, each with a thesis | Which 2 to 4 have something |
| 2. Zoom in | About 10 variations of each favorite | A shortlist of about 4 |
| 3. Decide and polish | Shortlist shown as whole brands, then one final identity | The winner |
| 4. Brand site | One page that presents the brand | Whether it feels right |
| 5. Brand as code | Tokens, components, a guide, then the real site | What ships |

## Before you start

Look at the live product first. Then get these from the founders' message, or ask once:

- **Who buys it and at what moment.** Real occasions beat adjectives. Our first round was "not playful enough" because we designed before knowing them. "A dad building a set his son designed" and "a fiance recreating the proposal" fixed the next round.
- **Three words for the feeling**, such as happy, consumer, playful.
- **What people must recognize in one second**, and what we must stay clear of (a big competitor's name, colors or shapes).
- **Where it will be seen first.** For us it was an Instagram feed.

Save decisions and taste notes to project memory after every round: likes, dislikes, and the reason. Later rounds and other threads depend on it.

## 1. Explore

1. Write the theses before drawing. A thesis is one idea about the product that a logo, a voice and a post could all come from. If two directions share an idea, drop one.
2. Make about 10 that are truly far apart. Include any idea the founders bring, as one among equals.
3. Show each the same way, side by side on one canvas: thesis, logo, colors, type, profile picture, and two or three posts for the real occasions. A logo alone is hard to judge; a logo in a feed is easy.
4. Number everything, so feedback can be "I like 3 and 9".
5. Give your own pick and why.

Read feedback closely. People often like part of a direction: "3 for the font and colors, not the dog". Carry the part, drop the rest. Sometimes they see something you didn't plan (a quote mark that looked like a smiley). Follow it.

## 2. Zoom in

1. Take each favorite and make about 10 variations, coded by family (S1 to S10, C1 to C10). Vary one thing at a time where you can: symmetry, scale, color, how personal it gets.
2. Raise the craft here. If the basic shape is weak, redraw it properly before varying it. We rebuilt our bricks with true proportions, and everything after looked better.
3. Answer each note directly. "How can we make it more personalizable?" led to the best idea in the project: the customer's words go on the logo.
4. Test small (profile picture size, browser tab) and in a mock feed.

Keep earlier rounds on the canvas, on their own pages.

## 3. Decide and polish

**Shortlist.** Show about four as complete brands in identical columns, so people compare ideas and not presentation. Keep it simple. Ours got better when we cut the mockup boxes and made the social feed look like the real app. This is the page the founders show each other.

**Polish the winner.** Turn it into a system with rules, not a picture:

- One line that holds everything. Ours is "Falls into place".
- Exact logo geometry, with a reason for each number, drawn by a script. Ours: the base is flat, and each brick above turns six degrees further.
- Versions for each size, down to a browser tab, with minimum sizes, and one for each background.
- Few colors, with jobs and one firm rule. Check contrast.
- Two typefaces that are free to use on the web.
- One way of moving that means something. Ours: a drop means something is finished.
- A voice, shown as "say this, not that".
- **An engine**: a simple recipe that makes endless on-brand things. Ours is any three words on three bricks. If the brand has no engine, keep looking; it is what makes posts, gifts and loading screens easy later.

Export logo files as SVG and PNG, and keep the scripts that made them.

## 4. Brand site

One page, built like a design studio's case study. Study a few first, and borrow the structure, never the ideas.

Order that worked: the promise, the challenge, the strategy in one line, who it is for, logo, motion, the engine (interactive, so people type their own words), color, type, pattern, voice, in the world, in the product, social.

Short copy and huge pictures. Realistic renders and a short logo film are worth the effort, because they get reused in posts and ads. Mark sample names and numbers as samples.

## 5. Brand as code

Code is the source of truth, because agents build the product. A design file is optional.

1. **Read how the app is styled first**, then fit into it. Check open pull requests for overlap.
2. **First pull request: the system, with no visible change.** Color, type and motion tokens; logo, engine and pattern components; and:
   - `docs/brand.md`, a short guide for agents: the idea, where things are, rules, voice, code to copy, how to add a page.
   - One picture of every part, so an agent can see the brand without running the app.
   - A live page with every part, in light and dark.
   - A link to the guide at the top of the agents file (`CLAUDE.md` or `AGENTS.md`), and in the main stylesheet. Link the brand site from the guide.
   - A small test that colors match everywhere and text stays readable.
3. **Second pull request: the outward-facing site.** Headline, home page, about, blog, not found, sign-in, page titles, link previews, icons, readme. Leave the inside of the app quiet.
   - Do the shared parts yourself first: header, footer, fonts, theme. Then, if the founders are happy to use subagents, split the pages between them, with separate files for each and the guide as their brief. Review everything together at the end.
   - Put before and after pictures in the pull request.
4. Expect a last round on words. Offer 10 options for a headline or hero, drawn in place. They may want several: ours now rotate.

## What helped most

- **Many options early, few later.** 9, then 10, then 40 variations of 4, then 4, then 1.
- **Always in context**: feeds, phones, real occasions.
- **Look at every picture yourself** before showing it: big, small, phone, dark mode.
- **A clear pick each round.** Founders often chose something else, but the pick gave them something to push against.
- **Light and dark are separate designs.** If one looks weak, drop it for that page.
- **Only say what is true.** Do not promise what the product can't do yet, and ask before quoting a customer.

## Before launch

Tell the founders about these; do not assume they are done:

- Trademark check on the name and logo. Designing a logo is not clearing it.
- Rules for the audience, such as product safety rules when marketing to children.
- Font and picture licenses.

## References

How studios present a brand:

- [Kallan&Co, Mocha](https://www.kallan.co/work/mocha): challenge, strategy, identity, product; one engine makes everything.
- [Kallan&Co, Steuerbot](https://www.kallan.co/work/steuerbot): one line holds the whole system.
- [Kallan&Co, MyHelsinki](https://www.kallan.co/work/myhelsinki): voice gets its own chapter.
- [IDEO, Cornell Lab of Ornithology](https://www.ideo.com/case-study/cornell-lab-of-ornithology): starts with people and the problem.
- [IDEO, EXOS](https://www.ideo.com/case-study/two-kinds-of-athletes-one-strong-brand): a tool lets the client make their own graphics.
- [Interbrand, LEGO](https://www.interbrand.com/work/lego) and [BP&O's review](https://bpando.org/2024/06/13/2024-lego-rebrand-interbrand-colophon/): study the giant in the category, to know what to stay clear of.

Our own example: [verygoodbricks.com](https://verygoodbricks.com), the result of all five phases.

Use the example for the level of finish, not the look. A new product deserves its own idea.
