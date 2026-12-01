**The attached files.** Besides this file there are four ZIPs.
- `S6_SERIES_PUBLISH_inputs_cp223.zip` holds:
  - `S6_SERIES_PUBLISH_PROMPT_19.md`, the prompt of the earlier runs of this task. Its sections 0 to 4 describe the series, what
    has been refuted, refined and settled, the publication, the links, our readings and the standard; they apply here. Its
    order of work, its ledger rules and its deliverables are replaced by this prompt.
  - `PAPERS.md`, the map of the five papers: the working version of each, with its SHA-256.
  - `IV_OPEN_ROWS.tsv`, Paper IV's 1,561 open rows at checkpoint 223, each with the step of section 2 that closes it, and
    `III_OPEN_ROWS.tsv`, Paper III's 109.
  - `IV_BUILD_ERRORS.tsv`, `IV_BLANK_LINES.tsv` and `IV_PROOFS_WITH_HEAD.tsv`, what our trial build of checkpoint 223's Paper
    IV found (step 3).
  - `IV_LONGER_REPLACEMENTS.tsv`, the edits of type D12 since checkpoint 205 whose new text is longer than the old one
    (step 6).
  - `S6_PAPER_V4_findings_I_IV.tsv`, the findings of Paper V's run on Papers I to IV.
- `S6_SERIES_PUBLISH_continue_cp117.zip` holds the base files.
- `S6_SERIES_PUBLISH_checkpoint_223.zip` is the newest checkpoint of this task (30 November 2026, 19:11 UTC).
- `S6_PAPER_V4_final.zip` is the final package of Paper V's own run: **Paper V's version 4, complete, is the working version of
  Paper V** (177 pages), with the checks that run added to Paper I.

Section 1 says how to restore them.

# S6_SERIES_PUBLISH: the five S6 papers finished

Writing and checking prompt, 30 November 2026, for GPT-6 Astra (OpenAI), ChatGPT Pro mode: the seventeenth continuation of
S6_SERIES_PUBLISH, from checkpoint 223 of the sixteenth and from Paper V's version 4. File prefix of every deliverable:
`S6_SERIES_PUBLISH`. Written by Claude Opus 5.5 (Anthropic) at effort max.

**The task.** Finish the five papers of the series *The (3,4,∞) family of complex six-spheres*:
- **Paper IV** from the state of checkpoint 223 to its final text and PDF: a source that builds without an error, every pass
  over the whole paper done, the units not yet read brought to the standard, every open error settled, every page read;
- **Paper I,** its version 2; **Paper II** (text final), every point of our reading settled; **Paper III,** its last text change,
  its final build and the reading of all its pages;
- **Paper V:** its version 4 is the working version; what changes in it now is what the final texts of Papers I to IV
  require;
- **the five together:** references, series table, notation, tags, check files, the last builds, the changed pages read;
- **the records** for the repository and the deposit fields.

**What is different from the earlier runs.** On 29 November, in twelve hours, 1,547 more of Paper IV's rows were done (906 of
them rows of units split that day). Between checkpoints 209 and 223, in about seven hours of work on 30 November, 47 more were
done, and its source grew by 4,669 lines. Its open rows say why:

| Paper IV's rows open at checkpoint 223 | Number | What they wait for |
|---|---:|---|
| D14, D23 and structure | 882 | the final build and the reading of its pages |
| references, labels, numbering, programs, front matter (D04, D06, D09, D10, D15-D19, D24) | 468 | one pass each over the whole paper |
| the five units with every type open | 140 | their first reading |
| every other row | 71 | an error or a doubled proof, each in its place |

The earlier runs took the units one at a time and left the build, the passes and the pages to the end, so nearly every row
waited for work that had not begun. Paper V's run, which was organized as this prompt is, finished in four and a half hours.
**The order of section 2 and the rules of section 3 hold wherever they differ from the attached earlier prompt.**

## This prompt may be sent more than once, from any account

Everything you need is attached. Do not search any Library, Space, project or earlier conversation, and do not rely on
any file that is not attached.
- **A newer return:** if a ZIP named `S6_SERIES_PUBLISH_checkpoint_NN.zip` with NN above 223 (or several parts of one), or a
  final package, is attached as well, its files take the place of the files of the same paths. Continue from the state it
  records. If it comes from a run that worked beside the order of this prompt (the sixteenth continuation, going on after
  checkpoint 223), take in from its Paper IV each edit that repairs an error or shortens the text, and record each other edit
  with the reason why it is left out.
- Your first checkpoint is `S6_SERIES_PUBLISH_checkpoint_224.zip`, or one more than the newest attached.
- Record each run of this prompt, with its start time, in the ledger and the report.

