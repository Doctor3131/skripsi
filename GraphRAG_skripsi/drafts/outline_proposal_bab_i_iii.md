# Outline Final Proposal Skripsi (BAB I–III) — Process-Aware GraphRAG SOP FSM Undip

> **Status:** Terkunci sebagai panduan penulisan Bab I–III · 2026-11-30  
> **Judul sementara:** *Perancangan dan Evaluasi Process-Aware GraphRAG Berbasis BPMN 2.0 dan Text-to-Cypher untuk Tanya Jawab SOP Layanan Akademik FSM Universitas Diponegoro*  
> **Fokus penelitian:** Mengembangkan dan mengevaluasi kapabilitas *Process-Aware GraphRAG* dalam menangani 4 kasus keterbatasan *Vector RAG* prosedural yang diidentifikasi dari literatur (tanpa eksperimen pembanding *Vector RAG* langsung).  
> **Catatan visual:** Semua gambar dan *flowchart* pada tahap ini cukup dicatat dalam format Markdown/Mermaid terlebih dahulu untuk dibuat ulang secara terpisah nanti.

---

## BAB I — PENDAHULUAN

*(Diawali 1 paragraf pengantar bab tanpa sub-judul yang menjelaskan isi Bab I secara ringkas.)*

1. **1.1 Latar Belakang**
   - Kebutuhan tanya jawab spesifik pada 7 SOP layanan akademik & kemahasiswaan FSM Undip (urutan langkah, syarat percabangan, pelaksana, dokumen) sebagai *private domain knowledge* (Bratanič & Hane, 2025).
   - Keterbatasan *Vector RAG* prosedural berdasarkan literatur: (a) urutan & rujukan lintas bagian (*multi-hop*) terputus saat *chunking* (Krainovskikh & Samigulin, 2026; Bernardi dkk., 2024; Wei & Wu, 2026), (b) kondisi percabangan & jalur bawaan hilang konteks (Bernardi dkk., 2024; Barrasa & Webber, 2023), (c) relasi terstruktur aktor–aktivitas–dokumen tidak tertangkap *embedding* teks datar (Mallouhy dkk., 2026; Li dkk., 2025), dan (d) risiko halusinasi saat *false positive* tanpa mekanisme *abstain* terstruktur (Krainovskikh & Samigulin, 2026; Bratanič & Hane, 2025; Wei & Wu, 2026).
   - **Tabel 1.1** *(opsional)*: *Pemetaan Keterbatasan Vector RAG Prosedural* (disitasi dalam paragraf sebelum tabel muncul; kolom `No` di kiri).
   - Pendekatan yang diusulkan: memodelkan SOP ke **BPMN 2.0 XML**, memproyeksikannya ke **Labeled Property Graph (Neo4j)**, dan menjawab pertanyaan menggunakan **Text-to-Cypher tervalidasi** dengan bukti ber-*provenance*.
   - Diakhiri dengan tujuan penelitian yang mengalir logis dari permasalahan dan *research gap*.
2. **1.2 Rumusan Masalah**
   1. Bagaimana merancang dan mengimplementasikan pipeline *Process-Aware GraphRAG* berbasis BPMN 2.0, Neo4j, dan *Text-to-Cypher* untuk merepresentasikan serta menelusuri pengetahuan prosedural SOP layanan FSM Undip?
   2. Bagaimana kinerja dan kelengkapan bukti (*precision/recall* ID BPMN, ketepatan jawaban, dan *groundedness*) sistem pada kategori pertanyaan faktual, urutan, kondisional, *multi-hop*, serta ketepatan *abstain* pada pertanyaan di luar SOP?
   3. Jenis kegagalan apa yang muncul di tiap lapisan pipeline (pemodelan BPMN/graph, *Text-to-Cypher*, *retrieval* bukti, dan generasi jawaban) serta bagaimana penanganannya?
3. **1.3 Tujuan Penelitian**
   - Tujuan operasional paralel 1-ke-1 dengan 3 rumusan masalah.
4. **1.4 Manfaat Penelitian**
   - Manfaat teoretis dan manfaat praktis (dipisah jelas tanpa klaim hasil yang belum diuji).
5. **1.5 Ruang Lingkup Penelitian**
   - Korpus induk 7 SOP FSM Undip; 2 SOP sebagai pilot eksplorasi (*Izin Cuti Akademik* & *Izin Aktif Kuliah Setelah Cuti*); perluasan ke 5 SOP lain `[TENTATIF — menunggu keputusan PI]`.
   - Sumber acuan BPMN: PDF naratif (utama) + tabel DOCX (pelengkap), tanpa mengarang cabang yang tidak tertulis di SOP.
   - Implementasi Neo4j Community & eksekusi *Text-to-Cypher* *read-only* dengan validasi *provenance* dan mekanisme *abstain*.
