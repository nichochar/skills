---
name: domain-naming
description: "Find an available .com for a new business, product or project. Researches the market, generates names on two tracks (exact-match search phrases and brandable names), checks every one against Vercel's registrar, and presents only registrable domains with prices and the case for each track. Use whenever the user needs a domain, a product or company name, or asks whether a name is available. For expiring, dropped or aged domains bought for their history, use aeo-domain-scout."
metadata:
  tags: [Design]
---

# Domain naming

Deliver a short list of .com domains the user can register today, from two angles: phrases people already search for, and names worth building a brand on. Research both every time, even when one looks like the obvious winner, and then say which you would pick.

Two rules have no exceptions:

- **Never show an unavailable domain.** Every domain in your answer must have come out of `scripts/check.py` in this session. If the check cannot run, say why and stop there; do not hand over unchecked names.
- **Never buy.** Do not call a registrar's buy endpoint or run any other purchase command. The user registers the name.

## 1. Research

Work out from the request and project what the product does, who buys it and how they will find it. Ask only if you cannot tell what is being named. Then look up:

- **Search language.** The words buyers type, from search results, autocomplete, forums and competitor pages. Google Ads Keyword Planner settles which wording wins, so use an export if the user has one, or offer them the shortlist of phrases to run through it. Without data, write "volume unknown". Never estimate a number.
- **The shelf.** The names of the 10 or so closest competitors, and the pattern they share. Brand candidates should not fit that pattern.

Fill in Placek's diamond, one line each: what winning looks like, what we have to win, what we need to win, what we need to say. Then choose how the name should sound (fast, full, calm, reliable) before writing any names.

## 2. Generate

Aim for 400 or more brand candidates per pass, plus every sensible exact-match phrase. Most will be taken, so a list of 30 clever names usually comes back empty.

### Exact-match track

Use phrases people actually type: the head term, long-tail versions, problem phrases ("why is my..."), and use-case, audience or location modifiers. Keep the searchers' word order and wording. The brand rules below do not apply here, but the phrase must still read clearly as one string.

Be honest about what this track buys. The benefits are instant clarity, relevance in ads and search listings, and anchor text that naturally contains the phrase. The ranking benefit is close to nil: Google says keywords in the domain [have "hardly any effect"](https://developers.google.com/search/docs/fundamentals/seo-starter-guide) and runs [a system](https://developers.google.com/search/docs/appearance/ranking-systems-guide) that stops exact-match domains getting too much credit. The costs are a generic brand and a name that caps the product if it grows.

A keyword domain can also redirect into the brand domain. That suits ads, print and defensive ownership. It does not pass on rankings the keyword domain never earned.

### Brand track

Read [references/lexicon.md](references/lexicon.md) for the generation methods, sound symbolism and how much of each list tends to survive. Where it disagrees with the rules below, these rules win.

1. **Surprising for the niche, with meaning behind it.** Names that are exactly what you would expect for the category get rejected. Each name needs a story you can tell in one line.
2. **Common words only.** Say it once on a podcast and a listener can type it. Rejected: conn, docent, lamson, erlang, cue (is it q or cue?).
3. **Obvious word boundaries.** Check every junction for another way to split it. asperthedocs fails because the eye reads "asper" first. itsinthedocs, didthishelp, withcitations and formkoi pass.
4. **No doubled letter at a junction.** docssay and formmoat fail.
5. **Short, but clear beats short.** Seven to ten letters is the sweet spot. Up to about thirteen is fine for a recognizable phrase.
6. **No bare category word.** form-something or chat-something sits on the same shelf as every competitor. A category word inside a phrase is fine (didthishelp, withcitations).
7. **Real words beat coined ones.** Single English words and obvious two-word compounds are taken, so spend candidates on surprising phrases and less obvious compounds. Coined names are a minority of the list and must still pass rule 2.
8. **Mascot compounds work.** A plain word near the product plus a short, warm real word (koi, wren, moth, otter) gives a brand and a logo.

## 3. Check availability

Write candidates one per line in a scratch file, with spaces between words. The script uses the spaces to find junctions, then joins the words. Run it from this skill's directory:

```bash
python3 scripts/check.py --brand < brand.txt    # drops doubled junctions and names over 13 letters first
python3 scripts/check.py < exact.txt            # exact-match phrases, no brand rules
printf '%s\n' {ver,cert}\ {haven,wick} | python3 scripts/check.py --brand   # prefix-by-suffix matrix, in bash or zsh
```

It uses Vercel's public registrar API, which needs no account or token, and prints only registrable names with the price, the term it covers and the renewal price. Counts of everything else go to stderr. `ABOVE STANDARD` marks a premium name or a price above the extension's normal rate. Some extensions have a minimum term, such as two years for .ai. A nonzero exit means some names were not checked; fix the cause and rerun them.

Vercel also reports a name as unavailable when it could not confirm it, so a run with almost nothing available is worth repeating once.

If too few good names survive, generate another pass from different angles rather than lowering the bar. Do not pad the shortlist.

## 4. Vet the finalists

For each name you plan to present:

- Reread it joined up and look again for wrong splits, unfortunate readings, and sound-alike spellings.
- Search the web for the name plus the category. Drop it if an active company in the same or a neighboring market uses it, or something close. This is a quick screen, not trademark clearance, so tell the user to do that before investing in the brand.
- Check the Wayback Machine for past use. Drop names with a spam, adult or scam history.
- Apply the competitor test: if a rival launched with this name tomorrow, would it worry you?

Run `check.py` on the final list again just before you answer if other work has happened since the first check.

## 5. Present

Lead with your pick and why. Then show each track as a table of its best options, up to about eight brand names and five exact-match phrases:

- **Brand:** domain, one-line story, why it works, main risk, registration and renewal price.
- **Exact match:** domain, the search phrase, evidence of demand (with source, or "volume unknown"), who currently ranks, registration and renewal price.

After the tables, compare the two for this particular business: the opportunity in each, what each gives up, and whether to go with brand, exact match, or brand plus a redirecting keyword domain. Weigh how customers will arrive. Search and ads favor clarity. Word of mouth, repeat use and expansion favor a brand.

Prices are Vercel's. The user can register at any registrar, and others may charge less. Call out any price marked above standard. Include one or two names that may feel uncomfortable and say why they are there, since a list everyone likes is probably bland. State how many names were checked and how many were available.

If a strong direction turned out to be taken, describe the direction without naming the domain, and mention the usual ways round it: add a prefix, use another extension such as .ai, or budget roughly \$15k to \$30k for an aftermarket purchase. Stick to .com unless the user chooses otherwise (`--tld ai`). If they ask about one specific domain, answer plainly whether it is available.

---

Source: Sean (seanmor5), [https://gist.github.com/seanmor5/9ddcf55037f4bda2f3ccd0b805878ecd](https://gist.github.com/seanmor5/9ddcf55037f4bda2f3ccd0b805878ecd)
