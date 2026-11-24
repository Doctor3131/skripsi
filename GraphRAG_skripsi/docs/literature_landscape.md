# Peta literatur M1

Status `PENDING_REVIEW` · 2026-11-24. Peta ini mencakup lima studi yang dibaca, satu versi preprint terdahulu, dan tiga buku referensi yang diinventarisasi. Lihat [matriks](../references/literature_matrix.csv) dan [status indeks](../references/scopus_verification.md).

| Pertanyaan desain | Bukti primer | Implikasi dan batas untuk FSM |
|---|---|---|
| Dapatkah BPMN XML diproyeksikan ke LPG? | Uifălean dkk., §3–6, demonstrator XML→Neo4j. [AIS](https://aisel.aisnet.org/isd2014/proceedings2022/knowledge/2/) | Gunakan identitas dan traceability per elemen. Periksa fidelity terhadap SOP secara terpisah dari keberhasilan ingest. |
| Apa manfaat representasi sadar proses dalam QA? | Bernardi dkk., §5, ablation chunking, embedding dan PEFT dengan pertanyaan aktivitas/alur. [Springer](https://link.springer.com/article/10.1007/s10844-024-00898-1) | Tambahkan soal disambiguasi kegiatan lintas SOP. Baseline teks mendapat alur dan kondisi dari BPMN yang sama. |
| Bagaimana menilai Cypher? | Hornsteiner dkk., §6.3 Tabel 5, eksekusi dibanding acuan. [MDPI](https://www.mdpi.com/1999-5903/16/12/438) | Ukur validasi, eksekusi dan relevansi bukti terpisah. Toleransi query ekuivalen dan catat hasil kosong. |
| Kapan evaluasi GraphRAG cocok dengan pertanyaan SOP? | Edge dkk. v2, §3–4, pembanding ringkasan teks global dan retrieval semantik pada pertanyaan global. [arXiv v2](https://arxiv.org/abs/2404.16130v2) | Ambil prinsip pembanding terkontrol dan pengukuran token. Untuk SOP, gunakan unit fakta dan hubungan proses, acuan ahli, dan rubrik abstain. |
| Bagaimana memeriksa kualitas BPMN sebelum ingestion? | Garaccione dkk., metode dan hasil eksperimen kualitas model. [Springer](https://link.springer.com/article/10.1007/s10270-024-01171-3) | Pisahkan sintaks, kelengkapan, dan fidelitas. Minta PI memeriksa model yang semakna tetapi berbeda bentuk serta konflik sumber. |

## Hipotesis untuk review PI

Pada pertanyaan urutan, cabang, dan multi-hop, retrieval berbasis graph BPMN mungkin memudahkan pengambilan bukti relasional dibanding retrieval teks dengan fakta yang setara. Uji per kategori dengan model jawaban dan acuan yang sama. Catat latensi, token dan biaya apabila tersedia. Tetapkan data pengembangan dan set uji terpisah sebelum memilih konfigurasi final. Lima studi ini mendukung pilihan desain dan tidak cukup untuk menetapkan novelty atau keunggulan empiris pada SOP FSM.

Catatan rinci: [pipeline](../references/reading_cards_pipeline.md) dan [evaluasi](../references/reading_cards_evaluation.md).
