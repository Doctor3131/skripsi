# Keputusan Penulisan Skripsi — Process-Aware GraphRAG SOP FSM

Catatan keputusan yang disepakati peneliti untuk penyusunan naskah di `GraphRAG_skripsi/`.

## 2026-11-30 — Fokus kapabilitas Process-Aware GraphRAG (tanpa komparasi Vector RAG langsung)

- **Keputusan:** Penelitian berfokus pada perancangan, implementasi, dan evaluasi kemampuan *Process-Aware GraphRAG* (BPMN 2.0 XML + Neo4j LPG + *Text-to-Cypher* tervalidasi) untuk menangani empat kasus keterbatasan *Vector RAG* prosedural yang teridentifikasi dari literatur, tanpa menjalankan eksperimen pembanding *Vector RAG* secara langsung.
- **Empat kasus target dari literatur:**
  1. Urutan proses dan rujukan lintas langkah (*multi-hop*) — Krainovskikh & Samigulin (2026); Bernardi dkk. (2024); Wei & Wu (2026).
  2. Kondisi percabangan dan jalur bawaan (*gateway*) — Bernardi dkk. (2024); Barrasa & Webber (2023).
  3. Relasi terstruktur aktor, aktivitas, dan dokumen (*structural provenance*) — Barrasa & Webber (2023); Mallouhy dkk. (2026); Li dkk. (2025).
  4. Pertanyaan tidak terjawab (*abstain*) dan ketertelusuran bukti — Krainovskikh & Samigulin (2026); Bratanič & Hane (2025); Wei & Wu (2026).
- **Batas klaim wajib:** Tidak mengklaim "lebih unggul dari *Vector RAG* pada korpus SOP FSM" secara empiris; fokus klaim adalah kapabilitas, kelengkapan bukti, ketepatan jawaban, *faithfulness*, *abstain*, serta analisis kegagalan per lapisan.

## 2026-11-30 — Cakupan sumber referensi final (8 paper terindeks venue Scopus + 3 buku) dan Opsi B

- **Keputusan sumber literatur:** Naskah Bab I–III hanya menggunakan **8 paper berstatus `VENUE_ONLY`** (jurnal terindeks Scopus: Bernardi dkk., 2024; Garaccione dkk., 2024; Hornsteiner dkk., 2024; Li dkk., 2025; Mandilara dkk., 2025; Mallouhy dkk., 2026; Lehmacher dkk., 2026; Krainovskikh & Samigulin, 2026) dan **3 buku referensi** (Barrasa & Webber, 2023; Bratanič & Hane, 2025; Wei & Wu, 2026).
- **Sumber dikecualikan dari naskah:** 4 paper berstatus `NOT_VERIFIED` (Uifălean dkk., 2022; Edge dkk., 2025; Achmad dkk., 2026; Sumardiyono dkk., 2026) serta OMG (2014) tidak digunakan dalam rancangan dan naskah skripsi.
- **Penerapan Opsi B:** Memperkaya teori Bab I–II dengan konsep dari 3 buku (*Qualified Dependencies*, *Graph Local Queries*, *Terminology Mapping*, *From Opaque to Transparent*, *Node-level Precision & Edge-level Recall*, *Standardized Data Splits*) serta menyelaraskan metrik Bab III (Lapisan 3: *Node-level Precision/Recall* & *Edge/Path Coverage*; Lapisan 6: dekomposisi latensi $L_{\text{query}}$, $L_{\text{retrieval}}$, $L_{\text{generation}}$ dan konsumsi token).

## 2026-11-30 — Struktur Bab I–III, evaluasi 6 lapisan, dan format UNDIP

- **Template resmi:** Mengacu pada `templates/02. Template dan Format Penulisan Skripsi V. 2024.10.docx` dan ringkasannya di `templates/template_skripsi_informatika_undip.md` serta 5 prompt di `templates/prompts_penulisan_bab.md`.
- **Urutan Bab II (diperbarui 2026-12-01):** `2.1 Penelitian Terdahulu` (`Tabel 2.1` 5 kolom untuk 8 studi primer + 3 *textbook*) diikuti landasan teori (`2.2`–`2.6`) dan bagian evaluasi (`2.7 Evaluasi Sistem Process-Aware GraphRAG`). Mengikuti gaya Informatika FSM Undip (Alfonso, 2026), Bab II memakai **4 gambar dari *paper*/*textbook*** (`Gambar 2.1`–`2.4`), **8 rumus bernomor** (`Persamaan (2.1)`–`(2.8)`) dengan blok `Keterangan:` vertikal, **tanpa pseudocode algoritma**, dan **tanpa sub-bab Kerangka Pemikiran** (alur penelitian ditempatkan langsung pada Bab III `3.1`).
- **Evaluasi 6 lapisan:** (1) Fidelitas BPMN → Graph, (2) Diagnostik *Text-to-Cypher*, (3) Kelengkapan & Ketepatan Bukti + *Faithfulness*, (4) Ketepatan Jawaban 3 tingkat (*benar/sebagian/salah*), (5) *Abstain* Benar/Keliru & Konsistensi Parafrasa, dan (6) Operasional (latensi & token).
- **Outline terkunci:** Disimpan di `drafts/outline_proposal_bab_i_iii.md`.
- **Aturan visual sementara:** Semua gambar dan *flowchart* dicatat dalam bentuk Markdown/Mermaid terlebih dahulu di `figures/` sebelum dibuat ulang sebagai gambar final.
