**The attached files.** Besides this file there are three ZIPs.
- `S6_PAPER_V4_inputs.zip` holds three files:
  - `S6_SERIES_PUBLISH_PROMPT.md`, the prompt of the run that is finishing Papers I to IV of the series (the series
    run). It is attached for its sections 0 to 4: they describe the series, what has been refuted and settled, and the
    standard that this prompt applies to Paper V. Its tasks, its order of work, its deliverables and its checkpoint
    names are the series run's, not yours.
  - `PAPERS.md`, the map of the five papers and of how your workspace fits theirs.
  - `PAPER_I_CHECK_COUNTS.tsv`, Paper I's results with their checks (section 2, step 10).
- `S6_SERIES_PUBLISH_continue_cp117.zip` holds the base files.
- `S6_SERIES_PUBLISH_checkpoint_219.zip` is the series run's newest checkpoint (30 November 2026, 16:09 UTC), with the
  current state of Papers I to IV.

Section 1 says how to restore them.

# S6_PAPER_V4: Paper V of the S6 series gone over with the current Papers I to IV, and its version 4

Writing and checking prompt, 30 November 2026, for GPT-6 Astra (OpenAI), ChatGPT Pro mode. File prefix of the package:
`S6_PAPER_V4`. Written by Claude Opus 5.5 (Anthropic) at effort max, at the user's request of 30 November 2026.

**The task.** Take Paper V of the series *The (3,4,∞) family of complex six-spheres*, published on Hexagon as
hexagon:2611.00742 in version 3, and adjust it to the current work of Papers I to IV:
- every result of Papers I to IV that V uses, rechecked against its current statement;
- every refuted or refined statement of the series, checked for a use in V;
- every defect type found in Papers I to IV, applied to V's whole text;
- V's references, series table, notation and links brought into line with Papers I to IV;
- V's text brought to the standard that Papers I to IV now meet;
- V's version 4 written, built, read page by page and recorded.

**Then Paper I's checks:** every result of Paper I that has fewer than three recorded checks gets them (section 2,
step 10).

The Paper V part is step 3 of section 5 of the series prompt, with Paper V's part of its step 4, done now in a run of its
own: the series run, in another chat, is finishing Paper IV at the same time. **Change the text of Paper V only.**
Papers I to IV are the series run's: what you find in them goes to it as findings. Your final package goes to the series
run, which takes your Paper V and your Paper I checks into its five-together step instead of doing that work again.

## This prompt may be sent more than once, from any account

Everything you need is attached. Do not search any Library, Space, project or earlier conversation, and do not rely on
any file that is not attached.
- **A newer return of this run:** if a ZIP named `S6_PAPER_V4_checkpoint_NN.zip` (or several parts of one), or
  `S6_PAPER_V4_final.zip`, is attached as well, its files take the place of the files of the same paths in your folder
  `S6_PAPER_V4/`. Continue from the state it records, and number your next checkpoint NN+1.
- Otherwise your first checkpoint is `S6_PAPER_V4_checkpoint_01.zip`.
- Record each run of this prompt, with its start time, in the ledger and the report.

## 1. The workspace and the five papers

**Restore.**
- Unpack the base ZIP. Its folder `S6_SERIES_PUBLISH_checkpoint_117/` is the series' working directory, already merged up
  to checkpoint 117; every other base file is at the top level under its own name.
- Unpack checkpoint 219 over the folder `S6_SERIES_PUBLISH_checkpoint_117/`. Its files take the place of the files of
  the same paths; it holds the series run's whole state over checkpoint 117, so no other checkpoint is needed.
- Verify: run `python restore_cp117.py` in the unpacked base, which checks every base file against
  `BASE_FILELIST.tsv`. Then check every row of `S6_SERIES_PUBLISH_checkpoint_219_FILELIST.tsv` (size and SHA-256).
- Unpack `S6_PAPER_V4_inputs.zip` and read `PAPERS.md`.
- Work in a folder of your own, `S6_PAPER_V4/`, beside the series' working directory. Never write into the series'
  working directory.

