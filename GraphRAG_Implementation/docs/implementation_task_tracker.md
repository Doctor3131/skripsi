# Implementation Task Tracker — FSM Process-Aware GraphRAG

## Status aktif · 2026-12-01

- **Penyelarasan arah evaluasi (2026-12-01):** Mengikuti keputusan PI di [writing_decisions.md](../../GraphRAG_skripsi/decisions/writing_decisions.md), eksperimen pembanding langsung *Vector RAG* dikeluarkan dari lingkup (`M5-10` N/A). Tahap lanjutan (`INT-01`–`INT-07`) pada [integrated_graphrag_plan.md](integrated_graphrag_plan.md) dan [pilot_test_plan.md](pilot_test_plan.md) kini berfokus pada evaluasi 6 lapisan kapabilitas *Process-Aware GraphRAG* terhadap 4 kasus keterbatasan *Vector RAG* dari literatur.
- M2 riset `APPROVED`. Dua BPMN v2 dibekukan. M3 riset selesai secara teknis dengan 43 node dan 70 relasi, konstrain dan indeks aktif, serta fixture lulus. Bukti verifikasi server baru `PENDING_REVIEW`.
- M4 riset `PENDING_REVIEW`. Prompt v3 dan validator map/slice aktif. Suite terakhir lulus 52 tes. Izin PI untuk run eksplorasi tercatat di [decision log](decision_log.md).
- M5 riset `PENDING_REVIEW`. Katalog 12 kasus disetujui untuk eksplorasi. Run terakhir menghasilkan 7 benar, 2 sebagian, 2 abstain sesuai, dan 1 gagal. PILOT-04 lulus uji LLM terpisah setelah perbaikan slice. Lihat [laporan per run](pilot_evaluation_report.md).
- Penomoran historis engineering M0/M1/M2/M3/M4 merujuk ke M0/M3 parsing/M3 ingest/M4/M5 pada checklist riset. Catatan di bawah merekam status dan bukti pada tahap masing-masing.


Status: eksplorasi engineering. Proposal Bab I–III dapat berjalan paralel sesuai checklist riset. This tracker adapts the supplied checklist's reproducibility, evidence management, provenance, and human review practices to this project. ASAG-specific techniques and metrics are out of scope.

Project root: `GraphRAG_Implementation/`. Run project setup, test, lint, and Docker Compose commands from this directory. Shared research data lives at `../data/`; root `AGENTS.md` coordinates this engineering workflow with the separate thesis-writing workflow.

Milestone crosswalk: this engineering tracker numbers implementation milestones locally. Root checklist M2 is SOP audit/modeling (tracked below as M2 source audit, then local M2 ingestion); root M3 is graph parsing/ingestion; root M4 is Text-to-Cypher; root M5 is preliminary evaluation. Root M1 literature review is independent and tracked by its literature artifacts.

Root checklist M1 (literature review) is tracked in `../GraphRAG_skripsi/references/`; literature is outside the application engineering tracker.

## M0 — Environment Setup (complete; smoke check passed 2026-11-15)

- [x] Inspect the existing vault; no Python project or real SOP data was present.
- [x] Add Python 3.11 project metadata and pin direct dependency/tool versions.
- [x] Configure Neo4j with Docker Compose and persistent named volumes.
- [x] Add `.env.example`, secret/data exclusions in `.gitignore`, and environment validation.
- [x] Configure structured JSON logging.
- [x] Add unit test cases, lint/format config, and a read-only Neo4j smoke check.
- [x] Document setup, verification, and teardown commands.
- [x] Generate `uv.lock` and verify locked installation with `uv lock --check` and `uv sync --locked --offline`.
- [x] Validate Python source syntax with `python3.11 -m compileall -q src tests`.
- [x] Validate Compose configuration with `env NEO4J_PASSWORD=<local-validation-value> docker compose config --quiet`.
- [x] Run `uv run pytest`, `uv run ruff check .`, and `uv run ruff format --check .` (2 tests passed; lint and format checks passed).
- [x] Run the Neo4j connection smoke check (researcher reported pass on 2026-11-15 after Neo4j became healthy).

Acceptance evidence: `README.md`, `pyproject.toml`, `uv.lock`, `docker-compose.yml`, source modules, and command results in the milestone report. Verification: `uv lock --check` and offline `uv sync --locked` passed; `python3.11 -m compileall -q src tests` passed; `docker compose config --quiet` passed; pytest passed (2 tests); Ruff lint and format checks passed; researcher reported the Neo4j connection smoke check passed after the service became healthy. M0 acceptance criteria are complete.

