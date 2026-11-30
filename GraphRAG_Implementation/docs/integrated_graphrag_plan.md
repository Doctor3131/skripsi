# Rencana implementasi dan evaluasi GraphRAG SOP FSM

**Status** `PENDING_REVIEW` · Usulan untuk M5–M6. Kode dan konfigurasi eksperimen akan mengikuti keputusan PI. Rencana ini berangkat dari dua BPMN pilot v2 beku, skema Neo4j v0.1, Text-to-Cypher v3, dan katalog 12 soal eksplorasi. [Rancangan terpadu](../../GraphRAG_skripsi/docs/literature_improvement_options.md) · [Laporan pilot](pilot_evaluation_report.md)

## Pertanyaan dan rancangan pembanding

Apakah pipeline GraphRAG terpadu menghasilkan bukti yang lebih lengkap dan jawaban yang lebih tepat dibanding RAG teks yang menerima fakta BPMN setara, terutama untuk pertanyaan urutan, percabangan, dan beberapa langkah?

| Konfigurasi | Cara memperoleh bukti | Peran |
|---|---|---|
| **GraphRAG terpadu** | Cocokkan aktivitas atau dokumen dalam cakupan SOP. Pilih kueri baca berparameter untuk pola yang dikenali. Gunakan Text-to-Cypher tervalidasi untuk pola lain. | Sistem yang diuji |
| **RAG teks** | Cari potongan teks dari ekspor BPMN yang membawa fakta dan ID sumber setara. Gunakan embedding yang mendukung Bahasa Indonesia dan pilih ukuran potongan serta top-k pada data pengembangan. | Pembanding utama |
| **Text-to-Cypher v3** | Gunakan versi pipeline saat ini dengan validator terbaru. | Pembanding internal opsional untuk menilai perubahan engineering; aktifkan atau lepas satu komponen per uji jika ingin mengestimasi kontribusinya. |

