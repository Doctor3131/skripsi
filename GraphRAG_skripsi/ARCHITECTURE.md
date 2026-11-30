# Thesis-Writing Directory Architecture

`GraphRAG_skripsi/` is the workspace for preparing, reviewing, and storing thesis-writing artifacts. The directory overview and workflow are in [`README.md`](README.md), and the writing index/rules are in [`AGENTS_SKRIPSI.md`](AGENTS_SKRIPSI.md).

## Workspace Boundaries

1. **Engineering vs. Writing:** Implementation code, Neo4j ingestion, Text-to-Cypher pipelines, and experiment run logs live in `../GraphRAG_Implementation/`. Only verified summaries, approved decisions, and curated writing materials belong in `GraphRAG_skripsi/`.
2. **Shared Source Data:** Original SOPs, BPMN models, evaluation datasets, and reference PDFs live in `../data/`. Do not duplicate or edit raw sources inside `GraphRAG_skripsi/`.
3. **Draft vs. Approved:** Keep active writing and outlines in `drafts/`. Move chapter text to `approved/` only after researcher/PI review.
4. **Master Checklist Reference:** General thesis-writing guides (`00_`–`09_`) are archived under `docs/master_checklist/` without altering their original content; ASAG-specific examples in those files do not apply to this GraphRAG project.
5. **Visuals & Evidence:** Record planned tables and Markdown/Mermaid diagrams in `figures/` first; link only verified evidence and results into `evidence/` and `results/` before drafting Bab IV–V.
6. **Empty Placeholders:** `.gitkeep` files preserve empty folders and do not indicate that chapters have been written or approved.
