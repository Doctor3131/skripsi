# Rencana implementasi dan evaluasi GraphRAG SOP FSM

**Status** `PENDING_REVIEW` (diselaraskan 2026-12-01 dengan [writing_decisions.md](../../GraphRAG_skripsi/decisions/writing_decisions.md)) · Usulan untuk M5–M6. Kode dan konfigurasi eksperimen akan mengikuti keputusan PI. Rencana ini berangkat dari dua BPMN pilot v2 beku, skema Neo4j v0.1, Text-to-Cypher v3, dan katalog 12 soal eksplorasi. [Laporan pilot](pilot_evaluation_report.md)

## Fokus evaluasi kapabilitas (tanpa komparasi langsung Vector RAG)

Berdasarkan keputusan PI (2026-11-30), penelitian **tidak menjalankan eksperimen pembanding *Vector RAG* teks secara langsung**. Evaluasi difokuskan pada kemampuan *Process-Aware GraphRAG* (BPMN 2.0 XML + Neo4j LPG + *Terminology Mapping* + *Text-to-Cypher* tervalidasi) dalam menangani empat kelas kasus keterbatasan *Vector RAG* prosedural dari literatur: (1) urutan proses dan rujukan lintas langkah (*multi-hop*), (2) kondisi percabangan dan jalur bawaan (*gateway*), (3) relasi terstruktur aktor–aktivitas–dokumen, serta (4) penolakan pertanyaan di luar cakupan (*abstain*) dengan ketertelusuran bukti (*provenance*).

| Konfigurasi | Cara memperoleh bukti | Peran |
|---|---|---|
| **Process-Aware GraphRAG terpadu** | Lakukan *Terminology Mapping* (pencocokan aktivitas, aktor, atau dokumen dalam cakupan SOP), jalankan kueri baca berparameter untuk pola yang dikenali, dan gunakan *Text-to-Cypher* tervalidasi (*read-only guardrails*) untuk pola lainnya. | Sistem utama yang dievaluasi |
| **Text-to-Cypher v3 (baseline internal opsional)** | Gunakan versi *pipeline* pilot saat ini dengan validator terbaru tanpa modul *Terminology Mapping* / kueri berparameter. | Pembanding internal opsional untuk mengukur kontribusi komponen engineering |
| **RAG teks (*Vector RAG*)** | — | `DIKELUARKAN_DARI_LINGKUP` (keputusan PI 2026-11-30; keterbatasan *Vector RAG* diturunkan dari literatur) |

## Urutan kerja dan bukti selesai

ID `INT-01`–`INT-07` berlaku untuk rencana ini. Tugas pelaksanaan di bawah berstatus `TODO` (kecuali sub-tugas pembanding RAG teks yang dikeluarkan dari lingkup).