**Organize your workspace so that it fits the papers at once** (`PAPERS.md` gives the layout).
- `S6_PAPER_V4/` is an overlay of the series' working directory: Paper V's files under the series' own names at the
  same relative paths (`S6_SERIES_PUBLISH_V.tex` and its PDF, `S6_SERIES_PUBLISH_defects_V.tsv`,
  `S6_SERIES_PUBLISH_checks_V.md`, `S6_SERIES_PUBLISH_records_V.tsv`, `S6_SERIES_PUBLISH_reading_V.md`), and this run's
  own tables under the prefix `S6_PAPER_V4_`.
- `S6_PAPER_V4/papers/` holds the five current texts side by side, `I.tex` to `V.tex`, with `PAPERS.md`, so that every
  reference between them can be followed at once. It is for your reading and goes into no ZIP you return.
- Your final package then unpacks over the series' working directory as it stands. Its `MERGE.md` says, file by file,
  what the series run does with it: which files take the place of the series' files, and which tables it merges into
  its own (the dependencies, the provisional tags, the register additions, the findings on Papers I-IV, the check
  events, Paper I's checks).

**The texts.**
- **Paper V:** `S6_series_V_public_v3.tex` (SHA-256 `f3df943202095a7a...`), the source of version 3 as published, with its
  deposit form `HEXAGON_METADATA_V_public_v3.json`. Version 4 starts from this file.
  `S6_series_V_public_v2.tex` and `S6_SERIES_PUBLISH_checkpoint_117/S6_SERIES_PUBLISH_V.tex` are earlier states: read
  them only to trace a change.
- **Paper I:** `S6_series_I_public_v1.tex`, published as hexagon:2611.00851, version 1. V cites Paper I by this
  numbering. The series run writes I's version 2 later; it changes notation and links, not numbering (series prompt,
  section 0.2, item 1).
- **Paper II:** `S6_SERIES_PUBLISH_checkpoint_117/S6_SERIES_PUBLISH_II.tex`. Its text is final.
- **Paper III:** `S6_SERIES_PUBLISH_checkpoint_117/S6_SERIES_PUBLISH_III.tex`, done except its final build.
- **Paper IV:** `S6_SERIES_PUBLISH_checkpoint_117/S6_SERIES_PUBLISH_IV.tex` after the overlay, from checkpoint 219
  (SHA-256 `8dec87b1007ee197...`, 169,803 lines).
  - The series run is still finishing it, so its statements can change after checkpoint 219.
  - Take checkpoint 219's text as current.
  - Record every IV statement that V uses by its tag, with the SHA-256 of its statement text at checkpoint 219
    (section 2, step 2), so that a later change of IV is found at once.

**The series' records.**
- In the merged folder:
  - `S6_SERIES_PUBLISH_checks_I.md` to `_V.md`: each statement's check events, uses and used-by lists;
  - `S6_SERIES_PUBLISH_tags.tsv`, `S6_SERIES_PUBLISH_inventory.csv` and `S6_SERIES_PUBLISH_notation_sheet.md`;
  - `S6_DEFECT_REGISTER.csv`;
  - `S6_SERIES_PUBLISH_defects_I.tsv` to `_IV.tsv`, and Paper V's own `S6_SERIES_PUBLISH_defects_V.tsv`, its rows so far.
- From checkpoint 219: `S6_SERIES_PUBLISH_report.md`, `PROGRESS_LEDGER.md`, `CHECK_EVENTS.tsv` and `OPEN_DECISIONS.md`.
  They hold every refutation, refinement, new defect type and settled question that the series run recorded up to
  30 November 2026, 16:09 UTC.
- At the top level of the base:
  - `V_READING_NOTES_20261120.md`, our page-by-page reading of Paper V as first deposited;
  - `citation_fixes.json`, `RECORDS_page_20261123.md` and `REPOSITORY_PROGRAM_PATHS.txt`;
  - `S6_SERIES_GRIND_PROMPT.md`, whose sections 4.4 and 5 the series prompt refers to;
  - the literature folders.