## 1. The workspace

- Unpack the base ZIP. Its folder `S6_SERIES_PUBLISH_checkpoint_117/` is the working directory, already merged up to checkpoint
  117; every other base file is at the top level under its own name. Verify it with `python restore_cp117.py` (before the
  overlay), which checks every base file against `BASE_FILELIST.tsv`.
- Unpack checkpoint 223 over that folder: its files take the place of the files of the same paths, and no other checkpoint is
  needed. Check every row of `S6_SERIES_PUBLISH_checkpoint_223_FILELIST.tsv` (size and SHA-256).
- Unpack `S6_PAPER_V4_final.zip` in a folder of its own, check its `S6_PAPER_V4_final_FILELIST.tsv`, and merge it into the working
  directory as its `MERGE.md` says, file by file: Paper V's files take the place of the older ones; its check events, its
  provisional tag, its dependencies, its findings and Paper I's added checks go into the series' tables. Its
  `S6_SERIES_PUBLISH_V.tex` (SHA-256 `3694a684...`) is then the working directory's Paper V.
- Unpack `S6_SERIES_PUBLISH_inputs_cp223.zip` and read `PAPERS.md`.

**The texts.**
- **Paper I:** version 2 starts from `S6_series_I_public_v1.tex` (SHA-256 `e9674156...`), the source published as
  hexagon:2611.00851, version 1.
- **Paper II:** `S6_SERIES_PUBLISH_II.tex` (SHA-256 `106fcde4...`). **Paper III:** `S6_SERIES_PUBLISH_III.tex` (SHA-256 `e396af2d...`).
- **Paper IV:** `S6_SERIES_PUBLISH_IV.tex` of checkpoint 223 (172,181 lines). Its 66 required checks and 8 auxiliary checks are
  done.
- **Paper V:** version 4, above. Published so far: version 3, hexagon:2611.00742.

Our trial builds of 30 November 2026 (pdfTeX, LaTeX 2025-11-01): Papers I (343 pages), II (787), III (705) and V (177) have no
error, no undefined reference, and overfull lines of at most 1.35pt; Paper IV has 1,858 pages and 1,481 error messages (step 3).

## 2. The order of the work

Steps 2 to 7 (Paper IV) and step 8 (Papers I to III) run side by side.

1. **Restore and verify** (section 1). Read section 0 of the attached earlier prompt, checkpoint 223's README, the last sections
   of its report and ledger, and Paper V's `S6_PAPER_V4_report.md`.
