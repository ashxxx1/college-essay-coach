# College Essay Coach

A college admissions essay coach with a **six-reader admissions board** built into every substantive essay review. Find what makes an essay memorable, stress-test its weak lines, and get concrete, prioritized changes without losing the applicant's voice. The coach also interviews, brainstorms, compares versions, trims and helps draft where the applicable rules permit.

**[Open the standalone skill](https://raw.githubusercontent.com/ashxxx1/college-essay-coach/main/SKILL.md)** · **[Download the full project](https://github.com/ashxxx1/college-essay-coach/archive/refs/heads/main.zip)** · [Committee case studies](references/reader-guide.md)

## The six-reader admissions board

Supply a complete essay or revised draft and the coach automatically runs six distinct editorial perspectives. You can also explicitly request `$college-essay-coach board` or select **43**.

| Reader | What it challenges |
| --- | --- |
| 1. Exhausted admissions reader | Is the opening worth continuing? Does its promise pay off? |
| 2. Cliché hunter | Which lines could appear unchanged in thousands of essays? |
| 3. Professor in your intended field | Does the essay show genuine curiosity, reasoning and intellectual depth where relevant? |
| 4. Scholarship and evidence reviewer | Are claims, personal agency, achievements and impact supported? |
| 5. Bored peer | Where does attention drift? Is the writing natural, engaging and memorable? |
| 6. Dean / synthesis reader | Do the earlier objections, prompt fit, evidence and overall narrative point to a revision or readiness? |

**What you receive:** six evidence-based simulated review statuses (Keep reading, Revise, or Not applicable where justified), a strongest line to preserve, a prioritized repair list quoting weak passages, concrete revision guidance, and a final readiness assessment. On each revision, the board runs again and tracks resolved, partial or still-open objections, plus new regressions. It does not invent reasons to criticize a strong essay.

Reviewers are simulated editorial lenses, not genuine admissions officials, and their judgments are not admissions predictions. The board respects institution-specific authorship rules and requests such as proofreading-only. It never invents experiences, achievements or evidence. Inspired by [Tiny Paper Guy’s admissions-board reel](https://www.instagram.com/reel/DfI49B9ArMV/).

## Start here

Attach SKILL.md to a chat and say **Use the attached instructions. Show the menu.** If installed in a compatible client, use `$college-essay-coach menu`. A prompt alone in a new chat without access to the file cannot load this project.

[Explore 43 options and a worked draft](references/options.md) · [Structured tasks and 34 source notes](dataset/workflows.json)

- **Discover** — 1 `menu`, 2 `prompt`, 3 `interview`, 4 `stories`, 5 `angles`, 6 `choose`
- **Write** — 7 `write`, 8 `personal`, 9 `why-school`, 10 `why-major`, 11 `community`, 12 `short`
- **Craft** — 13 `outline`, 14 `open`, 15 `bridge`, 16 `deepen`, 17 `end`, 18 `voice`
- **Revise** — 19 `review`, 20 `weaknesses`, 21 `revise`, 22 `reset`, 23 `trim`, 24 `compare`
- **Check** — 25 `facts`, 26 `focus`, 27 `school-check`, 28 `proof`, 29 `portfolio`, 30 `final`
- **Formats** — 31 `ucas`, 32 `uc`, 33 `transfer`, 34 `scholarship`, 35 `activities`, 36 `context`
- **Specialist** — 37 `sop`, 38 `history`, 39 `update`, 40 `roommate`, 41 `policy`, 42 `practice`, 43 `board`

Try these with your own materials.

> 43. Run the full board on my essay. Quote the weak lines, tell me why they fail, and give me a ranked repair list. Do not rewrite the entire essay.

> 3 + 7. Interview me one question at a time, then write a complete practice essay using only my answers. Stay under 250 words.

> 26 + 21 + 30. Keep the opening. Put my choices at the center, remove unnecessary numbers, and check every part of the prompt. Limit 150 words.

> 22. Start over with a different angle. Keep the facts and leave out the framing I rejected.

For live applications, include the school, cycle, exact prompt, limit and your notes. The coach checks the rules and helps within them. The package provides instructions and reference data. It does not train a model or install itself.

### Offline tools

Run from the project folder with Python 3.9+. The helper displays instructions and checks plain text lengths locally. Use the application portal for the final count.

```sh
python3 scripts/coach.py menu
python3 scripts/coach.py write
python3 scripts/coach.py board  # displays the board instructions
python3 scripts/coach.py --file draft.txt --words 150
python3 scripts/coach.py --file activity.txt --chars 150
python3 scripts/coach.py --ucas one.txt two.txt three.txt
python3 scripts/coach.py --check
```

## Find examples by university and subject

[Browse 90 cases at 36 universities](dataset/README.md) · [Source index](dataset/courses.csv) · [72 training pairs](dataset/train.jsonl) · [18 evaluation pairs](dataset/eval.jsonl)

The source index links to published essays and distinguishes reported offers from applications and illustrative examples. The model-ready files use original fictional excerpts with critiques. For a subject-specific review, attach the course index and practice table alongside SKILL.md. Four cases overlap with the earlier Ivy index.

[Business application guide](references/business.md) · [Search the dataset locally](dataset/README.md#find-a-relevant-case)

The guide links 22 university-hosted sources across the US, UK, Canada and Singapore. It covers business case submissions, personal profiles and how to check claims about revenue, growth and research. These readings are separate from the US and UK essay index.

## What a review looks like

> **Sample draft** — “We opened the library on Saturdays. I changed the sign-up sheet so volunteers could choose shorter shifts. Our attendance doubled.”

| Reviewer | Illustrative result |
| --- | --- |
| Exhausted reader | Keep reading — the direct opening sets up a concrete activity. |
| Cliché hunter | Keep reading — the shorter-shift detail is specific rather than interchangeable. |
| Professor | Not applicable — no intended field or academic prompt was supplied. |
| Scholarship / evidence | Revise — “Our attendance doubled” does not establish whose attendance or why. |
| Bored peer | Keep reading — the actual change to the sign-up sheet is easy to picture. |
| Dean / synthesis | Revise — clarify the key result without inventing causality; prompt fit is unknown. |

**Keep:** the sentence about shorter shifts. It shows the applicant’s contribution.

**Repair:** clarify whether the figure describes volunteers or visitors, the period measured and whether the change can be linked to the new schedule. If the relationship is uncertain, report the observations separately. A revised version should be re-reviewed against this same set of objections.

This example is fictional. See [review scenarios](references/review-tests.md) for ways to check the coach.

## How to use the skill

1. [Download the ZIP](https://github.com/ashxxx1/college-essay-coach/archive/refs/heads/main.zip) and unzip it. Open the folder containing `SKILL.md`.
2. In a private AI chat that accepts files, attach [SKILL.md](SKILL.md). For detailed examples, also attach [reader-guide.md](references/reader-guide.md) and [readings.md](references/readings.md). For numerical comparisons, include [observations.csv](references/observations.csv). If attachments are unavailable, paste the contents of SKILL.md before the prompt.
3. Copy the prompt below, replace the brackets and include your draft or factual notes. In a new chat, attach the instructions again unless your assistant has saved the skill.

### Copy-paste prompt

```text
Read the attached SKILL.md and use College Essay Coach for this task.
If you cannot read the skill, tell me before reviewing my essay.

School and program: [name]
Application cycle and applicant type: [year, first-year or transfer]
Exact essay question: [paste the full question]
Limit: [number of words or characters]
Task: [review, revise, compare drafts, brainstorm, or draft from notes]
Draft or verified personal notes: [paste here or attach]

Check the applicable authorship rules before helping. Run the six-reader
admissions board on my draft, with individual simulated review statuses.
Quote weak lines, explain the issues and prioritize concrete repairs. Tell me
what to keep and what the reader would remember. Check the exact prompt and
word or character limit. When I submit a revision, rerun all six lenses and
track resolved, remaining and new issues. Give an optional editorial score
only when useful; never estimate admission odds from an essay.
Preserve my voice. Ask about missing facts instead of inventing them.
Only rewrite if I request it and the rules permit it. Check the final length.
```

### Using a skill-aware assistant

If your assistant supports local skills, put the unzipped folder in its documented skills directory and name the folder `college-essay-coach`. Keep `SKILL.md`, `dataset/`, `agents/`, `references/` and `scripts/` together. Select **College Essay Coach** in the assistant’s skill picker if available. In assistants that support dollar-sign shortcuts, start your request with `$college-essay-coach`. If the skill is unavailable, use the attachment method above.

### More prompts to try

> Read my 150-word supplement alongside my personal statement. Where do they repeat each other? Tell me what to keep, what to cut and what question I still need to answer. Do not rewrite it.

> Compare these drafts for voice, evidence and reflection. Pick the stronger version and explain the tradeoff.

> Help me find three angles in my notes. Check the target school's writing rules first. Where drafting is allowed, write a working draft using only facts I supplied.

The board complements the five editorial scoring criteria: prompt fit, evidence, insight, voice and structure. A score is optional. No score predicts admission. Never post private drafts to a public issue or commit.

## What's behind the feedback

- [Foundational readings](references/readings.md) and the [admissions guide](references/reader-guide.md) link 61 distinct sources. The newer guide includes 32 readings and 11 Johns Hopkins student essays with published committee comments. These cases are separate from the Ivy-linked sample.
- The review connects claims to evidence, considers context, flags unsupported inferences and checks whether each part of the prompt has been addressed. The coach adapts to current authorship rules. Where a college restricts AI use, follow those limits even if a sample prompt asks for more.
- [Essay index](references/observations.csv) contains 100 source-linked records, one original editing suggestion per record and 1,300 numeric measurements. It includes personal statements and supplements. There are no full essays in this repository.
- [Measurement code](scripts/measure.py) runs offline with standard Python 3.9+. It does not send a draft anywhere. The assistant you choose may have its own data policies.

```sh
python3 scripts/measure.py --check
python3 scripts/measure.py ~/draft.txt
```

## How to interpret the sample

| Source | Rows | Basis for inclusion |
| --- | --- | --- |
| The Harvard Crimson, sponsored editions | 1–39 | Published as successful Harvard essays. Numbers refer to the readable entries in page order. |
| Gen and Kelly Tanabe, *50 Successful Ivy League Application Essays* | 40–63 | Only entries with an Ivy university named in the author heading. The locator is the linked chapter number. |
| PrepMaven | 64–78 | School acceptance lists accompanying individual pieces |
| Essays That Worked (ETW) | 79–100 | Individual accepted-school labels. The number identifies the essay page. |

One school is recorded per piece. Harvard 45, Princeton 20, Brown 9, Cornell 7, Penn 7, Dartmouth 5, Columbia 4 and Yale 3. Authors can recur. The count is of texts, not independent applicants. The sources report admissions or affiliations. We have no independent admissions records, no unsuccessful sample and no evidence that an essay caused admission. The three independent teaching guides are separate from this count.

The analysis used the available essay bodies, excluding reviews, navigation, promotional text and marked pull quotes. Titles within bodies can remain. Six-word sequence overlap was checked across the sample to screen for duplicates. Page formatting, transcription errors and source changes can affect counts. Original texts are not redistributed. To check a row, follow its URL, isolate the essay, save it as plain text and use the measure function in the script.

Each record has 13 numeric observations excluding its ID. These are a regex token count, question mark count and 11 counts using the exact English word lists in the script. Contractions use the part before the apostrophe. Indicators can overlap and have ambiguous meanings. For instance, “felt” can describe a texture or an emotion. Counts do not measure authenticity or quality. They are not 1,300 independent examples or admissions rules. The script compares per-100-token rates within two groups, up to 300 tokens (7 texts) and longer (93). Use the application portal for official length checks.

## Contributing

For a correction, give the row number or reading and a public source. Submit original coaching notes only. Do not submit student writing, identifying records or proprietary material. Run the check before proposing data changes.

[MIT](LICENSE) covers original project materials. Linked works remain with their respective rights holders. This independent project has no university affiliation.
