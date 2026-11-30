# Kerangka proposal skripsi Process-Aware GraphRAG untuk SOP FSM Undip

**Status** `PENDING_REVIEW`. Kerangka Bab I–III untuk pembahasan dengan pembimbing.

## Bab I — Pendahuluan

**Judul sementara.** *Evaluasi Process-Aware GraphRAG Berbasis BPMN dan Text-to-Cypher untuk Menjawab Pertanyaan SOP Layanan FSM Universitas Diponegoro.*

Pertanyaan SOP seperti langkah setelah pelaporan, kondisi yang menentukan cabang, dan pihak yang menerima dokumen bergantung pada hubungan antarelemen proses. Vector RAG mengambil potongan berdasarkan relevansi terhadap pertanyaan. Saat bukti tersebar, potongan yang terambil dapat memuat aktivitas yang relevan tetapi kehilangan urutan atau kondisi yang menghubungkannya. Studi pada dokumentasi teknis dan generasi BPMN mendukung pengujian atas kemungkinan ini pada SOP FSM. [Kartu evaluasi SOP dan BPMN](../references/reading_cards_process_additions.md) · [Kartu evaluasi retrieval](../references/reading_cards_retrieval_additions.md)

**Rumusan masalah utama.** Bagaimana perbandingan ketepatan jawaban dan kelengkapan bukti antara process-aware GraphRAG dan vector RAG pada pertanyaan SOP layanan FSM Undip?

**Tujuan.** Mengukur kedua sistem dengan informasi sumber yang setara, memeriksa perbedaan pada pertanyaan faktual, urutan, kondisional, dan multi-hop, serta menganalisis kesalahan retrieval, jawaban, dan abstain. Dugaan awalnya, representasi hubungan proses dapat membantu khususnya pada pertanyaan urutan, cabang, dan multi-hop.

## Bab II — Tinjauan Pustaka

Uraikan SOP dan representasinya dengan BPMN 2.0, pemetaan elemen BPMN ke *labeled property graph* di Neo4j, retrieval berbasis vektor dan graph, Text-to-Cypher, serta jawaban LLM berbasis bukti. Sintesis penelitian terkait menurut sumber data, jenis tugas, teknik retrieval, pembanding, dan metrik. Letakkan studi generasi BPMN sebagai dasar representasi proses dan studi QA sebagai dasar evaluasi retrieval dan jawaban. [Peta literatur](../docs/literature_landscape.md) · [Matriks referensi](../references/literature_matrix.csv)

## Bab III — Metodologi Penelitian

- **Data.** Tujuh SOP sebagai korpus induk. Dua BPMN v2 beku, cuti akademik dan aktif setelah cuti, menjadi pilot. Cakupan eksperimen utama ditetapkan bersama pembimbing.
- **Sistem yang dibandingkan.** GraphRAG memproyeksikan BPMN ke Neo4j, menghasilkan dan memvalidasi Cypher, lalu memberi hasil retrieval kepada LLM. Vector RAG mengambil potongan teks dari ekspor BPMN yang sama. Ekspor mencakup aktivitas, aktor, dokumen, urutan, kondisi, dan jalur bawaan. Gunakan model jawaban, temperatur, aturan penggunaan bukti, dan rubrik yang sama.
- **Pertanyaan dan penilaian.** Perlakukan 12 kasus pilot sebagai data pengembangan. Buat set uji terpisah dengan jawaban acuan dan bukti yang ditinjau, termasuk parafrasa dan pertanyaan yang informasinya tidak tersedia. Nilai ketepatan jawaban sebagai benar, sebagian, atau salah. Ukur precision dan recall bukti, abstain benar dan keliru, serta latensi dan token. Catat kegagalan Cypher dan pemilihan SOP secara terpisah.
- **Analisis.** Bandingkan hasil kedua sistem pada pertanyaan yang sama, lalu laporkan per kategori dan SOP. Telusuri apakah jawaban keliru disebabkan bukti tidak terambil, bukti kurang relevan, atau penyusunan jawaban. [Rencana evaluasi pilot](../../GraphRAG_Implementation/docs/pilot_test_plan.md)

**Keputusan untuk review pembimbing.** Tetapkan cakupan SOP eksperimen utama, cara menyetarakan konteks dan mengatur chunking baseline, serta ukuran set uji dan penilai acuan. Ekspor Scopus digunakan untuk melengkapi status indeks referensi. Hasil pilot masih dalam review dan dipakai untuk menyusun rancangan evaluasi.
