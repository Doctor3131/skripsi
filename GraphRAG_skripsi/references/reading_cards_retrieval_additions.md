# Kartu bacaan tambahan — Text-to-Cypher dan QA dokumentasi teknis

Status `PENDING_REVIEW`. Ketiga artikel dibaca dari PDF versi penerbit, dengan bagian dan tabel dicatat untuk penelusuran. Bukti Scopus yang ditemukan berlaku pada level jurnal (`VENUE_ONLY`). [IEEE Access, informasi pengindeksan](https://ieeeaccess.ieee.org/about/bibliometrics/)

## P-T2C-COMPLEX — Mandilara dkk. (2025)

*Decoding the Mystery: How Can LLMs Turn Text Into Cypher in Complex Knowledge Graphs?*, IEEE Access 13, hlm. 80981–81001, DOI `10.1109/ACCESS.2025.3567759`. [IEEE Xplore](https://ieeexplore.ieee.org/document/10990239/) · [Metadata yang disetor penerbit](https://api.crossref.org/works/10.1109/ACCESS.2025.3567759)

- **Masalah dan metode.** Studi membandingkan format skema dan kemampuan LLM menerjemahkan pertanyaan menjadi Cypher. CyVer memeriksa sintaks, skema dan properti, lalu hasil eksekusi dibandingkan dengan hasil query acuan memakai pass@1 dan kemiripan Jaccard (§III, Gambar 1). Unit evaluasi terdiri dari 52 pasangan pertanyaan–Cypher yang disusun manual untuk SustainGraph, dengan variasi kedalaman dan kompleksitas (§IV, Tabel 2–3, Gambar 4).
- **Hasil dan batas.** Pada §V-C, Gambar 6, hanya GPT-4o dan model Qwen besar yang dilaporkan melampaui 50% pertanyaan dengan hasil eksekusi yang tepat; GPT-4o melampaui 90% untuk sintaks. Pertanyaan mencantumkan nama label dan relasi secara eksplisit. Kesulitan sinonim, rujukan implisit, dan perpindahan domain memerlukan uji tersendiri (§VI).
- **Relevansi untuk FSM.** Pisahkan keberhasilan sintaks, kecocokan skema, dan kesetaraan hasil. Audit per tingkat multi-hop dan tambahkan parafrasa yang tidak menyebut label Neo4j.
- **Pertanyaan PI.** (1) Apakah pertanyaan uji harus menyembunyikan semua istilah skema internal? (2) Apakah hasil query yang setara perlu diperiksa sebagai himpunan bukti atau berdasarkan urutan bila pertanyaan meminta langkah?

## P-T2C-DOMAIN — Lehmacher, Kamasoglu, dan Paetzold-Byhain (2026)

*Design and Evaluation of Large Language Model Approaches for Text2Cypher Generation in Domain-Specific Knowledge Graphs*, IEEE Access 14, hlm. 105328–105342, DOI `10.1109/ACCESS.2026.3712468`. [IEEE Xplore](https://ieeexplore.ieee.org/abstract/document/11604135)

- **Masalah dan metode.** Tiga konfigurasi diuji pada graph pengembangan produk virtual BMW: model generik hasil fine-tuning, model yang disesuaikan untuk domain, dan KG-Embed-LLM yang memilih konteks berbasis embedding untuk prompt GPT-4. Dataset validasi berisi 320 pasangan pertanyaan–query, terdiri dari 235 pasangan hasil GPT-4 yang diperiksa manual dan 85 pasangan dari ahli. Acuan dihasilkan dengan mengeksekusi Cypher tervalidasi. Metrik utama adalah exact-match hasil retrieval (§III–IV, Tabel 1).
- **Hasil dan batas.** KG-Embed-LLM mencapai 96,88%, KG-Finetune-LLM 90,31%, dan baseline generik 55,00% (Tabel 3). Analisis membedakan kesalahan pemetaan entitas, pilihan dan arah relasi, serta traversal (Tabel 5). Studi memakai satu ontologi khusus yang relatif kecil dengan pertanyaan yang telah dirumuskan jelas. Robustness terhadap salah ketik, pertanyaan tidak lengkap, dan ambiguitas masih terbuka (§V-B).
- **Relevansi untuk FSM.** Skema yang cocok dengan pertanyaan membantu tahap Cypher. Tetap ukur pemilihan SOP, arah `FLOWS_TO`, kondisi gateway dan kelengkapan jalur. Embedding di studi ini mendukung penyiapan prompt Cypher, sehingga angka di atas tidak mengukur perbandingan graph dengan RAG terhadap potongan dokumen.
- **Pertanyaan PI.** (1) Perlukah sampel soal ambigu dan salah ketik diberi kategori tersendiri? (2) Apakah skema yang diberikan pada prompt harus dibatasi per SOP atau menyertakan seluruh graph?

## P-RAG-TECHDOC — Krainovskikh dan Samigulin (2026)

*Domain-Adapted Retrieval-Augmented Generation for Technical Documentation: Enhancing Reliability and Faithfulness in Technical QA*, IEEE Access 14, hlm. 36016–36024, DOI `10.1109/ACCESS.2026.3668910`. [IEEE Xplore](https://ieeexplore.ieee.org/abstract/document/11415606)

- **Masalah dan metode.** Studi memakai korpus 20.000 manual teknis dwibahasa. Ablasi membandingkan BGE-M3 umum dengan konfigurasi adaptasi embedding, reranking dua tahap, dan audit/penulisan ulang query. Evaluasi held-out memakai pertanyaan yang dipilih agar bisa dijawab dari satu chunk yang dapat diambil. Dua ahli meninjau pasangan QA (§III–IV).
- **Hasil dan batas.** Tabel 4 melaporkan Recall@5 0,67 → 0,86 dan MRR 0,52 → 0,80, dengan latensi 450 → 950 ms. Kesalahan yang tersisa meliputi potongan hampir identik antarversi, bukti di tabel atau diagram yang tidak tercakup ekstraksi teks, dan rujukan silang antarbagian (§V-C). Ablasi membandingkan konfigurasi retrieval teks. Evaluasi langsung terhadap GraphRAG, SOP FSM, dan pertanyaan yang memerlukan bukti lintas chunk masih terbuka.
- **Relevansi untuk FSM.** Kemiripan istilah dan rujukan silang layak diuji sebagai penyebab retrieval keliru pada SOP yang berdekatan. Baseline vector RAG perlu dicatat konfigurasi chunking, model embedding, `top-k`, dan cakupan metadata agar hasil per kategori dapat ditafsirkan.
- **Pertanyaan PI.** (1) Apakah baseline akan memakai pembatas SOP yang setara dengan filter graph? (2) Apakah pertanyaan lintas langkah perlu diberi subkategori berdasarkan bukti tersebar di beberapa chunk?