2. **Paper IV: what checkpoint 223 had staged** (the ledger's section "Checkpoint 223"): the shared K48/K49 assessment, K65's
   ordinary return B (105 lines replaced by 349), K112's source graph (123 by 396), and the read-only K61/K62 intake.
   - Where one of them found an error in a statement or a proof, make that repair, with its row and its event.
   - The rest only writes out an application again: leave the printed text, and record the decision once.
3. **Paper IV: the build, first.** Make the source compile with pdfLaTeX under a LaTeX kernel of November 2025 or later and under
   your own, until it has no error, no undefined reference or citation and no overfull box above 2pt.
   - Our trial build: 1,481 error messages on 524 source lines; 10 undefined references or citations; 58 overfull lines, 54
     above 2pt, 45 above 10pt, the widest 177pt. `IV_BUILD_ERRORS.tsv` lists them.
   - 847 of the messages come from blank lines inside displayed formulas (437 places, `IV_BLANK_LINES.tsv`), most of them
     before a `\label`. Remove them by program.
   - About 520 come from the 56 proofs whose first words are a run-in head (`IV_PROOFS_WITH_HEAD.tsv`): start such a proof
     so that its head "Proof." stands before the run-in head. After these two repairs 112 messages are left: run-in heads
     inside list items and after other openings of a proof, twelve alignments with an extra tab, and the undefined command
     `\omegaU` (source line 144,182).
   - Nine of the undefined references are keys preceded by a space inside a `\cref` list; the tenth is the citation `KM63`.
   - Break or rearrange each wide display in the source.
   - From here on the source always compiles: build after every batch of edits.
4. **Paper IV: the passes over the whole paper.** Each pass goes once through the whole source, with the register's search words
   and by reading the places they and your own reading find; it makes every repair, logs each with its old and new text, and
   then closes that type's rows in every unit at once, with one entry of evidence for the pass.
   - **References (D18, D17):** the bibliography sorted and in one style, with publisher data, DOIs and arXiv versions; no
     entry without a use; each citation with its statement and page, opened at the source.
   - **Labels (D04, D06, D10):** every reference resolves to a numbered statement of this paper, of the series, or of published
     work; no run label, prompt item, private document or machine header.
   - **Numbering (D19):** equations numbered by section in order of appearance.
   - **Programs (D09):** what a computational step computes, from which inputs, with which result, stated in the text; each
     program cited once, in the programs table as plain text, under section 0.3 of the attached earlier prompt. A program that
     is lost is said to be lost, with what replaces its result.
   - **Front matter (D15, D24, D16):** the abstract, section 1 (main theorems, outlines, known and new, methodology,
     organization) and the statement titles, so that they say what the paper now proves and in which order; the series
     table as in Papers I, II and V (finding V4-DEP-SERIES-TABLE).
   - **Provenance:** each provenance claim, three ways (section 4.1 of the attached earlier prompt).
5. **Paper IV: the five units with every type open:** `the-series-and-this-paper`, `night:P3F.1`, `night:P3K.38`, `night:P3K.76` and
   `iv:correction:P3F.25`. Read each whole, once, for all types together, and repair what you find; their rows then close
   together, one entry of evidence for each unit.
6. **Paper IV: the 71 other rows** (`IV_OPEN_ROWS.tsv`, step 6): D12, D13, D25, D26, D27, D20 to D22 and the rest.
   - **Errors first** (D25, D26, D27): each refuted step replaced by a proved one, each statement's scope made exact, every
     use of it in the five papers rechecked.
   - **D12, one statement and one proof.** A row of this type is about a result stated twice, or a proof given in full
     twice. It is closed by keeping the better copy, deleting the other, and citing the kept one with the substitution: the
     maps that are not identities, the hypotheses checked, the conclusion. A passage that applies an earlier result is not
     a second proof, however much of that result's calculation it recalls: it stays, and its row closes with that reason.
   - **A repair of type D12 shortens the paper.** Where the only replacement is longer than the passage, the passage stays.
   - **`IV_LONGER_REPLACEMENTS.tsv`:** 102 edits of type D12 since checkpoint 205 replaced passages by longer ones, 4,663
     lines more in all. For each, compare the two texts: where the old one is right and complete, put it back with every
     correction made since (the defects table holds it); where the new one repairs an error or states something the old one
     lacked, keep it, and cut from it every identity map, every inverse that is evident, and every datum that the cited
     result already fixes.
   - **K111** (`iv:open:K111:original_auxiliary_arrays`) states a problem that is open because the original arrays are
     lost: the paper says once what is missing, what is proved without it, and what would be needed.
7. **Paper IV: the final pages.** Build the paper. Render every page to an image and read every page, against the register and as
   a mathematician would: each page once, the pages shared among the workers in consecutive ranges.
   - Log the reading in `S6_SERIES_PUBLISH_reading_IV.md`: page, what was found, how it was repaired.
   - Repair, build again, and read again the pages whose image changed; the other pages keep their reading.
   - Then close D14, D23 and the structure rows in every unit, with the reading as their evidence. Where the reading shows
     that a section stands in the wrong place or is too long to find one's way in, move it or divide it, and read the
     pages this changes.
8. **Papers I, II and III.**
   - **Paper I, version 2:** the six findings of Paper V's run on Paper I (`S6_PAPER_V4_findings_I_IV.tsv`, the rows V4-I-...):
     five make a citation, a proof or a scope explicit; `V4-I-030M-LOOP-SIGN` corrects a false sentence (the sign of the
     positive loop). Read each statement and its proof, check the proposed correction by your own derivation, make the change,
     and recheck every use in the five papers. Then what section 0.2, item 1, of the attached earlier prompt asks: the links of
     its section 0.3, the notation of Cited result 23.10, and D26, D27 and every later defect type, applied to the whole
     text. The note for version 2: plain text, at most 2,000 characters.
   - **Paper II:** every row of `CLAUDE_READING_FINDINGS_PAPER_II.tsv` (P1-P23, T1-T4; section 0.7 there) settled and logged
     under its id; D26, D27 and every later type applied to the whole text; the defects table completed (each row's pages in
     the old and the new PDF, its final review status).
   - **Paper III:** P4 of our reading and the finding V4-DEP-SERIES-TABLE (the common series table); its 109 open rows
     (`III_OPEN_ROWS.tsv`): the 6 D18 and 2 D04 rows in the source, then its final build and the reading of every page, shared
     as in step 7, with which the 58 D14 and 43 D23 rows close; its five open provenance claims.
9. **Paper V.** Start from version 4. Recheck each row of `S6_PAPER_V4_dependencies.tsv` whose cited statement changed after
   checkpoint 219 (its SHA-256 is in the row); give the provisional tag V4-001 its permanent tag, with every alias kept; print the
   final numbers of Papers I to IV. Extend the note for version 4 by what changed. If nothing else needs a change, nothing else
   changes.
10. **The five together.**
    - Cross-references regenerated from labels and tags in all five; the series table and one notation sheet for the five; tags,
      check files and the series consistency check; the models' names (section 0.8, item 1, of the attached earlier prompt).
    - The check events merged: the series' own, Paper V's run's, our readings' (section 4.3 there).
    - A last reading of the first part (abstract to §1.6) of the five.
    - Build the five under both kernels, with the typesetting check, and read every page whose image changed against its last
      read version.
11. **The records.** For each paper with a version to be deposited: `S6_SERIES_PUBLISH_records_<P>.tsv` (section 0.3 there), the
    check file, and the deposit fields in the form of `HEXAGON_METADATA_V_public_v3.json`. `REPOSITORY_SYNC.md`, paper by paper:
    the final source and PDF with their SHA-256; each program and output file that the paper's programs table names, with its
    path and SHA-256; what of the records page's section must change; each file of earlier checkpoints that the final state
    supersedes. Push nothing and link no commit yourself: the repository and the deposits are ours.

Write the files from the start and extend them as you go, so that an interruption loses little.

## 3. How the work is done

- **One pass closes its rows everywhere.** A criterion that belongs to a pass, to the build or to the pages is never
  assessed unit by unit. When the pass is done, its rows close in all units and sub-units together, the rows of a parent
  with those of its parts.
- **The record of an edit is its row in the defects table, and the record of a check is its row in `CHECK_EVENTS.tsv`.** There
  is no capture of inputs, no producer and checker program for an edit, no replay, no frozen proposal, no hash ledger, no
  list of prior records and no reading receipt. The old text, the new text and the reason are the record.
- **The reading is of the mathematics.** A repair is checked by reading the proof it stands in and the statements it cites,
  once, and by recomputing what it computes. Nothing else is reread for it.
- **The papers do not grow.** An edit adds text only where a proof has a gap, a statement has no exact scope, or a
  definition is missing. An application of a result names the result, the substitution, and what has to be checked; it
  does not write out maps that are identities, inverses that are evident, or derivatives that nothing uses.
- **Work in parallel** where places are independent: Paper IV beside Papers I to III, the passes side by side, the pages in
  ranges.
- **Checks stay.** Every rewritten proof is read against the proof it replaces (section 4.2 of the attached earlier prompt),
  every computation in a rewritten proof is recomputed by a new program, and the events are recorded. No check is shortened.

## 4. The standard

- **The series' standard.** Sections 3 and 4 of the attached earlier prompt apply to the five papers as written there, with
  section 3 above. Known results are cited with exact locators (statement and page), not re-proved.
- **Proofs.** Every new result of a paper is stated with its complete proof in that paper; proved results and results with
  an open step stand in separate parts.
- **Tags.** Every tag stays the same and is never reused.
- **Check events.** For every statement, record its check events in CHECK_EVENTS.tsv: statement id, date, who (model,
  effort, run), type (targeted proof check / independent re-proof / computation or formal certificate / used and rechecked
  in this run / carried as background without fault found / refuted, with the refined statement's id), outcome. Give each
  event the type of what happened, neither more nor less.
- **Models and authorship.** Every model is named with its effort setting. §1.5 of each paper and the deposit fields add this
  run: GPT-6 Astra (OpenAI), ChatGPT Pro mode, 30 November 2026 and after. The papers name no person as an author or
  contributor.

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

**The main question** of this prompt is the five papers in their final texts and PDFs. **The open rows** of the ledger are: the
1,561 rows of `IV_OPEN_ROWS.tsv` and the 109 of `III_OPEN_ROWS.tsv`; the messages of Paper IV's build until it is clean; the pages
of Papers III and IV, and the changed pages of Papers I, II and V, not yet read; the six findings on Paper I; the rows of
`CLAUDE_READING_FINDINGS_PAPER_II.tsv` not yet settled; each defect type from D26 on for each of Papers I and II; the rows of
step 9; each item of step 10; the provenance claims, the deposit fields and the records, until they are written and checked. A
row that reaches its done state has changed status.

1. **Done** means:
   - every open row is closed;
   - the five papers build clean under both kernels, pass the typesetting check, and have been read as steps 7, 8 and 10 say;
   - every change against the attached texts is logged with its reason;
   - the report lists every error found in the mathematics and how it was settled, and Paper IV's lines and pages before
     and after.
2. **Not acceptable:**
   - any sentence that records the production process;
   - a reference that does not resolve for a reader of the five papers and the cited literature;
   - a program path, file name, check count or option inside a statement or proof;
   - a result stated or proved twice;
   - a passage made longer without a gap, a scope or a definition that needed it;
   - a statement, hypothesis, number or proof step changed without the change being recorded and justified;
   - a model named without its effort;
   - an outline, a sample, or some of the papers in place of all five.
3. **Finished** only when the work is done in the sense of point 1. Keep working until then: do not stop because the
   remaining work is large, because a paper looks presentable, or because much has already been written.
   - If the session itself ends first (the environment stops you, not your choice), the first line of
     `S6_SERIES_PUBLISH_report.md` reads INCOMPLETE, and the ledger shows the state reached for every open row.
   - The same attachments with your newest checkpoint added will continue the work (top of this prompt).
   - Never present such a return as complete.

## What to deliver

One ZIP, `S6_SERIES_PUBLISH_final.zip`, holding:
- `S6_SERIES_PUBLISH_I.tex` to `S6_SERIES_PUBLISH_V.tex` and their PDFs;
- `S6_SERIES_PUBLISH_defects_I.tsv` to `_V.tsv` (their rows so far, continued) and the extended `S6_DEFECT_REGISTER.csv`;
- `S6_SERIES_PUBLISH_reading_I.md` to `_V.md`, `S6_SERIES_PUBLISH_unit_progress.tsv`, and the records tables
  `S6_SERIES_PUBLISH_records_<P>.tsv`;
- `S6_SERIES_PUBLISH_provenance_checks.tsv` and the programs that recomputed the counts;
- `S6_SERIES_PUBLISH_inventory.csv`, `S6_SERIES_PUBLISH_tags.tsv` (the same tags), and `S6_SERIES_PUBLISH_checks_I.md` to `_V.md`,
  each statement with its check events, its uses and used-by lists and its back-links;
- `S6_SERIES_PUBLISH_notation_sheet.md` and `S6_SERIES_PUBLISH_references.bib`, every entry marked verified or unverified;
- `CHECK_EVENTS.tsv`, `PROGRESS_LEDGER.md` and `OPEN_DECISIONS.md`;
- `S6_SERIES_PUBLISH_deposit_fields.md`: for each paper its title, abstract, comments, the provenance statement (opening with
  the sentence "Text: AI-authored; none of it was written by a human. The submitter takes responsibility for the veracity of
  the text.", then how the paper was produced and how it was checked, with the counts recomputed from the final
  `CHECK_EVENTS.tsv`), the subject, cross-lists, MSC codes and tags, licence CC0 1.0, and the notes for Paper I's version 2 and
  Paper V's version 4;
- `REPOSITORY_SYNC.md` (step 11);
- `S6_SERIES_PUBLISH_report.md`, giving: every error found and how it was settled; each pass, what it looked for, found and
  changed; the replacements put back or shortened (step 6), with the lines saved; each finding and reading row with what was
  done; every change against the attached texts, with its reason; the references opened; the counts of the typesetting check
  before and after;
- `code/`: every program you wrote or ran for a computation in a paper or for a check, with its output.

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
  - Each has a new name, `S6_SERIES_PUBLISH_checkpoint_NN.zip`, with `NN` counting up from 224, or from one more than the
    newest attached checkpoint.
  - Never overwrite, rename or delete an earlier checkpoint.
  - Save checkpoints once every 45 minutes and at no other time: none after a page, part, section or paper.
- **What.**
  - **Self-contained apart from the attached files.** A checkpoint is one ZIP holding every deliverable in its current
    version, every other file of your own work that the next step needs, and a file list with the size and SHA-256 of
    each file. It holds what changed over the base files, checkpoint 223 and Paper V's package; those and your newest
    checkpoint alone restore your workspace. The working folders of earlier runs (`agents/`) are not copied into it.
  - **Left out:** the base files, checkpoint 223's and Paper V's files themselves, earlier checkpoints, archives, copies
    and diffs of derived files, copies and extracted text of published works, and rendered page images (keep only an image
    that shows a problem in our own papers that the report discusses).
  - It is never a JSON file, a recovery file, a summary, or an export of the newest pages only.
  - Each checkpoint zip holds the current deliverables and documentation; earlier checkpoints are not copied into it.
- **Size.** Keep every checkpoint ZIP, and the final ZIP, under 500 MB. If one would be larger, save it as several ZIPs
  of under 500 MB each, `S6_SERIES_PUBLISH_checkpoint_NN_part<k>.zip`, the file list in the first part.