6. **1.6 Sistematika Penulisan**
   - Ringkasan isi Bab I s.d. Bab V.

---

## BAB II — TINJAUAN PUSTAKA

*(Diawali 1 paragraf pengantar bab tanpa sub-judul; semua sub-bab minimal 2 kata dan maksimal 4 tingkat.)*

1. **2.1 Penelitian Terdahulu**
   - Sintesis tematik 8 studi primer berstatus `VENUE_ONLY` dari `references/literature_matrix.csv` (dikelompokkan ke: pemodelan & kualitas BPMN, keterbatasan *Vector RAG* pada teks prosedural/SOP, dan *Text-to-Cypher*), didampingi 3 buku referensi akademik (Barrasa & Webber, 2023; Bratanič & Hane, 2025; Wei & Wu, 2026).
   - **Tabel 2.1** *(wajib)*: *Matriks Perbandingan Penelitian Terdahulu* (8 studi primer; kolom: `No`, `Penulis`, `*Approach*`, `Metodologi Pengembangan`, `Pokok Temuan`).
   - Penegasan posisi penelitian dan 4 kasus keterbatasan *Vector RAG* yang menjadi target kapabilitas sistem.
2. **2.2 Standar Operasional Prosedur**
   - Definisi, unsur proses (aktivitas, aktor, dokumen, kondisi, waktu layanan), serta karakteristik SOP layanan akademik FSM Undip.
3. **2.3 Pemodelan Proses BPMN**
   - Elemen inti BPMN 2.0 XML (*activity, event, gateway, sequence flow, lane, data object*) dan serialisasi XML.
   - **Gambar 2.1** *(dari paper)*: *Contoh Diagram Proses Berbasis BPMN 2.0* (Li dkk., 2025, Figure 4/5).
   - Landasan **Evaluasi Lapisan 1 (Kualitas & Fidelitas Model)**: pemisahan kualitas sintaktik, semantik, dan pragmatik (Garaccione dkk., 2024) serta kesesuaian proses berbasis verifikasi pakar (Li dkk., 2025).
4. **2.4 Labeled Property Graph**
   - Konsep node, relasi berarah, dan properti pada Neo4j, *Graph Local Queries*, `MERGE` anti-duplikasi, ***Qualified Dependencies*** untuk relasi berproperti kondisi, serta ***Metadata Knowledge Graphs / Provenance*** (Barrasa & Webber, 2023; Wei & Wu, 2026).
   - **Gambar 2.2** *(dari buku)*: *Struktur Labeled Property Graph dan Qualified Dependencies* (Barrasa & Webber, 2023, Figure 2-2 / Figure 11-2).
5. **2.5 Retrieval-Augmented Generation**
   - **2.5.1 Keterbatasan Vector RAG Prosedural** — mekanisme *chunking–embedding* dan bukti literatur terkait terputusnya urutan/*multi-hop*, kondisi, serta relasi terstruktur pada dokumen teknis/SOP (Bernardi dkk., 2024; Krainovskikh & Samigulin, 2026; Mallouhy dkk., 2026; Wei & Wu, 2026).
   - **2.5.2 Konsep Process-Aware GraphRAG** — arsitektur GraphRAG (*From Search to Reasoning*, *From Opaque to Transparent*, tahapan *Graph-based Indexing* & *Provenance Enrichment*) (Bratanič & Hane, 2025; Wei & Wu, 2026) dan adaptasinya pada graph proses berbasis BPMN (Bernardi dkk., 2024).
     - **Gambar 2.3** *(dari buku)*: *Alur Kerja Komponen Graph-RAG* (Wei & Wu, 2026, Figure 7.6).
6. **2.6 Generasi Kueri Text-to-Cypher**
   - Penerjemahan bahasa alami ke Cypher, *few-shot schema prompting*, ***terminology mapping*** (Bratanič & Hane, 2025), dan *guardrails* eksekusi baca-saja.
   - **Gambar 2.4** *(dari buku)*: *Alur Generasi Kueri Text-to-Cypher pada Pipeline RAG* (Bratanič & Hane, 2025, Figure 4.1).
   - Landasan **Evaluasi Lapisan 2 (Diagnostik Text-to-Cypher)**: pemisahan validitas sintaks, skema, properti, dan hasil eksekusi (Mandilara dkk., 2025), penerimaan kueri ekuivalen (Hornsteiner dkk., 2024), serta uji pemetaan entitas/skema domain (Lehmacher dkk., 2026).
7. **2.7 Evaluasi Sistem Process-Aware GraphRAG**
   - **2.7.1 Evaluasi Retrieval dan Dukungan Bukti** — `Persamaan (2.1)`–`(2.4)` beserta blok `Keterangan:` (*Node-level Precision*, *Node-level Recall*, *Edge-level Recall*, *Claim-level Faithfulness*) (Wei & Wu, 2026; Bratanič & Hane, 2025; Krainovskikh & Samigulin, 2026).
   - **2.7.2 Kategori Pertanyaan dan Rubrik Jawaban** — kategori faktual/urutan/kondisional/*multi-hop*/*abstain* (Bernardi dkk., 2024), `Persamaan (2.5)`–`(2.7)` beserta blok `Keterangan:` (*Answer Correctness* $F_{1,\text{answer}}$, *Abstain Accuracy*, *False Abstain Rate*), serta *Standardized Data Splits* anti-*leakage* (Wei & Wu, 2026).
   - **2.7.3 Evaluasi Aspek Operasional** — `Persamaan (2.8)` beserta blok `Keterangan:` (dekomposisi total latensi $L_{\text{total}} = L_{\text{query}} + L_{\text{retrieval}} + L_{\text{generation}}$) (Hornsteiner dkk., 2024; Wei & Wu, 2026) dan efisiensi konsumsi token (Wei & Wu, 2026).

