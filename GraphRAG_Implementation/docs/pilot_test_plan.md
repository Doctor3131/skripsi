# Rencana evaluasi pilot Text-to-Cypher

Status `PENDING_REVIEW` untuk M5-01 dan M5-03–M5-05. Katalog dan jawaban acuan M5-02 disetujui PI untuk eksplorasi.

## Tujuan dan cakupan

Uji apakah Cypher yang dihasilkan dapat mengambil bukti yang relevan dari dua BPMN pilot v2 dan apakah jawaban akhir akurat serta didukung bukti. Gunakan 12 kasus pada [katalog pilot](../../data/evaluation/pilot_ground_truth.csv). Tujuh kasus mencakup SOP cuti dan lima kasus mencakup SOP aktif setelah cuti. Ada dua kasus per kategori faktual, urutan proses, kondisi cabang, multi-hop, parafrasa, dan tidak terjawab. Pasangan parafrasa dilaporkan sebagai pasangan untuk pemeriksaan konsistensi.

## Prosedur

1. Gunakan BPMN v2 beku dan skema v0.1. Catat run ID, model, temperatur, hash katalog dan prompt dari runner. Rujuk manifest BPMN dan laporan ingest yang dipakai.
2. Setelah PI menyetujui penggunaan model dan protokol, jalankan `PILOT-01` sebagai uji awal. Periksa validasi Cypher, hasil retrieval, dan dukungan bukti untuk jawaban. Simpan run awal sebagai uji teknis. Jalankan katalog lengkap dengan konfigurasi yang sama jika uji awal lulus.
3. Nilai hasil per kasus dengan rubrik di bawah. Rekam tingkat penilaian, ID bukti yang cocok atau hilang, serta kategori kesalahan beserta alasannya.

## Metrik dan rubrik

| Lapisan | Pengukuran (selaras Bab II `Persamaan 2.1–2.8`) |
|---|---|
| 1. Fidelitas Graph | Laporkan jumlah *node*, relasi, jalur, dan kondisi (*Qualified Dependencies*) yang cocok dengan proyeksi BPMN terhadap total yang diharapkan pada laporan ingest. |
| 2. Diagnostik Cypher | Laporkan jumlah kueri yang lulus validasi *read-only guardrails* & *allowlist*, lulus `EXPLAIN`, dan berhasil dieksekusi, masing-masing terhadap jumlah kasus yang dicoba. Catat tahap terakhir untuk kegagalan dan terima kueri ekuivalen. |
| 3. Retrieval & *Faithfulness* | Pada kasus terjawab, hitung *Node-level Precision* (`Pers. 2.1`), *Node-level Recall* (`Pers. 2.2`), dan *Edge-level Recall* (`Pers. 2.3`) atas ID BPMN bukti terhadap acuan, serta *Claim-level Faithfulness* (`Pers. 2.4`: proporsi klaim jawaban yang didukung eksplisit oleh sub-graph bukti). |
| 4. Ketepatan Jawaban | Beri nilai **benar** bila seluruh unsur acuan dipenuhi, **sebagian** bila unsur utama didukung tetapi ada detail wajib yang hilang, dan **salah** bila inti jawaban keliru atau bertentangan dengan bukti (selaras dengan *Answer Correctness* $F_{1,\text{answer}}$, `Pers. 2.5`). Laporkan kegagalan *pipeline* terpisah dengan penyebut yang sama. |
| 5. *Abstain* & Parafrasa | Hitung *Abstain Accuracy* (`Pers. 2.6`: abstain benar / kasus tidak terjawab), *False Abstain Rate* (`Pers. 2.7`: abstain keliru / kasus dapat dijawab), serta konsistensi fakta antar-pasangan parafrasa. |
| 6. Operasional | Laporkan dekomposisi latensi total $L_{\text{total}} = L_{\text{query}} + L_{\text{retrieval}} + L_{\text{generation}}$ (`Pers. 2.8`), median, serta konsumsi token masukan/keluaran LLM. |

Pisahkan ringkasan per SOP dan kategori. Untuk parafrasa, periksa apakah kedua jawaban menyampaikan fakta proses yang sama. Untuk kegagalan, catat tahap pertama yang didukung trace seperti model BPMN, ingest graph, pencocokan SOP, validasi atau eksekusi Cypher, logika query, bukti kurang, atau jawaban tanpa dukungan. PI meninjau penilaian beserta kasus ambigu.

## Status rancangan baseline *Vector RAG* (diperbarui 2026-12-01)

Atas keputusan PI pada 2026-11-30 (tercatat di [writing_decisions.md](../../GraphRAG_skripsi/decisions/writing_decisions.md)), **eksperimen pembanding langsung terhadap *Vector RAG* teks dikeluarkan dari lingkup penelitian**. Penelitian memfokuskan pengujian pada kapabilitas *Process-Aware GraphRAG* dalam menangani 4 kelas kasus keterbatasan *Vector RAG* prosedural dari literatur menggunakan *locked test set* terpisah (`INT-05`) di luar 12 kasus pilot pengembangan.

## Reproduksi ringkasan

Jalankan `uv run python scripts/summarize_pilot_evaluation.py <hasil.jsonl>` untuk CSV per kasus, SOP, kategori dan total. Precision dan recall kelompok dihitung dengan menjumlahkan pembilang serta penyebut kasus yang dapat dijawab. Penilaian akurasi jawaban dan dukungan bukti dilakukan dengan rubrik manual.

## Pelaksanaan

Lihat [laporan pilot](pilot_evaluation_report.md) untuk run 12 kasus dan uji PILOT-04 terpisah. Rujukan model yang dipakai adalah manifest BPMN v2 beku di `results/m2/pilot_manifest.json`. Penilaian hasil dan rancangan baseline masih menunggu review PI.
