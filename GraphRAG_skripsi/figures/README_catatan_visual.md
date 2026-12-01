# Catatan Visual: Daftar Tabel dan Gambar (BAB I–III)

> **Aturan tahap ini:** Semua gambar, diagram, dan *flowchart* cukup dicatat dalam bentuk Markdown/Mermaid terlebih dahulu. Gambar final dibuat ulang secara terpisah mengikuti aturan template UNDIP (tanpa garis tepi, ukuran teks dalam gambar setara 12 pt, *flowchart* memakai simbol standar).

## Daftar Gambar / Diagram yang Direncanakan

| Nomor | Bab / Sub-bab | Deskripsi | Sumber / Status |
|---|---|---|---|
| **Gambar 2.1** | `2.3 Pemodelan Proses BPMN` | Contoh diagram proses berbasis BPMN 2.0 | Sumber: Li dkk. (2025), *Figure 4/5* (placeholder tercatat di `../drafts/bab-ii/tinjauan_pustaka.md`) |
| **Gambar 2.2** | `2.4 Labeled Property Graph` | Struktur *Labeled Property Graph* dan *Qualified Dependencies* | Sumber: Barrasa & Webber (2023), *Figure 2-2* / *Figure 11-2* hlm. 191 (placeholder tercatat di `../drafts/bab-ii/tinjauan_pustaka.md`) |
| **Gambar 2.3** | `2.5.2 Konsep Process-Aware GraphRAG` | Alur kerja komponen *Graph-RAG* | Sumber: Wei & Wu (2026), *Figure 7.6* Bab 7 (placeholder tercatat di `../drafts/bab-ii/tinjauan_pustaka.md`) |
| **Gambar 2.4** | `2.6 Generasi Kueri Text-to-Cypher` | Alur generasi kueri *Text-to-Cypher* pada *pipeline* RAG | Sumber: Bratanič & Hane (2025), *Figure 4.1* Bab 4 (placeholder tercatat di `../drafts/bab-ii/tinjauan_pustaka.md`) |
| **Gambar 3.1** | `3.1 Desain Penelitian` | *Flowchart* tahapan penelitian (audit SOP → BPMN → Neo4j → GraphRAG → set uji → evaluasi) | Belum dibuat (siapkan versi Mermaid/Markdown) |
| **Gambar 3.2** | `3.2.2 Aturan Pemodelan BPMN` | Contoh model BPMN 2.0 SOP pilot | SVG pratinjau tersedia di `../../GraphRAG_Implementation/results/m2/` |
| **Gambar 3.3** | `3.3.1 Proyeksi BPMN ke Neo4j` | Skema relasi graph BPMN pada Neo4j v0.1 | Belum dibuat (rujuk `bpmn_graph_schema_contract.md`) |
| **Gambar 3.4** | `3.3.2 Pipeline Retrieval & Jawaban` | Arsitektur pipeline *Process-Aware GraphRAG* | Belum dibuat (rujuk `text_to_cypher_contract.md`) |

## Daftar Tabel yang Direncanakan

| Nomor | Bab / Sub-bab | Deskripsi | Sumber Data |
|---|---|---|---|
| **Tabel 1.1** *(opsional)* | `1.1 Latar Belakang` | Pemetaan keterbatasan *Vector RAG* prosedural | Draf tersedia di `../drafts/bab-i/pendahuluan.md` |
| **Tabel 2.1** | `2.1 Penelitian Terdahulu` | Matriks perbandingan 8 studi primer (`VENUE_ONLY`) | Draf tersedia di `../drafts/bab-ii/tinjauan_pustaka.md` (sumber: `../references/literature_matrix.csv`) |
| **Tabel 3.1** | `3.2.1 Inventaris Korpus SOP` | Daftar 7 SOP layanan FSM Undip dan status pilot/ekspansi | `../../GraphRAG_Implementation/docs/data_inventory.csv` |
| **Tabel 3.2** | `3.3.1 Proyeksi BPMN ke Neo4j` | Skema *Labeled Property Graph* Neo4j v0.1 | `../../GraphRAG_Implementation/docs/bpmn_graph_schema_contract.md` |
| **Tabel 3.3** | `3.4 Penyusunan Set Uji` | Kategori pertanyaan uji dan target cakupan kasus | `../../GraphRAG_Implementation/docs/pilot_test_plan.md` |
| **Tabel 3.4** | `3.5 Metrik dan Evaluasi` | Definisi metrik evaluasi berlapis (6 lapisan + pembilang/penyebut) | `../decisions/writing_decisions.md` |
| **Tabel 3.5** *(disarankan)* | `3.5 Metrik dan Evaluasi` | Taksonomi kategori kesalahan pipeline | `../../GraphRAG_Implementation/docs/pilot_test_plan.md` |
