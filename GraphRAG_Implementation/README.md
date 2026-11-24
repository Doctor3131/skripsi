# GraphRAG SOP FSM

Proyek eksplorasi tanya jawab berbasis proses untuk SOP layanan akademik FSM Undip. Neo4j proyek memuat graph eksplorasi dari dua BPMN pilot v2 dengan skema v0.1. PI menyetujui dan membekukan kedua BPMN v2 pada 23 November 2026.

## Kebutuhan

- Python 3.11
- `uv`
- Docker Engine dengan Docker Compose

Direktori ini adalah root aplikasi. Data riset bersama berada di `../data/` pada root vault.

## Menjalankan lingkungan lokal

```sh
cd GraphRAG_Implementation
uv sync --locked
cp -n .env.example .env  # hanya jika .env belum ada
# Isi .env dengan kredensial lokal yang kuat.
docker compose -p fsm-graphrag up -d --wait neo4j
uv run python -m fsm_graphrag.neo4j_smoke
```

Neo4j Browser dan Bolt terikat ke antarmuka loopback server di port 7474 dan 7687. Jika port diubah melalui `NEO4J_HTTP_PORT` atau `NEO4J_BOLT_PORT`, sesuaikan juga `NEO4J_URI` dengan port Bolt baru. Perintah `docker compose -p fsm-graphrag down` menghentikan layanan dan mempertahankan volume.

## Artefak pilot

- BPMN cuti: `../data/bpmn/pilot_sop_a.bpmn`
- BPMN aktif setelah cuti: `../data/bpmn/pilot_sop_b.bpmn`
- Manifest approval dan checksum: `results/m2/pilot_manifest.json`
- Traceability SOP–BPMN: `results/m2/sop_bpmn_traceability.csv`
- Laporan ingest dan validasi graph: `results/m2/ingestion_report.json`

Untuk mereproduksi bukti M2–M3 dari direktori ini:

```sh
uv run python scripts/build_pilot_bpmn.py
uv run python scripts/validate_pilot_bpmn.py
uv run python scripts/preflight_pilot_mapping.py
# Terapkan pada database proyek baru, atau setelah migrasi skema disetujui untuk target aktif.
uv run python scripts/prepare_pilot_database.py
uv run python scripts/ingest_pilot_graph.py
cp results/m2/ingestion_report.json results/m2/ingestion_first_run.json
uv run python scripts/ingest_pilot_graph.py
```

Persiapan database memasang konstrain unik `graph_id` per label node dan per jenis relasi beserta indeks pendukungnya. Pengujian fixture menggunakan transaksi yang di-rollback. Ingest memeriksa konflik hash versi dan ID ganda sebelum menulis, lalu menjalankan `MERGE` dan memverifikasi label, properti, endpoint relasi, kondisi, jalur, dan provenance dalam satu transaksi.

Setelah PI menyetujui revisi v2, catat tanggal dan rujukan keputusan tersebut melalui `scripts/freeze_pilot_bpmn.py --tanggal-persetujuan YYYY-MM-DD --bukti-persetujuan "Rujukan keputusan PI"`. Skrip mencocokkan checksum BPMN dan SVG dengan manifest serta memastikan laporan validasi mencakup checksum BPMN tersebut.

## Persiapan Text-to-Cypher

Pipeline ada di `src/fsm_graphrag/graphrag_pipeline.py`: `Text2CypherRetriever` dan `GraphRAG` menangani retrieval serta jawaban; wrapper memvalidasi Cypher, memeriksa `EXPLAIN`, membatasi hasil/timeout, memeriksa provenance dan citation, serta abstain bila bukti tidak cukup. Tes pada Neo4j lokal tanpa memanggil LLM: `uv run python scripts/graphrag_local_smoke.py`.

`OpenAILLM` library memakai OpenAI SDK Chat Completions. Atur `LLM_API_KEY`, `LLM_BASE_URL`, `LLM_MODEL`, `LLM_TEMPERATURE`, dan `LLM_TIMEOUT_SECONDS` di `.env`. Endpoint harus kompatibel dengan `/v1/chat/completions`. Inisialisasi tidak mengirim request. Pilot eksplorasi yang diizinkan PI memakai `deepseek-flash`, prompt Cypher v3, dan prompt jawaban v1. Rujuk [keputusan PI](docs/decision_log.md) untuk cakupan izin endpoint, data, dan biaya.

Pipeline memakai `NEO4J_USER` dan `NEO4J_PASSWORD` yang sama dengan Compose. Neo4j Community tidak menyediakan role read-only: akun terautentikasi memiliki hak admin. Validator Cypher, `EXPLAIN`, routing `READ`, batas hasil, dan timeout membatasi operasi melalui aplikasi, tetapi tidak mengubah hak akun pada database. Smoke lokal membuktikan jalur aplikasi dan konektivitas, bukan pembatasan hak database.

Reset seluruh graph data hanya dilakukan atas arahan eksplisit PI. Untuk menghapus semua node dan relasi pada database proyek `neo4j` sebelum ingest ulang:

```sh
uv run python scripts/reset_graph_database.py --confirm-empty-all-data
uv run python scripts/ingest_pilot_graph.py
```

Reset mempertahankan database, indeks/konstrain, volume, autentikasi, dan konfigurasi. Jumlah sebelum/sesudah dicatat di `results/m2/database_reset_report.json`.

## Evaluasi pilot

Jalankan dari direktori engineering dengan konfigurasi yang disetujui PI.

```sh
uv run python scripts/run_pilot_evaluation.py
uv run python scripts/run_pilot_evaluation.py --jalankan --kasus PILOT-04
uv run python scripts/run_pilot_evaluation.py --jalankan
uv run python scripts/summarize_pilot_evaluation.py results/m5/runs/<run-id>/hasil.jsonl
```

Perintah pertama memvalidasi katalog secara lokal. Opsi `--jalankan` memanggil LLM. Lihat [laporan evaluasi](docs/pilot_evaluation_report.md) untuk run lengkap dan uji PILOT-04 terpisah.

## Verifikasi pengembangan

```sh
uv run pytest
uv run ruff check .
uv run ruff format --check .
uv run python scripts/validate_pilot_bpmn.py
uv run python scripts/preflight_pilot_mapping.py
```

Parser dan mapper deterministik. Verifikasi lokal: `uv run pytest`, `uv run ruff check .`, dan `uv run ruff format --check .`. Status pekerjaan, batas interpretasi, dan keputusan PI tercatat di `docs/implementation_task_tracker.md`, `docs/text_to_cypher_contract.md`, dan `docs/decision_log.md`.