## 2. The order of the work

1. **Restore and verify** (section 1). Read checkpoint 219's README, the last sections of its report and ledger, and
   section 0 of the series prompt: what has been refuted, refined and settled in Papers I to IV, and how.
2. **V's uses of Papers I to IV, mapped.**
   - Find every use from V's text: `\SRef` and every other reference to Papers I-IV, the series table of §1.1, and the
     proofs. Then from the series' records: the uses lists of `S6_SERIES_PUBLISH_checks_V.md`, `S6_SERIES_PUBLISH_tags.tsv`
     and `S6_SERIES_PUBLISH_inventory.csv`.
   - Write them to `S6_PAPER_V4_dependencies.tsv`, one row per use, with:
     - V's statement and line;
     - the cited paper, number and tag;
     - the cited statement's current number and text in its current paper, and the SHA-256 of that text;
     - its state: unchanged, renumbered, reworded, changed in substance, refuted or refined.
   - The series run uses this table to regenerate V's references and to find later changes of Paper IV.
3. **Every use rechecked against the cited statement as it now stands.**
   - First the chain from IV 2.54 through IV 2.52 and III 5.23, 5.21 and 5.15 to II 13.23 and II 13.24 (series prompt,
     section 0.2, item 3); then every other use.
   - Where a cited statement changed, check that V's use of it still holds.
   - Where it does not, repair V's statement or proof, check the repair as section 4.2 of the series prompt says, and
     record the change, its reason and a check event.
   - Papers I-IV are not yours to change. An error you find in them goes into `S6_PAPER_V4_findings_I_IV.tsv` (paper,
     statement, tag, what is wrong, the evidence) for the series run, and V's use of that statement is settled in V.
4. **Every refuted or refined statement of the series, checked for a use in V:** 02S8, 02S9, 02KS, the D27 instances,
   02Y6, 02XE, the K107 domain error (series prompt, section 0.0.2), the counterexample of unit K91 to a printed
   condition in Paper IV, and every other refutation recorded up to checkpoint 219. Look for them in its report, its
   ledger, its `CHECK_EVENTS.tsv` (events of type "refuted, with the refined statement's id") and `OPEN_DECISIONS.md`.
   Each use found is settled as in step 3.
5. **Every defect type found in Papers I to IV, applied to V's whole text.**
   - First D25, D26, D27 and every later type recorded up to checkpoint 219; then every type of the register again on
     each part of V that changed.
   - Log each instance in `S6_SERIES_PUBLISH_defects_V.tsv`, continuing its rows: type, location in version 3 and in
     version 4 (statement number or section, and page), old text, new text.
   - A further kind of defect that you meet in V becomes a new row of the register, numbered after the series'
     highest and marked as found in this run, for the series run to apply to Papers I-IV.
6. **V brought into line with Papers I to IV.**
   - Every reference to Papers I-IV by paper and current number: I by its published numbering; II, III and IV by their
     current texts. Generate each reference from its tag through `S6_PAPER_V4_dependencies.tsv`.
   - The series table of §1.1, as it stands in the current Papers I-IV.
   - The notation of the series' notation sheet.
   - §1.2-§1.6 and the further results, updated wherever a use or a result changed.
   - The links and the printed commit as section 0.3 of the series prompt says, for Paper V: the records page through
     `\SsixRecordsPage`, at `RECORDS.md#paper-v`; the commit through `\SsixRepositoryCommit`
     (`a02f2eacf5a8c3db7cf8cdfcdba50c0002ee91c7`); programs named as plain text. With them,
     `S6_SERIES_PUBLISH_records_V.tsv`.
7. **V's text to the standard of sections 3.2-3.5 of the series prompt, which Papers I to IV now meet,** with the
   items of "Paper V specifically" in section 3.4. No compendium label, run label or prompt item survives in the text.
