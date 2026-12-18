# Course-specific essay coaching data

Start with the [source index](courses.csv) to find a published application essay or personal statement. For model development use [train.jsonl](train.jsonl) and keep [eval.jsonl](eval.jsonl) separate. The [practice table](practice.csv) joins to the index by ID. It contains **fictional excerpts and original critiques** written for this project. No university reviewed these critiques. They are not transcripts or paraphrases of the linked essays.

## Coverage

60 distinct source and locator pairs across 21 institutions, including all eight Ivy League universities. There are 31 US examples and 29 UK statements. The subject column describes academic context and can be broader or narrower than a degree. For example, the Harvard economics record lists the author's major, while the essay itself explores an editorial choice. A UK essay can serve several universities. Each is counted once. This is a sample, not a catalogue of every degree.

| Institution | Cases | Subjects and source links |
| --- | ---: | --- |
| Harvard | 4 | [Philosophy and Computer Science](https://us.macmillan.com/books/9781250127563/50successfulharvardapplicationessays5thedition/) · [Visual and Environmental Studies](https://us.macmillan.com/books/9781250127563/50successfulharvardapplicationessays5thedition/) · [Economics](https://us.macmillan.com/books/9781250889720/50successfulharvardapplicationessays6thedition/) · [History of Science](https://us.macmillan.com/books/9781250889720/50successfulharvardapplicationessays6thedition/) |
| Yale | 5 | [Migration policy](https://blog.collegevine.com/yale-university-essay-examples) · [Philosophy of mind and AI](https://blog.collegevine.com/yale-university-essay-examples) · [Education policy](https://blog.collegevine.com/yale-university-essay-examples) · [Biomechanics](https://blog.collegevine.com/yale-university-essay-examples) · [Biomedical engineering](https://blog.collegevine.com/yale-university-essay-examples) |
| Princeton | 2 | [Aerospace engineering](https://blog.collegevine.com/princeton-university-essay-examples) · [Genetics and bioethics](https://blog.collegevine.com/princeton-university-essay-examples) |
| Columbia | 4 | [Mechanical engineering](https://blog.collegevine.com/columbia-essay-examples) · [Cancer epidemiology](https://blog.collegevine.com/columbia-essay-examples) · [Psychology](https://blog.collegevine.com/columbia-essay-examples) · [Slavic languages and cultures](https://blog.collegevine.com/columbia-essay-examples) |
| Brown | 2 | [Neuroscience and ethics](https://blog.collegevine.com/ivy-league-essay-examples) · [Linguistics](https://essaysthatworked.com/essay-library/9) |
| Cornell | 3 | [Orthopedic biomechanics](https://blog.collegevine.com/ivy-league-essay-examples) · [Engineering and cardiovascular health](https://essaysthatworked.com/essay-library/76) · [Game design](https://essaysthatworked.com/essay-library/201-since-seventh-grade-ive-been-obsessed) |
| Dartmouth | 2 | [Immunology and protein engineering](https://essaysthatworked.com/essay-library/39-i-see-myself-nestled-under-the-wooden) · [Biomedical engineering](https://essaysthatworked.com/essay-library/186) |
| Penn | 4 | [Criminology and neuroscience](https://blog.collegevine.com/upenn-essay-examples) · [Political journalism](https://blog.collegevine.com/upenn-essay-examples) · [Nursing](https://blog.collegevine.com/upenn-essay-examples) · [Networked information systems](https://blog.collegevine.com/upenn-essay-examples) |
| MIT | 1 | [Electronics](https://blog.collegevine.com/mit-essay-examples) |
| Stanford | 1 | [Literature](https://blog.collegevine.com/stanford-essay-example/) |
| Johns Hopkins | 3 | [Human rights and cultural studies](https://apply.jhu.edu/hopkins-insider/research-as-an-echo-to-storytelling/) · [Mathematics](https://apply.jhu.edu/hopkins-insider/how-hopkins-will-help-me-become-a-better-mathematician/) · [Chemistry research](https://apply.jhu.edu/hopkins-insider/pursuing-my-passion-in-research/) |
| Oxford | 11 | [Economics and Management](https://www.studential.com/personal-statement-examples/economics-and-managementeconomics-personal-statement) · [Philosophy Politics and Economics](https://www.studential.com/personal-statement-examples/politics-philosophy-economics-ppe-personal-statement-1) · [Law](https://www.studential.com/personal-statement-examples/law-personal-statement-example-78) · [Medicine](https://www.studential.com/personal-statement-examples/medicine-personal-statement-example-70) · [History](https://www.studential.com/personal-statement-examples/history-personal-statement-example-oxford-university) · [Ancient and Modern History](https://www.studential.com/personal-statement-examples/history-ancient-and-modern-personal-statement-example-1) · [Mathematics](https://www.thestudentroom.co.uk/university/personal-statements/mathematics/mathematics-13) · [Engineering](https://www.studential.com/personal-statement-examples/engineering-personal-statement-example-19) · [Physics and Philosophy](https://www.studential.com/personal-statement-examples/physics-and-philosophy-personal-statement) · [Chemistry](https://www.studential.com/personal-statement-examples/chemistry-personal-statement-9) · [Computer Science](https://www.studential.com/personal-statement-examples/computer-science-personal-statement-example-49) |
| Cambridge | 6 | [Economics and statistics](https://www.studential.com/personal-statement-examples/economics-statistics-personal-statement-example) · [Land Economy](https://www.studential.com/personal-statement-examples/land-economy-personal-statement-example-cambridge-university) · [Natural Sciences](https://www.studential.com/personal-statement-examples/chemistry-natural-sciences-personal-statement-example) · [Physical Natural Sciences](https://www.studential.com/personal-statement-examples/physics-maths-personal-statement-example-1) · [Engineering](https://www.studential.com/personal-statement-examples/engineering-personal-statement-25) · [English literature](https://www.studential.com/personal-statement-examples/english-personal-statement-example-mature-student) |
| LSE | 2 | [Mathematics and Economics](https://www.studential.com/personal-statement-examples/mathematics-and-economics-personal-statement-example-2) · [Accountancy and management](https://www.studential.com/personal-statement-examples/accountancy-and-management-personal-statement) |
| UCL | 3 | [Computer Science](https://www.thestudentroom.co.uk/university/personal-statements/computer-science/computer-science-48) · [Architecture](https://www.studential.com/personal-statement-examples/architecture-personal-statement-example-4) · [Natural Sciences](https://www.studential.com/personal-statement-examples/natural-sciences-personal-statement) |
| Imperial College London | 1 | [Mechanical Engineering](https://www.studential.com/personal-statement-examples/mechanical-engineering-personal-statement-example-2) |
| Warwick | 2 | [Business and Management](https://www.studential.com/personal-statement-examples/business-and-management-personal-statement-35) · [Mathematics](https://www.studential.com/personal-statement-examples/mathematics-personal-statement-9) |
| Bath | 1 | [Mechanical Engineering](https://www.studential.com/personal-statement-examples/mechanical-engineering-personal-statement-example-5) |
| York | 1 | [Computer Science](https://www.studential.com/personal-statement-examples/computer-science-personal-statement-example-1-0) |
| Bristol | 1 | [Computer Science](https://www.studential.com/personal-statement-examples/computer-science-personal-statement-40) |
| King's College London | 1 | [Economics](https://www.studential.com/personal-statement-examples/economics-history-personal-statement) |

## Reading the evidence

For a numbered locator, find that essay number on the linked page. A publisher excerpt number indicates its order on the page. The other locators identify a single statement, a transfer essay or an Essays That Worked (ETW) entry. Check the original source for context. Some pages use historical course titles or older prompts.

| Evidence | Rows | Meaning |
| --- | ---: | --- |
| official | 3 | University-published transfer examples with committee comments |
| collection | 4 | Publisher’s Harvard collection with a listed major |
| reported | 5 | Third-party site lists the school under accepted institutions |
| sample | 19 | School-specific teaching example, outcome unknown |
| offer | 8 | Author reports an offer from the indexed university |
| degree | 7 | Profile lists a degree there. Application outcome not independently verified |
| choice | 13 | University listed among application choices. No offer inferred |
| applicant | 1 | Author reports feedback from the institution. No offer inferred |

The basis field distinguishes a listed major (profile), a stated academic direction (interest), a subject present in the writing (theme) and the subject of a UK application (statement). A field mentioned in a response does not establish the student's eventual degree. No admission has been independently authenticated. Four ETW records also appear in the original observations table. See prior_id for those links. The three Hopkins transfer pieces also appear in the reader guide. Do not sum collections as independent applicants.

## US and UK guidance

For US supplements, identify the task before recommending campus-specific detail. For UK applications, follow the [current UCAS guide](https://www.ucas.com/applying/applying-to-university/writing-your-personal-statement/the-new-personal-statement-for-2026-entry) and [Oxford application advice](https://www.ox.ac.uk/admissions/undergraduate/applying/guide-for-applicants/ucas-application). Older continuous statements are reading examples. From 2026 entry, UCAS uses three responses covering subject motivation, preparation through education and preparation outside education. Each needs at least 350 characters, with 4,000 total including spaces. Treat the responses as one application across choices. Do not import a US “Why us?” ending.

## Training and evaluation

```sh
python3 scripts/build_courses.py
```

The builder validates the two CSV files and recreates both JSONL files offline. It includes only the educational context, the subject, a fictional practice passage and its critique. It excludes source observations, URLs, admission outcomes, school names as labels and original student writing. The split reserves Yale, Cambridge and Bath for evaluation. The other 18 universities supply 48 training cases. Order within each split follows courses.csv.

For a baseline, give the model just the user turn of each evaluation record. Score whether the reply identifies evidence, offers a subject-relevant improvement and avoids invented facts. Give one point for each, then compare against the same prompts after training. Accept multiple reasonable answers. Keep the evaluation answers and practice table out of training and retrieval during testing. This public, small, AI-generated set is for experimentation. Results cannot establish real-world validity or admissions outcomes. Review it with human readers before using it for consequential feedback.

Original coaching material is under the project MIT license. Linked essays remain with their owners. The index grants no permission to train on source text. Include full student submissions only with documented authorization and appropriate privacy review. No model weights are included or updated.