## M1 — BPMN Parsing and Graph Mapping (schema v0.1 approved; SOP validation pending)

- [x] Researcher reviewed and approved schema labels, relationship types, attributes, identity, and rationale in `docs/bpmn_graph_schema_proposal.md` (2026-11-16).
- [x] Add synthetic BPMN fixture and deterministic parser, validator, and draft-mapping tests.
- [x] Preserve source identifiers, branch conditions, lane assignment, document references, and file provenance; do not infer missing process information.
- [x] Prepare v0.1 contract, validation report, and GraphRAG readiness assessment; schema approved by researcher on 2026-11-16.

M1 implementation evidence: `docs/schema_v01_inspection.md`, `docs/bpmn_graph_schema_proposal.md`, `docs/bpmn_graph_schema_contract.md`, `docs/bpmn_schema_validation_report.md`, `docs/graphrag_readiness_assessment.md`, `src/fsm_graphrag/bpmn/`, and synthetic BPMN cases under `tests/`. Verification passed: 8 BPMN tests and 2 config tests; Ruff lint and formatting checks passed. Schema v0.1 was approved by the researcher on 2026-11-16. Only synthetic fixture coverage was possible; no FSM SOP BPMN files were available. Source-grounded validation and Neo4j ingestion remain pending approved pilot BPMN inputs.

## M2 — Audit SOP dan ingest graph dua pilot (ingest pilot selesai)

- [x] Inventory seven PDF/DOCX source pairs, record exact-byte SHA-256, and extract available header metadata in `docs/data_inventory.csv`; PI approved the pairings on 2026-11-16.
- [x] Audit process text, actors, documents, timing, conditions, ambiguity, and cross-source differences in `docs/sop_audit.md`.
- [x] PI accepted the available source/rights/version status for the exploration scope on 2026-11-17. This is a scope decision, not independent verification of publication rights or issuing authority. Visual flowcharts are not a prerequisite.
- [x] PI selected `Permohonan Izin Cuti Akademik` and `Permohonan Izin Aktif Kuliah Setelah Cuti` on 2026-11-16; rationale and scope boundary are recorded in `docs/decision_log.md`.
- [x] PI decided on 2026-11-16 that missing/broken visual flowcharts are not a prerequisite; PDF narrative controls sequence/conditions and DOCX tables supplement actors/metadata.
- [x] Generate both draft BPMNs, Indonesian SVG previews, model manifest, path check, and traceability index with the approved source hierarchy and model IDs; see `scripts/build_pilot_bpmn.py` and `results/m2/`.
- [x] Validasi parser/referensi struktur lulus untuk kedua model; ID model dan hash sumber cocok dengan inventaris, serta seluruh elemen terlacak. Lihat `scripts/validate_pilot_bpmn.py` dan `results/m2/bpmn_validation.json`.
- [x] Verification for this revision: `pytest` (17 passed), Ruff lint/format checks passed, XML/SVG well-formedness passed with `xmllint`, local parser/reference validation passed, and a second deterministic build produced identical hashes for BPMN, SVG, and traceability outputs. Full BPMN XSD validation and visual inspection in a dedicated BPMN modeler remain outstanding.
- [x] Jalankan pra-ingest lokal dengan skema v0.1; tidak ditemukan elemen semantik tak didukung, ID ganda, atau endpoint relasi hilang. Metadata BPMN DI/IO dikenali dan tidak menambah node graf. Lihat `results/m2/mapping_preflight.json`.
- [x] PI menyetujui fidelitas semantik dan konflik yang dirinci pada 2026-11-17; checksum BPMN dibekukan dalam `results/m2/pilot_manifest.json`.
- [x] Ingest kedua BPMN approved/frozen ke Neo4j Compose dengan transaksi `MERGE`; tidak ada reset/penghapusan. Run `m2-ingest-20261116T174747461682Z` dan hasil ada di `results/m2/ingestion_report.json`.
- [x] Verifikasi identitas stabil, endpoint/jenis relasi, kondisi, cabang bawaan, provenance, traversal seluruh jalur, serta statistik node dan relasi.
- [x] Ulang ingest idempoten: basis data tetap 43 node dan 70 relasi; tidak ada ID ganda.
- [x] PI menutup tindak lanjut pemeriksaan sumber resmi/izin pemilik, nomor SOP resmi, tanggal efektif, dan kewenangan versi DOCX untuk lingkup eksplorasi ini (2026-11-17). Ini adalah keputusan penerimaan PI, bukan verifikasi independen atas otoritas penerbit atau hak publikasi.
- [x] PI menerima validasi parser/struktur yang tersedia sebagai cukup untuk lingkup pilot dan menutup tindak lanjut validasi XSD penuh serta review modeler BPMN khusus (2026-11-17). Pemeriksaan tersebut tidak diklaim telah dilakukan.
- [x] Atas arahan PI (2026-11-17), rebuild kedua BPMN mengikuti `data/bpmn/template_contoh.bpmn`; isi proses, ID elemen stabil, kondisi, dan provenance SOP dipertahankan. Model ID naik ke v2; v1 dan checksum persetujuannya tercatat sebagai revisi sebelumnya.
- [x] Validasi lokal v2 lulus: 40 tes, parser/referensi BPMN, ID unik, kondisi/cabang, traceability lengkap, pra-ingest 43 node/70 relasi tanpa elemen tak didukung, serta build ulang deterministik.
- [x] Seluruh graph data database proyek `neo4j` dikosongkan atas arahan eksplisit PI: 43 node/70 relasi menjadi 0/0. Laporan: `results/m2/database_reset_report.json`; indeks, konstrain, volume, autentikasi, dan konfigurasi dipertahankan.
- [x] Ingest v2 ke database kosong berhasil: 43 node/70 relasi, provenance sesuai checksum, tanpa duplikasi; rerun idempoten lulus. Run dan laporan: `results/m2/ingestion_report.json`.
- [x] Smoke GraphRAG baca-saja menemukan evidence untuk kedua SOP tanpa panggilan LLM; `results/m4/graphrag_local_smoke.json`.
- [x] PI menyetujui BPMN v2 pada 2026-11-23. Manifest berstatus `DISETUJUI_PI_DIBEKUKAN` setelah verifikasi checksum BPMN, SVG, dan laporan validasi.

