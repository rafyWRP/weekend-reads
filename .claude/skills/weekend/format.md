# Issue format

```markdown
# Weekend Reads - Hydrology, AI, and Science: Saturday, December 26, 2026

42 min read

## New This Week

### 1. Plain title that says what the item is about
<!-- post: https://www.linkedin.com/feed/update/urn:li:activity:123 -->
<!-- doi: 10.1029/2024ms004415 -->
<!-- type: paper -->

> **21 of 23** gauges where the new model beat the old one

**Jane Doe and colleagues from Example University published a paper in *Water Resources Research* (2026) on how X affects Y.**

**Summary.** Why the question matters and what was unknown. Then the data or study area, and what the authors did.

**Findings.** The main result first, with numbers and units. Then the second and third results, and what explains them.

A second findings paragraph when the paper has more to say: where the result does not hold, how groups or sites differ, what the figure shows.

**Caveat.** One limitation the paper states or its numbers show. Leave this line out if there is none.

![What the figure shows, in words](figures/01-fig3.png)

*Figure 3 from Doe et al. (2026). One sentence on what to notice. License: CC BY 4.0.*

[Paper](https://doi.org/...) · [Code](https://...) · [LinkedIn post](https://www.linkedin.com/...)

## Keep up this week

### 20. ...
```

## Headings

- Take the title and the two section names from `config.json` (`title`, `new_section`, `backlog_section`). Under the title put only `<minutes> min read`; `finish.py` corrects the number.
- Entry titles state the finding or the news in under 12 words, not the paper's own title.

## Entries

- Number entries straight through both sections, in the plan's order.
- The comment lines are required for the checker. Leave out the `doi` line when there is no DOI. `type` is one of `paper`, `data`, `tool`, `job`, `event`, `news`, and sets the entry's color.
- **Key number:** the `>` line holds the one number a reader should remember, in bold, then under 15 words saying what it is. Take it from the paper, never from the LinkedIn post, and pick a number that supports the entry's title. It can be a count, percentage, date or deadline. Leave the line out if nothing fits; do not force one.
- **Opening sentence for a paper:** who, from where, published in which journal (year), on what. Use the first author and their affiliation from the paper. If the affiliation is not in the paper or its record, leave it out.
- **Opening sentence for anything else:** who released, announced or is hiring for what. Then two or three sentences on what it does and who it is for.
- **Length for a paper read in full: 350 to 500 words**, about 120 to 170 in Summary and 170 to 260 in Findings. A reader should come away knowing what was done, what was found and how far to trust it, without opening the paper. Fill the length with results and explanation, not repetition. `finish.py` rejects entries under 350.
- From the abstract alone: 120 to 180 words, ending with "Based on the abstract." Never pad it.
- Other items: 60 to 120 words.
- Preprints: say "posted a preprint" in the opening sentence.

## Language

- Write for a hydrologist who is not a specialist in that paper's topic. Define an acronym the first time each issue uses it, except common ones (NSE, KGE, LSTM, GRACE, CAMELS).
- Short, direct sentences in the active voice. Findings before method detail.
- Your own words. No copied abstract sentences, no hype ("groundbreaking", "novel"), no emoji.
- Write your own figure captions.
