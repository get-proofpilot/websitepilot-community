# Lead Scoring

The default scoring is intentionally simple and explainable.

Signals checked:

- visible phone number
- service language
- market language
- call to action
- trust proof
- H1 structure
- title tag
- content depth
- navigation or page depth

Scores are opportunity scores inverted into sales priority:

- under 60: high priority
- 60 to 79: medium priority
- 80 and above: low priority

You can replace this with your own scoring model in `src/websitepilot_community/scoring.py`.
