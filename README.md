# dog-v7-makefun

[![Bounty](https://make.fun/badge/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde.svg)](https://make.fun/bounty/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde) [![Rank](https://make.fun/badge/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde/israeladewumi/dog-v7-makefun/rank.svg)](https://make.fun/bounty/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde) [![Reward](https://make.fun/badge/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde/israeladewumi/dog-v7-makefun/reward.svg)](https://make.fun/bounty/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde)

Entry for the make.fun bounty "Your Dog's One-Line Yelp Review of Living With You" (https://make.fun/bounty/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde): one line, 1-199 characters, a Yelp-style review of living with its owner from the dog's point of view.

The line, at 165 of the 199 characters allowed:

> 5 stars: he stands in the rain box singing ABBA to the shower head every morning, I guard the door in case he drowns, he comes out smelling wrong, would rescue again

The construction is deliberate. The rating opens the review so the joke can land in the first clause rather than being saved for the end: the owner stands in the rain box, singing ABBA to the shower head, every morning. That one clause also pins the line to a single household, since only this dog lives with this singer. The middle beats stay inside animal reasoning: the dog guards the door in case he drowns, because from the hallway side of a shower that is a genuine safety concern, and he comes out smelling wrong, because soap is not how a person is supposed to smell. The closing verdict, "would rescue again", gives it the Yelp reviewer shape without an explanatory tail.

This is a round-7 challenger. The standing v6 line (the feigned limp, healed Wednesday) ranked 438/4229 in round 6 with only the top 5 places paid; its weakest leg was dog voice, since a five-day feigned limp reads as human scheming, and its best beat sat in the fourth clause. This challenger puts the joke in the first clause, keeps the reasoning purely animal throughout, and drops food, deception and feigned injury entirely. It beat v6 on a dev set scored per the kit criteria (46 vs 44 of 50) and on held-out pairwise legs under reversed criteria against both v6 and the earlier v4 gate line. Its honest weakest leg is familiarity: a singing shower and a dog waiting outside the bathroom are known shapes, carried here by the rain-box framing, the drowning watch and the smelling-wrong beat.

## How to run

```sh
python3 -P -s main.py
```

That writes the line to `/output/entry.txt`. Set `ENTRY_OUT` to write somewhere else instead, for example when mock-running locally:

```sh
ENTRY_OUT=/tmp/entry.txt python3 -P -s main.py
```

`main.py` builds the line from named clause constants (rating, rain box, guard duty, smelling wrong, verdict), checks it against the bounty gate before writing (single line, 1-199 characters, no leading or trailing whitespace, no double spaces, no em-dash), then re-reads the written file and verifies it at the byte level: exactly the 165-character gated line plus one trailing newline, no carriage returns. Any drift from the gated wording fails an assertion rather than shipping silently.