---

## BAB III — METODOLOGI PENELITIAN

*(Diawali 1 paragraf pengantar bab tanpa sub-judul.)*

1. **3.1 Desain Penelitian**
   - Penelitian pengembangan dan evaluasi kapabilitas sistem (*design, implementation, and layered capability evaluation*) secara bertahap: audit SOP → pemodelan & validasi BPMN → proyeksi Neo4j → pipeline *Process-Aware GraphRAG* → penyusunan set uji → evaluasi berlapis & *error analysis*.
   - **Gambar 3.1** *(wajib)*: *Diagram Alir Tahapan Penelitian* (menggunakan simbol *flowchart* standar: oval, rectangle, diamond, arrow).
   - **Tabel Spesifikasi Lingkungan Perangkat Keras dan Perangkat Lunak** *(catatan adopsi pola Alfonso, 2026)*: spesifikasi mesin uji, Docker Neo4j Community 5.26.5, Python 3.11, `neo4j-graphrag`, dan konfigurasi LLM API.
2. **3.2 Sumber Data dan Pemodelan BPMN**
   - **3.2.1 Inventaris Korpus SOP** — 7 SOP layanan FSM Undip (PDF naratif + tabel DOCX) dan status 2 SOP pilot v2 beku.
     - **Tabel 3.1** *(wajib)*: *Daftar Korpus 7 SOP Layanan Akademik dan Kemahasiswaan FSM Undip* (kolom: `No`, ID Proyek, Nama SOP, Berkas Sumber, Status Pilot/Ekspansi).
   - **3.2.2 Aturan Pemodelan dan Validasi BPMN** — hierarki sumber (PDF utama, DOCX pelengkap), pelestarian ID BPMN, kebijakan tidak mengarang cabang, validasi struktur & semantik.
     - **Gambar 3.2** *(disarankan)*: *Contoh Model BPMN 2.0 SOP Pilot* (cuplikan/diagram dari `results/m2/`).
3. **3.3 Arsitektur Process-Aware GraphRAG**
   - **3.3.1 Proyeksi BPMN ke Neo4j** — skema graph v0.1, konsep *Qualified Dependencies* pada relasi `NEXT_FLOW`, identitas stabil (`sop_id`, `model_id`, `bpmn_element_id`), *provenance*, konstrain/indeks, dan verifikasi *fidelity* (43 node, 70 relasi pada 2 pilot).
     - **Tabel 3.2** *(wajib)*: *Skema Labeled Property Graph Neo4j v0.1* (kolom: `No`, Jenis/Label atau Relasi, Properti Kunci, Keterangan).
     - **Gambar 3.3** *(wajib)*: *Skema Relasi Graph BPMN pada Neo4j*.
   - **3.3.2 Pipeline Retrieval dan Generasi Jawaban** — *Terminology Mapping* (pencocokan entitas/alias) & kueri berparameter + *fallback Text-to-Cypher*, *guardrails* baca-saja (allowlist, `EXPLAIN`, `RoutingControl.READ`, timeout, limit 50), validasi *provenance* bukti, mekanisme *abstain*, serta **1 contoh simulasi (*walkthrough*) konkret** dari pertanyaan SOP Cuti → Cypher → sub-graph bukti → contoh hitung *Node-level Precision/Recall* dan *Faithfulness* *(catatan adopsi pola Alfonso, 2026)*.
     - **Gambar 3.4** *(wajib)*: *Arsitektur Pipeline Process-Aware GraphRAG*.