8. **Build and read.**
   - V is one self-contained `.tex` file that builds with pdfLaTeX on a current TeX Live, with no shell escape. Build it
     under a LaTeX kernel of November 2025 or later as well as under your engine.
   - Pass the typesetting check (below).
   - Read every page whose image changed, and the first part (abstract to §1.6) whole, against the register, as a
     reader would. Log the reading in `S6_SERIES_PUBLISH_reading_V.md`: page, what was found, how it was fixed.
   - Repair what the reading finds, build again, and read again the pages whose image changed.
9. **The deposit fields of version 4,** in the form of `HEXAGON_METADATA_V_public_v3.json`, in
   `S6_PAPER_V4_deposit_fields_V.md`:
   - title, abstract and comments;
   - the provenance statement, opening with the sentence "Text: AI-authored; none of it was written by a human. The
     submitter takes responsibility for the veracity of the text.", then how the paper was produced and how it was
     checked;
   - subject, cross-lists, MSC codes, tags, and licence CC0 1.0;
   - the note for version 4: plain text, at most 2,000 characters, saying what changed and why.

   Check every provenance claim three ways (series prompt, section 4.1), with the counts recomputed by a program from
   the series' `CHECK_EVENTS.tsv` at checkpoint 219 together with this run's events.

If V needs no change, it stays as published, and the report says so with the list of what was checked.

10. **Then Paper I's checks.** A result is checked three times when three separate checks of it are recorded, each of
    type targeted proof check, independent re-proof, or computation or formal certificate.
    - `PAPER_I_CHECK_COUNTS.tsv` lists Paper I's 239 current theorems, propositions, lemmas, corollaries and
      counterexamples with the checks recorded up to checkpoint 219. 62 have fewer than three: 11 have none, 51 have
      two. Verify the counts first, against `CHECK_EVENTS.tsv` and the inventory.
    - Give each of them the checks it lacks, the main theorems and the results they rest on first, by the method of
      section 4.2 of the series prompt: derive each step from the statement and the results it cites, writing your
      derivation before you read the printed step, then compare; recompute every computational step with a new program
      by a different method.
    - Each added check is a separate check: another method, or another instance that has not seen the first one's
      derivation. Settle every disagreement.
    - Record each check as a check event, and the whole work in `S6_PAPER_V4_paper_I_checks.md`: for each statement,
      what was derived or recomputed, by which method, and the outcome.
    - Paper I's text is the series run's and is not changed here. An error found goes into
      `S6_PAPER_V4_findings_I_IV.tsv`, with its correction and a check event of type "refuted, with the refined
      statement's id", for Paper I's version 2. A use of that statement in V is settled in V, as in step 3.

Write the files from the start and extend them as you go, so that an interruption loses little.

## 3. The standard

- **The series' standard.** Sections 3 and 4 of the series prompt apply to Paper V as written there, with this run's
  file names. Known results are cited with exact locators (statement and page), not re-proved (section 3.4 there).
- **Tags.** Every tag stays the same and is never reused. Do not create permanent tags, criteria numbers or Q-numbers:
  the series run is writing them now. A new statement in V gets a provisional tag (`V4-001`, `V4-002`, ...), listed in
  `S6_PAPER_V4_new_tags.tsv` with its statement; the series run assigns its permanent tag.