**Status saat BPMN dibekukan:** BPMN v2 disetujui PI dan dibekukan. Laporan ingest terakhir mencatat 43 node dan 70 relasi dengan checksum yang cocok dengan manifest beku. Verifikasi retrieval terakhir yang tercatat memakai Neo4j lokal tanpa panggilan LLM.

### Pemulihan M2–M3 checklist riset pada server baru (2026-11-23)

- `M2-11` — `APPROVED`. SHA-256 ketujuh pasangan PDF/DOCX cocok dengan inventaris. Build deterministik memulihkan referensi input/output asosiasi data pada BPMN cuti dan menyelaraskan BPMN DI dengan generator. BPMN aktif dan kedua SVG identik dengan berkas sebelum build. Validasi dua BPMN lulus, dengan 61 baris traceability. PI menyetujui v2 dan manifest mencatat checksum beku.
- `M3-05/M3-06` — `PENDING_REVIEW`. Pada instance baru Neo4j Community 5.26.5, `scripts/prepare_pilot_database.py` memasang 9 konstrain unik per label node dan 12 per jenis relasi untuk `graph_id`, masing-masing dengan indeks pendukung `ONLINE`. Konstrain berlaku pada elemen berproperti `graph_id`. Aplikasi memeriksa kelengkapan properti dan identitas lintas label. Fixture sintetis menghasilkan 15 node dan 26 relasi, lolos pengulangan ingest dan validasi, lalu rollback menyisakan 0 node/0 relasi fixture. Bukti di `results/m3/database_preflight.json`. [Dokumentasi konstrain Neo4j 5](https://neo4j.com/docs/cypher-manual/5/constraints/create-constraints/).
- `M3-07–M3-10` — `PENDING_REVIEW`. Run `m2-ingest-20261123T011931716521Z` pada database kosong menghasilkan 32 node/54 relasi untuk SOP cuti dan 11 node/16 relasi untuk SOP aktif. Pengulangan mempertahankan total 43 node/70 relasi. ID, label, endpoint, dan properti cocok dengan proyeksi BPMN. Traversal menemukan dua jalur cuti dan satu jalur aktif. Bukti di `results/m2/ingestion_first_run.json` dan `results/m2/ingestion_report.json`.
- Smoke konektivitas dan retrieval baca-saja lulus untuk kedua SOP tanpa panggilan LLM. Bukti di `results/m4/graphrag_local_smoke.json`. Laporan reset historis dan manifest freeze v1 belum tersedia di checkout server baru. Laporan yang tersedia berasal dari run baru.

## M3 — Text-to-Cypher dan Generasi Jawaban (implementasi GraphRAG; gerbang LLM terbuka)

- [x] Migrasikan dependency ke `neo4j-graphrag[openai]==1.22.0` dan Neo4j driver `6.4.1`; lockfile terbarui.
- [x] Implementasikan `Text2CypherRetriever` tersaring, `GraphRAG`, dan `OpenAILLM` dengan Chat Completions; dua instance memisahkan query dan jawaban.
- [x] Gunakan variabel generik `LLM_API_KEY`, `LLM_BASE_URL`, `LLM_MODEL`, `LLM_TEMPERATURE` (default 0), dan timeout. Tidak ada nilai model/API key lokal yang di-hard-code.
- [x] Pertahankan allowlist Cypher/schema, parameter skalar, `LIMIT` aplikasi maksimum 50, `EXPLAIN`/query-type read-only, routing READ, timeout query, evidence/provenance, citation validation, abstain, latency/token trace.
- [x] Gunakan kredensial Compose (`NEO4J_USER/PASSWORD`) untuk driver GraphRAG; pada Community hak database tetap admin dan operasi baca dibatasi di lapisan aplikasi.
- [x] Tambahkan tes unit menggunakan mock; tidak ada request LLM. Jalur GraphRAG dan guardrail diuji dengan 39 tes.
- [x] Tambahkan `scripts/graphrag_local_smoke.py` untuk menjalankan query tetap lewat retriever library dan Neo4j lokal tanpa memanggil LLM.
- [x] Jalankan smoke baru pada Neo4j lokal melalui `GuardedText2CypherRetriever`; 8 evidence cuti dan 2 aktif ditemukan dengan provenance. `EXPLAIN`/routing READ lulus; tidak ada panggilan LLM. Laporan `results/m4/graphrag_local_smoke.json`.
- [ ] PI menetapkan endpoint/model, menyetujui prompt, serta menyetujui biaya dan izin penggunaan data apabila memakai API eksternal.

**Status historis sebelum run LLM:** Implementasi memakai kredensial Compose pada Neo4j Community. Verifikasi setelah perubahan: 39 unit test lulus, Ruff lint/format lulus, dan smoke GraphRAG lokal menemukan 8 evidence cuti serta 2 evidence aktif dengan provenance melalui `EXPLAIN`/routing READ; tidak ada panggilan LLM. Guardrail aplikasi membatasi query, tetapi akun database tetap memiliki hak admin. PI sudah menerima katalog pilot. Panggilan LLM menunggu keputusan endpoint dan prompt serta persetujuan penggunaan data dan biaya untuk API eksternal.

## M4 — Persiapan evaluasi pilot lokal

- [x] Susun 12 pertanyaan dan jawaban acuan pada `../data/evaluation/pilot_ground_truth.csv`. Enam kategori mencakup dua SOP, dua pasangan parafrasa, dan dua kasus abstain. Seluruh ID elemen yang dirujuk cocok dengan XML BPMN v2 dan tabel traceability.
- [x] Verifikasi graph dan retrieval lulus pada Neo4j lokal melalui `uv run python scripts/graphrag_local_smoke.py --verifikasi-ingest`. Run `graphrag-smoke-20261123T051449436862Z` mencatat 43 node dan 70 relasi serta provenance 10 evidence yang cocok dengan manifest beku. Laporan di `results/m4/graphrag_local_smoke.json`.
- [x] PI menerima katalog dan jawaban acuan untuk uji eksplorasi. Seluruh kasus berstatus `APPROVED`.
- [x] Siapkan `uv run python scripts/run_pilot_evaluation.py` untuk memvalidasi katalog tanpa jaringan. Setelah PI menyetujui endpoint dan prompt, tambahkan `--jalankan --kasus PILOT-01` untuk uji pertama. Gunakan `--jalankan` untuk 12 kasus setelah uji pertama lulus. Runner menyimpan konfigurasi, Cypher, validasi, evidence, jawaban, abstain dan trace per kasus di `results/m5/runs/<run-id>/`.
- [ ] Jalankan pilot dengan model sungguhan setelah keputusan endpoint. Untuk review, bandingkan hasil retrieval dengan ID BPMN acuan, lalu nilai jawaban sebagai benar, sebagian, atau salah berdasarkan kelengkapan dan dukungan bukti. Periksa abstain untuk kasus 11 dan 12 serta kesetaraan jawaban untuk pasangan parafrasa. Hasil smoke dengan respons tiruan dipakai sebagai bukti verifikasi teknis.

## M4–M5 — Verifikasi awal dan protokol penilaian

- M4-02 / M5-02 — `APPROVED` untuk katalog eksplorasi. Runner memvalidasi 12 kasus. Suite lokal lulus 41 tes dan smoke Neo4j lulus untuk kedua SOP tanpa panggilan LLM.
- M5-01 / M5-03–M5-05 — `PENDING_REVIEW`. Tujuan, distribusi kasus, prosedur, metrik dan rubrik dicatat di [rencana pilot](pilot_test_plan.md).
- M5-06 — catatan sebelum izin PI: menunggu izin penggunaan endpoint, model, dan prompt serta persetujuan protokol pilot. Konfigurasi tersedia. Belum ada run dengan model sungguhan pada langkah ini.

- M4 — `PENDING_REVIEW`. PI memberi izin eksekusi. Uji awal diulang satu kali setelah perbaikan alias evidence, lalu jawaban dan dua ID BPMN cocok dengan acuan. Regresi tercakup dalam suite 42 tes yang lulus.
- M5-06–M5-09 dan M5-11 — `PENDING_REVIEW`. Run 12 kasus selesai dan semua keluaran tersimpan. Ada dua kegagalan pipeline, empat abstain keliru, serta dua abstain benar. Ringkasan CSV dan trace ada di `results/m5/runs/pilot-20261123T071906739216Z/`. Penilaian per kasus dan batas klaim ada di [laporan pilot](pilot_evaluation_report.md).
- M5-10 — `PENDING_REVIEW`. Rancangan baseline teks berbasis BPMN v2 ada di [rencana pilot](pilot_test_plan.md).

## M4–M5 — Revisi kontrak evidence dan retrieval

- `PENDING_REVIEW`. Prompt v3 memberi inventaris anchor dari BPMN v2 dan pola relasi aktual. Evidence memakai `bpmn_id` dan `bpmn_ids_terkait`. Validator memeriksa kelengkapan nilai dan cakupan, serta menerima alias lama yang didukung. Trace lokal mencatat parameter tervalidasi, jumlah baris, dan penolakan provenance.
- Suite lokal lulus 44 tes, Ruff lulus, dan smoke Neo4j dengan verifikasi ingest lulus untuk dua SOP. Query tetap berdasarkan anchor BPMN untuk PILOT-02, 03, 06, 07, dan 08 masing-masing lulus allowlist, `EXPLAIN`, dan pemeriksaan evidence pada Neo4j lokal.
- Catatan sebelum izin run v3: run ulang 12 kasus menunggu PI meninjau dan menyetujui prompt v3. Verifikasi lokal menggunakan query tetap dan tanpa panggilan LLM.
- Run ulang v3 selesai untuk 12 kasus dengan izin PI. Tujuh jawaban benar, satu abstain sesuai acuan, dan empat query ditolak validator saat memproses map proyeksi. Recall ID BPMN 18/35 dibanding 9/35 pada v2. Status `PENDING_REVIEW`. Perbandingan dan diagnosis ada di [laporan pilot](pilot_evaluation_report.md).

- Perbaikan validator map dan slice — `PENDING_REVIEW`. Replay Neo4j memvalidasi empat query map v3 dan query slice PILOT-04. Suite akhir lulus 52 tes. Run v3 dengan perbaikan map selesai untuk 12 kasus dengan 7 jawaban benar, 2 sebagian, 2 abstain benar, dan 1 kegagalan slice. Ringkasan dan trace ada di `results/m5/runs/pilot-20261123T090350361005Z/`. Skor run tetap mencatat kegagalan sebelum perbaikan slice. Lihat [laporan pilot](pilot_evaluation_report.md).
- Uji LLM tambahan PILOT-04 lulus dengan validator terbaru. Jawaban registrasi SSO sesuai acuan dan kedua ID aktivitas ditemukan. Trace ada di `results/m5/runs/pilot-20261123T152459707548Z/hasil.jsonl`. Status `PENDING_REVIEW`.
