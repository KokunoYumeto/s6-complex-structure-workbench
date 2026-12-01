# What is here

The deliverables of the run S6_SERIES_PUBLISH (GPT-6 Astra, ChatGPT Pro mode), final package of 1 December 2026, 12:40 UTC, with the prompt of its last continuation (`PROMPT.md`). The five papers as deposited are in [`papers/`](../../papers/README.md); this folder keeps the run's own state.

- `S6_SERIES_PUBLISH_final_FILELIST.tsv` is the run's own list of its 1,211 files with sizes and SHA-256 values; all of them agreed with the package.
- The run's report begins with INCOMPLETE for one documentary reason: 10,507 entries of Paper II's edit register name pages of earlier PDF editions that the run no longer had. The papers are complete.
- These registers are compressed (gzip); the SHA-256 values are those of the unpacked files:

| File | Bytes unpacked | SHA-256 |
|---|---:|---|
| `PROGRESS_LEDGER.md.gz` | 7,847,204 | `c0c028d1cc2ac604ebb84bef0db4467bde8681eec98df556c0e3fe26412d5c3d` |
| `S6_SERIES_PUBLISH_defects_I.tsv.gz` | 8,396,554 | `d7f26e8da9572b2b8ecee9b0eb600afda89fa9e76879b11e5da4ba4edc1e0049` |
| `S6_SERIES_PUBLISH_defects_II.tsv.gz` | 47,131,231 | `4a80805aa3cbb2ac3360667bb90f6767e55de77e955a39aac6edd039bc024eb5` |
| `S6_SERIES_PUBLISH_defects_III.tsv.gz` | 18,711,159 | `fd2d9a493df69426b1ceacea0b4033696368d820a013de9c0047a52cd89666fd` |
| `S6_SERIES_PUBLISH_defects_IV.tsv.gz` | 70,171,508 | `4502154620ca4e5fa90de719f8892b3b042de6b3ee0660dd62e519b1befcc16b` |
| `S6_SERIES_PUBLISH_inventory.csv.gz` | 27,087,279 | `95c7cfdfa4030bffb67f534eaab57b710699f0b65adadc31f67ffe607e7d1315` |
| `S6_SERIES_PUBLISH_unit_progress.tsv.gz` | 17,547,381 | `dee2af21203710af7659ef3147a734d0775d4b087a5442abe86e74d6dc8c2d5b` |

- Left out: build logs and page comparisons (535 files under `code/c17_build`, `code/c17_alias_debug`, `code/c17_tex`, `code/c17_stage`) and working files that are not deliverables.