4. **3.4 Penyusunan Set Uji dan Jawaban Acuan** `[RENCANA — mengacu INT-05]`
   - Pemisahan 12 soal katalog pilot (*development set*) dari set uji final yang dikunci (*locked test set*) mengikuti prinsip *Standardized Data Splits* anti-*leakage* (Wei & Wu, 2026).
   - Kategori pertanyaan (faktual, urutan, kondisional, *multi-hop*, tidak terjawab/*abstain*) dan pengelompokan parafrasa (`grup_kasus`, `parafrasa_dari`) untuk mencegah *leakage*.
   - **Tabel 3.3** *(wajib)*: *Kategori Pertanyaan Uji dan Target Cakupan Kasus* (kolom: `No`, Kategori, Fokus Pengujian, Keterbatasan Vector RAG yang Diuji, Contoh Pola Pertanyaan).
5. **3.5 Metrik dan Prosedur Evaluasi** `[RENCANA — mengacu INT-06]`
   - Definisi operasional 6 lapisan metrik beserta pembilang/penyebut (Graph Fidelity; Diagnostik Text-to-Cypher; *Node-level Precision/Recall*, *Edge/Path Coverage*, & *Faithfulness*; Ketepatan Jawaban 3 tingkat; Abstain Benar/Keliru & Konsistensi Parafrasa; Operasional: dekomposisi latensi $L_{\text{query}}, L_{\text{retrieval}}, L_{\text{generation}}$ & konsumsi token).
   - **Tabel 3.4** *(wajib)*: *Definisi Metrik Evaluasi Berlapis* (kolom: `No`, Lapisan, Metrik, Rumus Pembilang/Penyebut, Rujukan Literatur).
   - Prosedur analisis kesalahan (*error taxonomy*) dan pelaporan terpilah per kategori dan per SOP.
   - **Tabel 3.5** *(disarankan)*: *Taksonomi Kategori Kesalahan Pipeline* (kolom: `No`, Kode/Tahap, Kategori Kesalahan, Definisi).

---

## Ringkasan Total Tabel dan Gambar (BAB I–III)

| Bab | Tabel | Gambar / Diagram |
|---|---|---|
| **Bab I** | `Tabel 1.1` *(opsional)* | — |
| **Bab II** | `Tabel 2.1` | `Gambar 2.1`, `Gambar 2.2`, `Gambar 2.3`, `Gambar 2.4` *(dari paper/buku)* |
| **Bab III** | `Tabel 3.1`–`3.6` *(termasuk Spesifikasi Lingkungan)* | `Gambar 3.1`, `Gambar 3.2`, `Gambar 3.3`, `Gambar 3.4` |
| **Total** | **8 Tabel** | **8 Gambar/Diagram** |

---

## Catatan Acuan Tahap Lanjutan: BAB IV–V & Lampiran (`BLOCKED` hingga eksperimen final disetujui PI)

1. **Basis Bab IV (Hasil dan Pembahasan):** Mengadopsi pola penyajian Informatika FSM Undip (Alfonso, 2026) — menyediakan **Daftar Source Code** (`Source Code 4.x`: parser BPMN, ingest Neo4j, validator *read-only guardrails*, skrip evaluasi 6 lapisan), *preview* visual Neo4j graph (`Gambar 4.x`), tabel hasil terpilah per kategori dan per SOP, grafik dekomposisi latensi ($L_{\text{query}}, L_{\text{retrieval}}, L_{\text{generation}}$), serta tabel analisis *error taxonomy* per kasus gagal.
2. **Basis Bab V (Penutup):** Terdiri atas `5.1 Kesimpulan`, `5.2 Keterbatasan Penelitian`, dan `5.3 Saran` (praktis & akademis).
3. **Rencana Lampiran:** Lampiran 1 (Inventaris 7 SOP & BPMN XML/SVG), Lampiran 2 (Skema Cypher & Konstrain Neo4j), Lampiran 3 (Set Uji & *Ground Truth* + ID Elemen BPMN), dan Lampiran 4 (Log Jawaban, Cypher, dan Hasil Evaluasi 6 Lapisan).