Komparasi utama memberi kedua sistem cakupan SOP/model, pertanyaan, versi fakta, batas token konteks, model dan instruksi jawaban, temperatur, serta kebijakan abstain yang sama. Catat token aktual yang digunakan. Tambahkan uji tanpa ID SOP untuk mengukur kemampuan GraphRAG memilih cakupan. Jika kedua sistem dibandingkan pada kondisi tanpa ID, keduanya harus mendapat masukan pengguna yang sama. Selisih komparasi utama berlaku untuk kedua pipeline secara keseluruhan. [Bernardi dkk., *BPLLM*, §4.3 dan §5](https://link.springer.com/article/10.1007/s10844-024-00898-1) · [Edge dkk., *From Local to Global*, v2 §3–4](https://arxiv.org/html/2404.16130v2)

## Urutan kerja dan bukti selesai

ID `INT-01`–`INT-07` berlaku untuk rencana ini. Tugas pelaksanaan di bawah berstatus `TODO`.

| Tahap | Pekerjaan dan keluaran | Pemeriksaan sebelum lanjut |
|---|---|---|
| **INT-01 · Bekukan kondisi awal** | Catat commit, versi skema dan BPMN, hash prompt dan katalog, manifest ingest, versi model yang tersedia, dan konfigurasi validator. Ambil trace PILOT-04, 05, dan 06 sebagai kasus diagnosis. | Ringkasan lama dapat dihitung ulang. Hasil uji tambahan PILOT-04 tetap terpisah dari run 12 soal. [Laporan pilot](pilot_evaluation_report.md) |
| **INT-02 · Siapkan fakta setara** | Buat ekspor deterministik per aktivitas atau potongan alur. Simpan `sop_id`, `model_id`, ID BPMN, jenis elemen, dan fakta yang tampak pada graph. Susun matriks SOP → BPMN → Neo4j dan teks. | Cocokkan aktivitas, aktor atau lane, arah alur, kondisi, jalur bawaan, akhir, dan asosiasi dokumen. Cek bahwa potongan tetap memperlihatkan hubungan asal–relasi–tujuan. PI meninjau perbedaan yang memengaruhi makna. [Uifălean dkk., §3–6](https://aisel.aisnet.org/isd2014/proceedings2022/knowledge/2/) · [Garaccione dkk., §4.3 dan §6](https://link.springer.com/article/10.1007/s10270-024-01171-3) |
| **INT-03 · Integrasikan retrieval graph** | Buat katalog berversi untuk pencocokan nama/alias SOP dan elemen. Mulai dengan dua pola kueri berparameter, yaitu langkah berikutnya dan jalur bawaan. Untuk pola lain, jalankan Text-to-Cypher melalui validator yang sama. Cakupan ambigu memicu klarifikasi. | Uji SOP keliru, alias, arah relasi, jalur bawaan, pola yang jatuh ke Text-to-Cypher, dan bukti kosong. Pastikan kueri tetap memakai parameter, pembatasan cakupan, validasi baca, timeout, serta batas hasil. [Lehmacher dkk., §III-C dan §IV](https://doi.org/10.1109/ACCESS.2026.3712468) · [Mandilara dkk., §III dan §V](https://doi.org/10.1109/ACCESS.2025.3567759) · [Bratanič & Hane, §5.1–5.2](https://www.manning.com/books/essential-graphrag) |
| **INT-04 · Siapkan pembanding teks dan format jawaban** | Indeks ekspor INT-02. Tetapkan top-k dan ukuran potongan memakai data pengembangan. Bentuk konteks dengan ID bukti yang dapat dirujuk kedua sistem. Simpan bukti yang ditemukan dan relasi klaim → ID bukti yang dipilih model. | Trace dapat membedakan fakta yang tidak ditemukan, fakta yang ditemukan tetapi terlewat, serta klaim yang tidak didukung rujukannya. Jalankan diagnosis dengan bukti acuan dan kueri acuan pada subset. [Bernardi dkk., §4.3 dan §5](https://link.springer.com/article/10.1007/s10844-024-00898-1) · [Hornsteiner dkk., §6.3](https://www.mdpi.com/1999-5903/16/12/438) · [Bratanič & Hane, §8.2](https://www.manning.com/books/essential-graphrag) |
| **INT-05 · Susun dan kunci set uji** | Pertahankan 12 soal pilot untuk pengembangan. Susun soal baru per SOP dan kategori dengan status keterjawaban, fakta wajib, bukti minimum dan alternatif yang sah. Kelompokkan parafrasa dan soal yang menguji fakta proses sama sebelum pembagian. | PI memeriksa pertanyaan, jumlah per kategori, acuan, rubrik dan kebijakan pengujian. Bekukan soal, versi sistem, dan konfigurasi sebelum run komparatif. Set uji tidak dipakai untuk memilih prompt, alias, pola kueri, atau top-k. [Wei & Wu, §9.2–9.3](https://doi.org/10.1002/9781394374717) · [Lehmacher dkk., §III-B.6 dan §IV-B](https://doi.org/10.1109/ACCESS.2026.3712468) |
| **INT-06 · Jalankan dan nilai komparasi** | Jalankan kedua sistem pada set uji yang sama setelah persetujuan PI untuk protokol dan penggunaan model. Simpan per kasus konfigurasi, kueri atau hasil pencarian teks, bukti, jawaban, latensi dan token. Nilai jawaban tanpa label sistem jika memungkinkan. | PI meninjau kasus gagal dan sebagian, memeriksa ringkasan per SOP/kategori, serta dapat menghitung ulang dari trace. Laporkan pasangan hasil dan jumlah data yang tersedia. [Edge dkk., v2 §3–4](https://arxiv.org/html/2404.16130v2) · [Krainovskikh & Samigulin, §IV–V](https://doi.org/10.1109/ACCESS.2026.3668910) |
| **INT-07 · Putuskan perluasan** | Tinjau hasil dua SOP dan audit lima SOP tambahan menggunakan INT-02. Periksa cakupan konstruk BPMN dan ketersediaan soal kondisional. Jika PI menyetujui perluasan, bekukan model, ekspor, dan set uji versi berikutnya. | Setiap SOP tambahan memiliki BPMN yang ditinjau, manifest, dan bukti kesetaraan. Kasus SOP baru yang ingin dipakai untuk menguji generalisasi dikeluarkan dari tuning, contoh prompt, dan penyusunan alias manual. [Uifălean dkk., §3–6](https://aisel.aisnet.org/isd2014/proceedings2022/knowledge/2/) · [Wei & Wu, §9.3](https://doi.org/10.1002/9781394374717) |

INT-03, INT-04, dan penyusunan awal soal INT-05 dapat berjalan setelah inventaris fakta INT-02 tersedia. Penilaian komparatif menunggu persetujuan INT-05. Untuk dokumen yang tidak menjelaskan suatu tindakan, anotasi menyatakan batas informasi sumber. Kegagalan menemukan hasil dicatat menurut tahap dan tidak otomatis dinilai abstain benar.

## Metrik dan format evidence

| Lapisan | Metrik yang diusulkan |
|---|---|
| **Primer · ketepatan jawaban** | Jumlah jawaban benar penuh dibagi jumlah soal yang dapat dijawab. Jawaban sebagian, salah, abstain keliru, dan kegagalan pipeline tetap masuk penyebut. |
| **Primer · kelengkapan retrieval** | Jumlah fakta wajib yang didukung bukti yang diambil dibagi jumlah fakta wajib. Laporkan per SOP dan kategori. Untuk urutan dan cabang, periksa arah, posisi, serta kondisi atau penanda jalur bawaan yang relevan. |
| **Pendukung · dukungan klaim dan abstain** | Klaim yang didukung rujukannya dibagi klaim yang dihasilkan pada jawaban substantif. Abstain benar dibagi soal tidak terjawab dan abstain keliru dibagi soal dapat dijawab. Laporkan kegagalan pipeline terpisah. |
| **Diagnostik · pemilihan SOP dan kueri** | Pada uji tanpa ID, ukur ketepatan pemilihan SOP dan hasil klarifikasi. Pada GraphRAG, laporkan kelulusan validator, `EXPLAIN` dan eksekusi dengan jumlah percobaan masing-masing. Nilai hasil terhadap bukti acuan dan terima kueri atau bukti yang ekuivalen. |
| **Operasional** | Laporkan median latensi per tahap dan end-to-end, token masuk/keluar, serta biaya bila tercatat. Pisahkan biaya persiapan data dari biaya menjawab pertanyaan. |

Simpan run ID, hash data/prompt, versi model, cakupan, jalur retrieval, kueri dan parameter tervalidasi atau potongan teks, bukti yang ditemukan, bukti yang dikutip, jawaban, dan penilaian per kasus. Pada set kecil, utamakan jumlah kasus, selisih berpasangan, dan contoh kegagalan agar hasil dapat diperiksa. [Hornsteiner dkk., §6.3–6.4](https://www.mdpi.com/1999-5903/16/12/438) · [Mandilara dkk., §III dan §V](https://doi.org/10.1109/ACCESS.2025.3567759) · [Wei & Wu, §9.1–9.3](https://doi.org/10.1002/9781394374717)

## Lokasi artefak evaluasi

| Artefak | Lokasi |
|---|---|
| Soal dan acuan | `../../data/evaluation/` dari direktori dokumen ini. Salin [template CSV komparasi](../../data/evaluation/comparative_test_template.csv) ke nama set uji berversi sebelum mengisi soal. |
| Keluaran per sistem | `results/m5/runs/<run-id>/` dari root aplikasi. Gunakan ID berbeda untuk GraphRAG dan RAG teks serta `id_kasus` yang sama untuk soal yang dipasangkan. Simpan `konfigurasi.json`, `hasil.jsonl`, dan `ringkasan.csv` mengikuti struktur pilot. |
| Laporan komparasi | [Laporan feasibility lokal](../results/m5/feasibility_report.md). Tautkan kedua run dan isi metrik, analisis kesalahan, serta bukti review. Direktori hasil mengikuti aturan pengabaian Git yang sudah berlaku. |
| Keputusan PI | [Decision log](decision_log.md). Catat putusan beserta tanggal dan rujukan laporan setelah review. |

Untuk CSV, gunakan `grup_kasus` pada pertanyaan yang berbagi fakta acuan dan `parafrasa_dari` untuk merujuk soal asal jika ada. Catat fakta wajib dan ID BPMN sebagai daftar dipisahkan titik koma. Gunakan kolom bukti alternatif untuk mencatat himpunan bukti ekuivalen yang diterima. Template memiliki kolom tambahan untuk komparasi. Runner pilot tetap menggunakan katalog eksplorasi.

## Artikel yang mendasari keputusan

| Artikel | Keputusan yang didukung dan batas penggunaan |
|---|---|
| **Uifălean, Ghiran & Buchmann (2022), *From BPMN Models to Labelled Property Graphs*, §3–6** | Pemetaan XML ke LPG dan navigasi model. Studi demonstrator mendukung representasi graph. [AIS](https://aisel.aisnet.org/isd2014/proceedings2022/knowledge/2/) |
| **Garaccione dkk. (2024), *Gamification of business process modeling education*, §4.3 dan §6** | Pisahkan kualitas struktur dan kesesuaian makna saat mengaudit BPMN. Rubrik studi pendidikan perlu disesuaikan ke fakta SOP. [Springer](https://link.springer.com/article/10.1007/s10270-024-01171-3) |
| **Bernardi dkk. (2024), *Conversing with business process-aware large language models*, §4.3 dan §5** | Representasikan proses sebagai teks yang dapat ditelusuri. Evaluasi kuantitatif utamanya mencakup pertanyaan biner aktivitas dan alur langsung. [Springer](https://link.springer.com/article/10.1007/s10844-024-00898-1) |
| **Hornsteiner dkk. (2024), *Real-Time Text-to-Cypher Query Generation*, §6.3–6.4** | Nilai keluaran eksekusi dan latensi per tahap. Studi memakai CLEVR untuk eksperimen generasi kueri. [MDPI](https://www.mdpi.com/1999-5903/16/12/438) |
| **Mandilara dkk. (2025), *Decoding the Mystery*, §III dan §V** | Bedakan sintaks, skema, properti, dan kesetaraan keluaran. Studi memakai SustainGraph. [DOI](https://doi.org/10.1109/ACCESS.2025.3567759) |
| **Lehmacher dkk. (2026), *Design and Evaluation of Large Language Model Approaches for Text2Cypher Generation in Domain-Specific Knowledge Graphs*, §III–V** | Uji pemetaan nilai dan entitas terhadap skema secara eksplisit. Perbandingan industri juga memakai model berbeda, sehingga efek pemilihan entitas perlu diuji secara terkontrol pada FSM. [DOI](https://doi.org/10.1109/ACCESS.2026.3712468) |
| **Edge dkk. (2025), *From Local to Global*, arXiv v2 §3–4** | Gunakan pembanding dan ukur anggaran konteks serta token. Tugas sumber berupa sintesis global. [arXiv v2](https://arxiv.org/html/2404.16130v2) |
| **Krainovskikh & Samigulin (2026), *Domain-Adapted Retrieval-Augmented Generation for Technical Documentation*, §IV–V** | Ukur perubahan kualitas retrieval bersama latensi ketika menambah komponen. Korpus penelitian berupa dokumentasi teknis. [DOI](https://doi.org/10.1109/ACCESS.2026.3668910) |

Buku pelengkap untuk kueri berparameter dan evaluasi per klaim adalah [*Essential GraphRAG*, §5 dan §8](https://www.manning.com/books/essential-graphrag). Desain pembanding dan rubrik ditopang oleh [*Advanced Retrieval-Augmented Generation*, Bab 9](https://doi.org/10.1002/9781394374717). Bagian artikel dan buku merujuk PDF lokal dalam `data/references/`. Untuk status indeks, lihat [log verifikasi Scopus](../../GraphRAG_skripsi/references/scopus_verification.md).

**Keputusan PI sebelum komparasi.** Setujui ruang lingkup korpus, kesetaraan fakta baseline, set uji dan pembagian data, rubrik, serta provider/model dan anggaran bila dipakai. Rencana tahap berikutnya dimulai dari INT-01 dan INT-02 pada dua SOP pilot.