| Tahap | Pekerjaan dan keluaran | Pemeriksaan sebelum lanjut |
|---|---|---|
| **INT-01 · Bekukan kondisi awal** | Catat commit, versi skema dan BPMN, hash prompt dan katalog, manifest ingest, versi model yang tersedia, dan konfigurasi validator. Ambil trace PILOT-04, 05, dan 06 sebagai kasus diagnosis. | Ringkasan lama dapat dihitung ulang. Hasil uji tambahan PILOT-04 tetap terpisah dari run 12 soal. [Laporan pilot](pilot_evaluation_report.md) |
| **INT-02 · Audit kelengkapan fakta SOP → BPMN → Neo4j** | Susun matriks kelengkapan SOP → BPMN → Neo4j untuk aktivitas, aktor/*lane*, arah alur, kondisi, jalur bawaan, akhir, dan asosiasi dokumen. *(Ekspor teks untuk pembanding Vector RAG dikeluarkan dari lingkup.)* | Cocokkan seluruh node, relasi, dan properti *Qualified Dependencies* + *provenance*. PI meninjau perbedaan yang memengaruhi makna. [Garaccione dkk., §4.3 dan §6](https://link.springer.com/article/10.1007/s10270-024-01171-3) · [Li dkk., 2025](https://doi.org/10.1109/ACCESS.2025.3611811) · [Barrasa & Webber, Bab 8 & 11](https://www.oreilly.com/library/view/building-knowledge-graphs/9781098127107/) |
| **INT-03 · Integrasikan retrieval graph (*Terminology Mapping*)** | Buat katalog berversi untuk pencocokan nama/alias SOP dan elemen. Mulai dengan pola kueri baca berparameter (langkah berikutnya dan jalur bawaan), serta *fallback* ke *Text-to-Cypher* melalui validator yang sama. Cakupan ambigu memicu klarifikasi. | Uji SOP keliru, alias, arah relasi, jalur bawaan, pola yang jatuh ke *Text-to-Cypher*, dan bukti kosong. Pastikan kueri memakai parameter skalar, *allowlist*, `EXPLAIN`, `RoutingControl.READ`, *timeout*, dan `LIMIT`. [Lehmacher dkk., §III-C dan §IV](https://doi.org/10.1109/ACCESS.2026.3712468) · [Mandilara dkk., §III dan §V](https://doi.org/10.1109/ACCESS.2025.3567759) · [Bratanič & Hane, Bab 4 & 5](https://www.manning.com/books/essential-graphrag) |
| **INT-04 · Format jawaban ber-*provenance* & klaim** | *(Pembanding indeks RAG teks dikeluarkan dari lingkup.)* Pastikan konteks graph memuat ID elemen BPMN yang eksplisit serta simpan daftar ID bukti yang diambil vs ID bukti yang dikutip jawaban agar *Claim-level Faithfulness* dapat dihitung. | Trace membedakan fakta yang tidak ditemukan, fakta yang ditemukan tetapi terlewat di jawaban, serta klaim tanpa dukungan bukti. [Bratanič & Hane, Bab 8](https://www.manning.com/books/essential-graphrag) · [Hornsteiner dkk., §6.3](https://www.mdpi.com/1999-5903/16/12/438) |
| **INT-05 · Susun dan kunci *locked test set*** | Pertahankan 12 soal pilot sebagai *development set*. Susun set uji terpisah (*Standardized Data Splits* anti-*leakage*) mencakup 5 kategori (faktual, urutan, kondisional, *multi-hop*, *abstain*) beserta status keterjawaban, fakta wajib, ID *node*/*edge* acuan, dan grup parafrasa. | PI memeriksa pertanyaan, jumlah per kategori, acuan, dan rubrik. Bekukan set uji dan konfigurasi sebelum run final; set uji tidak dipakai untuk menyetel *prompt* atau alias. [Wei & Wu, §9.2–9.3](https://doi.org/10.1002/9781394374717) · [Bernardi dkk., §5](https://link.springer.com/article/10.1007/s10844-024-00898-1) |
| **INT-06 · Jalankan evaluasi berlapis (6 lapisan)** | Jalankan sistem pada *locked test set* setelah persetujuan PI untuk protokol dan penggunaan model. Simpan per kasus konfigurasi, kueri Cypher, sub-graph bukti, jawaban, dekomposisi latensi ($L_{\text{query}}, L_{\text{retrieval}}, L_{\text{generation}}$), dan konsumsi token. | PI meninjau kasus gagal dan sebagian, memeriksa ringkasan terpilah per SOP dan kategori, serta memverifikasi kalkulasi ulang dari *trace* mentah. [Krainovskikh & Samigulin, §IV–V](https://doi.org/10.1109/ACCESS.2026.3668910) · [Wei & Wu, §9.1](https://doi.org/10.1002/9781394374717) |
| **INT-07 · Putuskan perluasan ke 5 SOP lain** | Tinjau hasil dua SOP pilot dan audit lima SOP tambahan menggunakan INT-02. Periksa cakupan konstruk BPMN dan ketersediaan soal kondisional. Jika PI menyetujui perluasan, bekukan model BPMN dan set uji versi berikutnya. | Setiap SOP tambahan memiliki BPMN terverifikasi, manifest, dan laporan fidelitas. Kasus SOP baru untuk uji generalisasi dikeluarkan dari *tuning* prompt dan alias manual. [Garaccione dkk., §4.3](https://link.springer.com/article/10.1007/s10270-024-01171-3) · [Wei & Wu, §9.3](https://doi.org/10.1002/9781394374717) |

## Metrik evaluasi berlapis (6 lapisan — selaras Bab II Persamaan 2.1–2.8)

| Lapisan | Metrik yang digunakan |
|---|---|
| **Lapisan 1 · Fidelitas BPMN → Graph** | Kesesuaian jumlah *node*, relasi, jalur akhir, kondisi cabang, jalur bawaan, dan properti *provenance* terhadap manifest BPMN v2. |
| **Lapisan 2 · Diagnostik *Text-to-Cypher*** | Tingkat kelulusan validasi *read-only guardrails* & *allowlist*, kelulusan `EXPLAIN`, keberhasilan eksekusi, dan penerimaan kueri ekuivalen; catat kueri valid yang menghasilkan 0 baris. |
| **Lapisan 3 · Kelengkapan Bukti & *Faithfulness*** | *Node-level Precision* (`Pers. 2.1`), *Node-level Recall* (`Pers. 2.2`), *Edge-level Recall* (`Pers. 2.3`), *Context Recall*, dan *Claim-level Faithfulness* (`Pers. 2.4`). |
| **Lapisan 4 · Ketepatan Jawaban** | Rubrik 3 tingkat (**benar / sebagian / salah**) terhadap kasus terjawab, selaras dengan *Answer Correctness* ($F_{1,\text{answer}}$, `Pers. 2.5`) berbasis $TP, FP, FN$. |
| **Lapisan 5 · *Abstain* & Konsistensi Parafrasa** | *Abstain Accuracy* (`Pers. 2.6`), *False Abstain Rate* (`Pers. 2.7`), dan konsistensi jawaban antarpasangan parafrasa (`grup_kasus`, `parafrasa_dari`). |
| **Lapisan 6 · Aspek Operasional** | Dekomposisi latensi total $L_{\text{total}} = L_{\text{query}} + L_{\text{retrieval}} + L_{\text{generation}}$ (`Pers. 2.8`) serta konsumsi token masukan/keluaran LLM. |

Simpan run ID, hash data/prompt, versi model, cakupan, jalur *retrieval*, kueri dan parameter tervalidasi, bukti yang ditemukan, bukti yang dikutip, jawaban, dan penilaian per kasus. [Hornsteiner dkk., §6.3–6.4](https://www.mdpi.com/1999-5903/16/12/438) · [Mandilara dkk., §III dan §V](https://doi.org/10.1109/ACCESS.2025.3567759) · [Wei & Wu, §9.1–9.3](https://doi.org/10.1002/9781394374717)

## Lokasi artefak evaluasi

| Artefak | Lokasi |
|---|---|
| Soal dan acuan | `../../data/evaluation/` dari direktori dokumen ini. Salin [template CSV uji](../../data/evaluation/comparative_test_template.csv) ke nama set uji berversi sebelum mengisi *locked test set* (`INT-05`). |
| Keluaran per run | `results/m5/runs/<run-id>/` dari root aplikasi. Simpan `konfigurasi.json`, `hasil.jsonl`, dan `ringkasan.csv` mengikuti struktur pilot. |
| Laporan evaluasi | `results/m5/feasibility_report.md` (lokal, diabaikan Git). |
| Keputusan PI | [Decision log](decision_log.md) dan [writing_decisions.md](../../GraphRAG_skripsi/decisions/writing_decisions.md). |

## Pustaka aktif yang mendasari keputusan

Mengacu pada keputusan PI (2026-11-30), rancangan ini hanya merujuk **8 studi primer (`VENUE_ONLY`)** (Bernardi dkk., 2024; Garaccione dkk., 2024; Hornsteiner dkk., 2024; Li dkk., 2025; Mandilara dkk., 2025; Mallouhy dkk., 2026; Lehmacher dkk., 2026; Krainovskikh & Samigulin, 2026) serta **3 buku referensi** (Barrasa & Webber, 2023; Bratanič & Hane, 2025; Wei & Wu, 2026). Lihat [log verifikasi Scopus](../../GraphRAG_skripsi/references/scopus_verification.md) untuk rincian status indeks dan daftar pustaka yang dikecualikan.
