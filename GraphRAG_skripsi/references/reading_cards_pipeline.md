# Kartu bacaan M1 — BPMN, process QA, dan Text-to-Cypher

Status pembacaan `READ`, menunggu review PI. Nomor halaman mengacu ke PDF lokal atau halaman jurnal yang disebut. Status indeks dan tanggal cek dirinci di [log Scopus](scopus_verification.md).

## P-BPMN-LPG — Uifălean, Ghiran, dan Buchmann (2022)

- **Masalah dan metode.** Studi Design Science membangun konverter BPMN 2.0 XML ke Neo4j LPG. Model Java di memori dan Spring Data Neo4j memetakan kelas ke label/properti dan referensi ke relasi. Demonstrator menavigasi model ekosistem layanan yang diekspor dari Signavio. Lihat §3–5 dan Gambar 1–2. [AIS eLibrary](https://aisel.aisnet.org/isd2014/proceedings2022/knowledge/2/)
- **Unit dan hasil.** Unit demonstrasi adalah elemen model dan konteks node. §6 Tabel 1 melaporkan 3 ms via Bolt untuk node dengan lebih dari enam relasi dan 2 ms untuk satu relasi. Halaman browser lengkap memerlukan 863 dan 830 ms. Angka mengukur pengambilan resource, bukan pipeline QA. Evaluasi terbatas pada pengujian perangkat lunak dan demonstrasi. §4 menjelaskan kendala message flow dan subprocess, termasuk relasi navigasi inferensial `JUMP_TO`.
- **Implikasi untuk FSM.** Gunakan mapping beridentitas stabil, periksa arah relasi dan cakupan elemen, serta lacak sumber kondisi. Pisahkan relasi yang langsung berasal dari XML dari relasi turunan jika kelak diperkenalkan. Paper tidak menguji kecocokan terhadap narasi SOP atau akurasi jawaban.
- **Pertanyaan PI.** (1) Apakah daftar construct yang diuji perlu diperluas sebelum memodelkan lima SOP lain? (2) Bukti mana yang cukup untuk menilai kesetiaan branch: kondisi, urutan, hasil akhir, atau ketiganya?

## P-BPLLM — Bernardi, Casciani, Cimitile, dan Marrella (2024)

- **Masalah dan metode.** BPLLM menggabungkan retrieval vektor, chunking yang mempertahankan konteks proses, dan fine-tuning. Representasi yang dibandingkan mencakup BPMN dan DFG yang dinarasikan. Studi memakai Food Delivery, Reimbursement dan E-commerce. Evaluasi utama memakai Food Delivery dan pertanyaan biner tentang ada/tidaknya aktivitas atau alur langsung. §5.1–5.2, hlm. 1617–1621. [Springer](https://link.springer.com/article/10.1007/s10844-024-00898-1)
- **Metrik dan temuan.** Accuracy biner memakai (TP+TN)/(TP+TN+FP+FN). Tabel 3, hlm. 1623, melaporkan 90,38% untuk BPMN dan 87,50% untuk DFG naratif dengan embedding all-MiniLM-L6-v2 dan Llama 3.1 8B Instruct. Tabel 4, hlm. 1624, melaporkan 92,31% untuk Food Delivery dengan PEFT int4 dan 80,53% saat Food Delivery digabung dengan E-commerce dalam konfigurasi int4. Pertanyaan kualitatif mencakup gateway dan jalur (§5.3.1). Materi eksperimen tersedia dari [paket penulis](https://zenodo.org/doi/10.5281/zenodo.13342039).
- **Batas dan implikasi FSM.** §6 membahas variasi respons dan generalisasi. Ukuran accuracy biner tidak sepadan dengan kualitas jawaban bebas. Miripnya nama kegiatan lintas model memberi dasar uji disambiguasi dua SOP. Inferensi proyek: model proses merupakan sumber informasi baseline yang layak bila fakta dan cakupannya setara.
- **Pertanyaan PI.** (1) Kapan resolver harus meminta klarifikasi SOP yang dimaksud? (2) Apakah soal ada/tidaknya relasi perlu diberi strata tersendiri dari pertanyaan kondisional dan multi-hop?

## P-T2C — Hornsteiner dkk. (2024)

- **Masalah dan metode.** Chatbot memilih graph, menyusun prompt dengan skema dan konteks, menghasilkan Cypher, menjalankan pemeriksaan dan mencoba koreksi, lalu menyusun jawaban dari hasil query. Evaluasi generasi query memakai CLEVR dan membandingkan zero-shot dengan empat contoh. Ada 500 pertanyaan per kondisi, dengan pertanyaan Inggris, gold query, dan hasil referensi. Lihat §4–6.3, khususnya hlm. 19–20. [MDPI](https://www.mdpi.com/1999-5903/16/12/438)
- **Metrik dan hasil.** Execution accuracy menilai hasil yang benar, sehingga variasi query ekuivalen dapat diterima. Tabel 5 melaporkan 61,0% pada zero-shot dan 92,8% pada few-shot. Error sintaks turun dari 48 ke 0, error semantik yang dicatat turun dari 20 ke 0. Studi juga memeriksa jawaban teks karena hasil kosong dapat menjawab pertanyaan tipe ya/tidak. Lihat §6.3–6.4.
- **Batas dan implikasi FSM.** §7 membahas kerahasiaan data dan hak akses akun. CLEVR mengukur konteks berbeda dari SOP Indonesia. Untuk FSM, pisahkan penolakan validator, kesalahan Neo4j, kesalahan memilih SOP/anchor, kecocokan evidence, dan kesalahan jawaban. Perbandingan hasil query lebih informatif daripada kesamaan string Cypher. Jika contoh digunakan, pisahkan dari test set.
- **Pertanyaan PI.** (1) Apakah setiap soal final perlu gold query atau cukup gold evidence dan acuan jawaban? (2) Apakah koreksi query akan dievaluasi sebagai konfigurasi terpisah dengan anggaran percobaan dan latensi yang dicatat?

## Koleksi tambahan

Untuk pemodelan prosedur menjadi BPMN dan studi RAG pada korpus SOP, lihat [kartu SOP dan BPMN](reading_cards_process_additions.md). Untuk generasi Cypher pada graph kompleks dan dokumentasi teknis berbasis RAG, lihat [kartu retrieval tambahan](reading_cards_retrieval_additions.md). Path PDF BPLLM yang baru tercatat di matriks; checksum identik dengan PDF sebelumnya.