- **Check events.** For every statement, record its check events in CHECK_EVENTS.tsv: statement id, date, who (model,
  effort, run), type (targeted proof check / independent re-proof / computation or formal certificate / used and
  rechecked in this run / carried as background without fault found / refuted, with the refined statement's id),
  outcome.
  - Give each event the type of what actually happened, neither more nor less: a use you re-read against the current
    statement is "used and rechecked in this run"; a step you re-derived before reading it is a targeted proof check.
  - This run's `CHECK_EVENTS.tsv` holds this run's events only, in the columns of the series' table, so that the series
    run can merge it.
- **Models and authorship.** Every model is named with its effort setting. §1.5 and the deposit fields add this run:
  GPT-6 Astra (OpenAI), ChatGPT Pro mode, the run S6_PAPER_V4 of 30 November 2026 and after. The paper names no person
  as an author or contributor.

## What the outcome must be

**Never stop to ask: decide it yourself, record it, continue.** No one reads this chat while you work, and no answer
will come. Do not stop to ask questions, to propose exceptions or to wait.
- Where these instructions do not settle a case, or two of them seem to conflict, or a case falls outside a rule that
  limits what you may use or change, decide it yourself by the purpose of the task stated at the top.
- Record the case, the options, your decision and its reason in `OPEN_DECISIONS.md`, apply the same decision to every
  case of the same kind, and go on.
- A checkpoint is not a stopping point: after each checkpoint, go on with the work where you left it. The task ends
  only when the outcome stated in this prompt is met.

**The rule that governs everything below: push.** The work is to settle the questions, not to describe them. Give most
of the time to the hardest item, the main question first. Partial results (cases proved, reductions, computations, the
smallest undecided instance) are steps you write down and then build on; they never finish an item. When an approach
stalls, take the next one: a different method; a reduction to a theorem you find, open and check; a larger or smarter
search for a counterexample; a stronger statement that implies the item; a weaker one that it implies, which you then
push up. Do not deliver while an item is undecided and an untried approach remains. A gap in a proof is an undecided
step: mark it and attack it; never paper over it, and never present a proof with a gap as a proof.

**Progress check at three hours** (the user's rule of 13 November 2026, amended on 17 November 2026). After about three
hours of work, and every hour after that, review the work against a dated ledger (`PROGRESS_LEDGER.md`, in every
checkpoint): every open row with its status, and for each main question its current gate (the strongest proved
reduction). Movement means only an open row changing status, or a main question proved to reduce to a strictly smaller
gate; an open row is a row open at the previous review, so a row that opened again and closed again between two
reviews is not movement. Restating the same gate, side results that leave every gate as it was, and packaging are
not movement. After two consecutive reviews without movement, stop that work, write the final package with every
item's state, and deliver it; this check takes precedence over the sentence above about untried approaches.

**The main question** of this prompt is Paper V's version 4, in line with the current Papers I to IV and to their
standard; after it, Paper I's results each checked three times. **The open rows** of the ledger are:
- each use of Papers I-IV in V not yet rechecked;
- each refuted or refined statement not yet checked for a use in V;
- each defect type not yet applied to V's whole text;
- the references, the series table, the notation and the links, each until it is in line;
- each section of V not yet at the standard of section 3;
- V's build, until it is clean;
- each page whose image changed and is not yet read;
- the deposit fields, until written and checked;
- each result of Paper I with fewer than three checks.

A row that reaches its done state has changed status.

1. **Done** means:
   - every open row is closed;
   - V's version 4 is built, passes the typesetting check and has been read as step 8 says;
   - every change against version 3 is logged with its reason;
   - every result of Paper I has three recorded checks, and every disagreement is settled;
   - the report lists every error found and how it was settled.
2. **Not acceptable:**
   - any sentence that records the production process;
   - a reference that does not resolve for a reader of the five papers and the cited literature;
   - a program path, file name, check count or option inside a statement or proof;
   - a result stated or proved twice;
   - a new result without its complete proof in V;
   - a statement, hypothesis, number or proof step changed without the change being recorded and justified;
   - a model named without its effort;
   - any change to the text of Papers I-IV;
   - an outline, a sample, or part of V in place of all of it, or some of Paper I's 62 results in place of all.
3. **Finished** only when the work is done in the sense of point 1. Keep working until then: do not stop because the
   remaining work is large, because the paper looks presentable, or because much has already been written.
   - If the session itself ends first (the environment stops you, not your choice), the first line of
     `S6_PAPER_V4_report.md` reads INCOMPLETE, and the ledger shows the state reached for every open row.
   - The same attachments with your newest checkpoint added will continue the work (top of this prompt).
   - Never present such a return as complete.

## What to deliver

One ZIP, `S6_PAPER_V4_final.zip`, holding:
- `S6_SERIES_PUBLISH_V.tex` and its PDF: Paper V's version 4, from `S6_series_V_public_v3.tex`;
- `S6_SERIES_PUBLISH_defects_V.tsv`, `S6_SERIES_PUBLISH_reading_V.md` and `S6_SERIES_PUBLISH_records_V.tsv`;
- `S6_SERIES_PUBLISH_checks_V.md`, each of V's statements with its check events, its uses and used-by lists and its
  back-links;
- `S6_PAPER_V4_dependencies.tsv`, `S6_PAPER_V4_findings_I_IV.tsv` and `S6_PAPER_V4_new_tags.tsv`;
- `S6_PAPER_V4_paper_I_checks.md` (step 10);
- `MERGE.md` (section 1);
- `S6_PAPER_V4_register_additions.csv`: the register rows added in this run, in the register's columns;
- `S6_PAPER_V4_deposit_fields_V.md`;
- `S6_PAPER_V4_provenance_checks.tsv` and the programs that recomputed the counts;
- `CHECK_EVENTS.tsv`, `PROGRESS_LEDGER.md` and `OPEN_DECISIONS.md`;
- `S6_PAPER_V4_report.md`, giving:
  - every error found in V and how it was settled;
  - every use of Papers I-IV and its outcome;
  - every change against version 3, with its reason;
  - Paper I's checks: the counts before and after, and every disagreement and how it was settled;
  - the references opened;
  - the counts of the typesetting check before and after;
- `code/`: every program you wrote or ran, with its output.

**No copies of sources in any ZIP you return.** No ZIP you return holds an unchanged copy of an attached file, or a
copy or plain text extraction of another author's paper, book or scan. We have the attached files; for a source you
fetched yourself, record the citation, the address, the SHA-256 and the pages used. Whatever this task asks you to
deliver (transcriptions, translations, editions, notes, programs, figures) always goes in.

## If the execution environment fails

**If the execution environment fails.** A failed or unavailable environment does not end the task. Retry at intervals
for as long as this session lasts, without writing recovery text into the conversation. When the environment is back,
restore your work from your newest checkpoint, redo what you had done after that checkpoint, and continue to the end.
Do not write files out as text instead: the work reaches us only through checkpoint ZIPs and the final ZIP.

**Typesetting check.** Every PDF you deliver is published as it is. Before you deliver one, read its build log:
- no overfull box may stick out by more than 2pt, whether a diagram, a display or a line of text;
- no font may be missing; no reference or citation may be undefined.

Fix each problem in the source (scale or split a wide diagram, break a wide display, let a line break, load the font)
and compile again. Then render pages to images and look at them: every page that had an overflow, and the pages of
your page-by-page reading. Give the counts before and after in the report.

**Checkpoints.**
- **When.** Save a checkpoint ZIP once every 45 minutes of work, as a file of this conversation that can be downloaded.
  - Each has a new name, `S6_PAPER_V4_checkpoint_NN.zip`, with `NN` counting up from 01, or from one more than the
    attached checkpoint of this run.
  - Never overwrite, rename or delete an earlier checkpoint.
  - Save checkpoints once every 45 minutes and at no other time: none after a page, part, section or step.
- **What.**
  - **Self-contained apart from the attached files.** A checkpoint is one ZIP holding every deliverable in its current
    version, every other file of your own work that the next step needs, and a file list with the size and SHA-256 of
    each file. The attached files and your newest checkpoint alone restore your workspace.
  - **Left out:** the base files and checkpoint 219's files themselves, earlier checkpoints, archives, copies and diffs
    of derived files, copies and extracted text of published works, and rendered page images (keep only an image that
    shows a problem in Paper V that the report discusses).
  - It is never a JSON file, a recovery file, a summary, or an export of the newest pages only.
  - Each checkpoint zip holds the current deliverables and documentation; earlier checkpoints are not copied into it.
- **Size.** Keep every checkpoint ZIP, and the final ZIP, under 500 MB. If one would be larger, save it as several ZIPs
  of under 500 MB each, `S6_PAPER_V4_checkpoint_NN_part<k>.zip`, the file list in the first part.
