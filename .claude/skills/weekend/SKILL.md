---
name: weekend
description: Build this weekend's Saturday and Sunday newsletters from the latest LinkedIn export
disable-model-invocation: true
argument-hint: "[saturday | sunday | sample | --no-export]"
---

Build the weekend's issues. Arguments given: $ARGUMENTS

- No argument: both issues.
- `saturday` or `sunday`: only that issue.
- `sample`: plan with `prepare.py --no-export`, then write the first three papers in Saturday's plan only, saved as `data/private/sample/README.md` with figures beside it. Then run `python scripts/build.py data/private/sample` and stop. Do not run `finish.py`, commit or push.
- `--no-export`: pass it to `prepare.py`.

## 1. Plan

If `papers/` holds PDFs, run `python scripts/paper.py collect` first. Then run `python scripts/prepare.py`. If it stops with an error, tell Rafy what it says and stop. Running it again is safe: once an issue has been started, it keeps the same plan. Skip an issue it reports as finished, and resume one it reports as started.

Report the post counts and estimated minutes, then carry on.

## 2. Research each post

Work through the plan in order. Finish and save each entry before starting the next, so an interrupted run can resume from the file.

For a paper:
1. Get its DOI from the links or the text. Failing that, run `python scripts/paper.py find "title first-author"` and accept a match only if the title and an author agree with the post.
2. Run `python scripts/paper.py get DOI`. It returns authors, affiliations, journal, abstract, license and, when one is available, a PDF path.
3. Read the PDF: abstract, methods, results and conclusions. If the record gives `full_text` instead, read that file the same way; it has no figures, so end the entry with the figure to open in the paper. With neither, use the Undermind batch below, then the abstract. A one-page Elsevier PDF is a preview, never a paper read in full. Never ask Rafy to upload a paper partway through; carry on with what is available.
4. If `already_covered_in` is set, write one line pointing to that issue instead of a full entry.

For anything else (tool, dataset, job, event, opinion), use the post text and check the linked page with WebFetch when it is reachable. Say so if a deadline has passed or a tool is no longer available.

### Undermind batch, for papers without a PDF

Run `paper.py get` for every paper in the issue first, then do this once for all the DOIs that came back with neither a PDF nor `full_text`. Skip it if Undermind is not connected.

1. `list_workspaces`. Use the one titled `Weekend Reads`, or make it with `create_workspace`, so these papers stay out of his research workspace.
2. `lookup_references_by_metadata` with all the DOIs. Check that each title matches.
3. `get_pdf_download_links`. The links expire within minutes, so straight away write them to `data/private/links.json` as `{"doi": "url"}` and run `python scripts/paper.py fetch data/private/links.json`. Never show the links in chat.
4. If a paper is readable in Undermind but the PDF did not save, use `ask_references` for the affiliation, data, method, main results with exact numbers, one stated limitation, and the figures that show the main finding.
5. Undermind mostly holds open-access papers. For anything still missing, use the abstract.

When `ask_references` gives a figure's page and `bbox`, `figures.py crop ... --page P --region TOP LEFT BOTTOM RIGHT` crops it. Undermind having a paper does not make its figures reusable: `figures_allowed` still decides.

If two posts in the plan are about the same paper, write one entry and give it both post markers.

## 3. Figures

**Every paper with a PDF and `figures_allowed: true` gets at least one figure.** Figures are a main reason Rafy reads this. If none of a paper's figures helps, add `<!-- no-figure: reason -->` to the entry. When `figures_allowed` is false, leave figures out and end the entry with one sentence naming the figure to open in the paper and what it shows.

1. `python scripts/figures.py list PDF` shows captions and suggested boxes.
2. Choose the one or two figures that carry the main finding, not study-area maps or workflow diagrams unless they are the finding.
3. `python scripts/figures.py crop PDF N issues/<issue>/figures/<entry>-fig<N>.png`
4. **Look at every crop with Read.** If it is cut off or includes body text, crop again with `--page` and `--box`. Crop only surrounding white space or text, never part of the figure.

## 4. Write

One file per issue: `issues/<issue>/README.md`. Read `format.md` in this skill's folder and follow it exactly.

## 5. Check and publish

1. `python scripts/finish.py <issue> --check`. Fix everything it reports.
2. Compare each number in the issue with its source once more. Correct or remove any you cannot find.
3. `python scripts/finish.py <issue>`. This also builds the styled page and the front page.
4. `git add -A`, then `git status`. Confirm nothing from `data/private/`, `papers/` or `config.local.json` is staged.
5. Commit as `Issue <date>` and push. The weekend notification only finds issues that have been pushed.

Finish with: links to both `index.html` pages, reading time, how many papers have figures and why the others do not, how many papers were read in full, from full text only, and from the abstract, and the DOIs of any without a PDF. If Rafy drops those PDFs in `papers/` later, under any filename, `paper.py collect` sorts them.
