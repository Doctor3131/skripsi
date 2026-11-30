# BAB III — METODOLOGI PENELITIAN

## 3.1 Desain Penelitian

Penelitian dirancang sebagai evaluasi komparatif berpasangan. Setiap pertanyaan uji diberikan kepada GraphRAG dan vector RAG. Kedua sistem menggunakan fakta proses dari BPMN versi yang sama. Keluaran diperiksa terhadap jawaban acuan dan bukti pendukung yang sama. Analisis dilakukan secara keseluruhan, per kategori pertanyaan, dan per SOP.

Tahapan penelitian meliputi audit dokumen, pemodelan dan validasi BPMN, pembangunan dua jalur retrieval, penyusunan pertanyaan dan acuan, pengujian, serta analisis hasil. Pilot dua SOP dan 12 pertanyaan yang sudah digunakan berfungsi sebagai tahap pengembangan. Eksperimen utama menggunakan pertanyaan yang disiapkan dan ditinjau secara terpisah.

## 3.2 Sumber Data dan Pemodelan BPMN

Sumber penelitian adalah tujuh SOP layanan akademik dan kemahasiswaan FSM Undip. PDF naratif digunakan sebagai acuan utama untuk urutan dan kondisi proses. Tabel DOCX berfungsi sebagai pelengkap untuk identifikasi pelaksana dan metadata. Apabila terdapat perbedaan antarsumber, perbedaan tersebut dicatat untuk ditinjau sebelum ditetapkan dalam model BPMN.

Setiap SOP yang masuk eksperimen utama dimodelkan dalam BPMN 2.0 XML. Validasi dilakukan terhadap struktur model dan kesesuaian dengan sumber. Pemeriksaan struktur mencakup identitas elemen, keterhubungan *sequence flow*, kondisi, cabang bawaan, dan jalur menuju akhir proses. Pemeriksaan terhadap SOP mencocokkan aktivitas, pelaksana, dokumen, serta kondisi dengan rujukannya. Jika sumber tidak menjelaskan suatu cabang atau tindak lanjut, bagian tersebut dicatat sebagai informasi yang tidak tersedia.

Dua model pilot v2 yang telah dibekukan digunakan untuk pengembangan. Daftar SOP untuk eksperimen utama, versi BPMN, serta catatan sumber akan ditetapkan sebelum pengujian. [Aturan pemodelan BPMN](/home/sirifari/skripsi/skripsi/GraphRAG_Implementation/docs/bpmn_modeling_rules.md)

## 3.3 Pengembangan Process-Aware GraphRAG

1. **Proyeksi ke Neo4j.** Parser membaca BPMN dan memetakan elemen, relasi, serta properti yang didukung oleh skema. Hasil proyeksi diperiksa terhadap model sumber, termasuk identitas, arah alur, dan kondisi percabangan.
2. **Pembentukan Cypher.** Pertanyaan, cakupan SOP, skema graph, dan informasi elemen yang relevan diberikan sebagai konteks kepada LLM untuk membentuk query.
3. **Validasi dan eksekusi.** Query diperiksa terhadap aturan skema dan operasi baca-saja yang diterapkan pada aplikasi. Query yang diterima diperiksa menggunakan `EXPLAIN` sebelum eksekusi. Batas hasil dan waktu eksekusi diterapkan.
4. **Penyusunan evidence.** Hasil retrieval dikemas menjadi evidence yang dapat dirujuk. Evidence membawa identitas elemen BPMN serta informasi sumber. Hasil kosong, query yang ditolak, dan evidence dengan provenance tidak lengkap dicatat secara terpisah.
5. **Generasi jawaban.** LLM menyusun jawaban dari evidence yang tersedia. Jawaban substantif harus merujuk bukti yang digunakan. Jika informasi tidak cukup, sistem menyatakan abstain. [Kontrak Text-to-Cypher](/home/sirifari/skripsi/skripsi/GraphRAG_Implementation/docs/text_to_cypher_contract.md)

## 3.4 Pengembangan Baseline Vector RAG

Baseline menggunakan representasi teks yang diturunkan dari BPMN yang sama. Teks tersebut memuat aktivitas, pelaksana, dokumen, urutan, kondisi, dan cabang bawaan sesuai cakupan model. Setiap unit teks diberi rujukan ke SOP dan ID BPMN asal agar hasil retrieval kedua sistem dapat dinilai terhadap unit bukti yang sama.

Teks dibagi menjadi potongan, diubah menjadi embedding, dan disimpan pada indeks vektor. Saat menerima pertanyaan, sistem mengambil potongan dengan skor relevansi tertinggi dan meneruskannya ke model jawaban. Strategi *chunking*, model embedding, jumlah potongan yang diambil, dan batas konteks ditentukan menggunakan data pengembangan dan dikunci sebelum eksperimen utama. Kedua sistem menggunakan model penyusun jawaban, temperatur, aturan penggunaan bukti, dan rubrik yang sama. Jumlah serta ukuran evidence aktual dicatat agar perbedaan konteks dapat diperiksa. [Rencana baseline dan evaluasi](/home/sirifari/skripsi/skripsi/GraphRAG_Implementation/docs/pilot_test_plan.md)

## 3.5 Penyusunan Pertanyaan dan Jawaban Acuan

Set uji utama dirancang mencakup pertanyaan faktual, urutan, kondisional, dan multi-hop. Parafrasa digunakan untuk memeriksa konsistensi respons ketika maksud pertanyaan sama dengan redaksi berbeda. Pertanyaan yang informasinya tidak tersedia pada SOP digunakan untuk menilai abstain. Pasangan parafrasa tetap berada pada partisi yang sama agar redaksi berbeda dari pertanyaan yang sama tidak tersebar antara pengembangan dan pengujian.

Untuk setiap pertanyaan, peneliti mencatat SOP terkait, kategori, status keterjawaban, jawaban acuan, dan himpunan bukti yang diperlukan. Bukti dinyatakan dengan rujukan ke elemen atau relasi BPMN serta bagian SOP yang mendukungnya. Pertanyaan dan acuan ditinjau sebelum pengujian. Jumlah kasus, distribusi per SOP, dan jumlah penilai ditetapkan setelah audit cakupan dan ketersediaan validator.

## 3.6 Metrik Evaluasi

| Aspek | Cara penilaian |
|---|---|
| **Ketepatan jawaban** | Jawaban dinilai **benar** jika memenuhi seluruh unsur yang diminta, **sebagian** jika gagasan utamanya tepat tetapi ada unsur wajib yang hilang, dan **salah** jika inti jawabannya keliru. Untuk pertanyaan yang dapat dijawab, laporkan distribusi ini bersama jumlah abstain keliru dan kegagalan pipeline. |
| **Kelengkapan dan relevansi bukti** | Untuk kasus yang dapat dijawab, *recall* adalah proporsi unit bukti acuan yang berhasil diambil. *Precision* adalah proporsi unit bukti yang dikembalikan dan cocok dengan acuan. Bukti alternatif yang semakna ditinjau menggunakan rubrik yang sama untuk kedua sistem. |
| **Dukungan bukti dalam jawaban** | Periksa apakah setiap klaim substantif didukung oleh evidence yang diberikan kepada model. Jawaban yang benar menurut acuan tetap diperiksa keterlacakan klaimnya. |
| **Ketepatan abstain** | Laporkan proporsi abstain pada pertanyaan yang memang tidak dapat dijawab dan proporsi abstain keliru pada pertanyaan yang dapat dijawab. Catat kegagalan teknis secara terpisah. |
| **Ukuran operasional** | Catat latensi retrieval, generasi, dan total per kasus. Laporkan token jika tersedia dan nyatakan jumlah observasi ketika suatu ukuran tidak dilaporkan oleh provider. |

## 3.7 Prosedur Pengujian dan Analisis

Sebelum pengujian, versi SOP, BPMN, skema, prompt, model, konfigurasi baseline, dan set uji dicatat. Setiap pertanyaan dijalankan pada kedua sistem. Keluaran yang disimpan mencakup jawaban, evidence, status abstain, latensi, dan penggunaan token. Untuk GraphRAG, simpan juga Cypher dan status validasi. Untuk vector RAG, simpan identitas potongan dan skor retrieval yang tersedia.

Analisis dimulai dengan membandingkan hasil kedua sistem pada setiap pertanyaan. Selanjutnya, hasil diringkas menurut kategori dan SOP untuk melihat apakah perbedaan terkonsentrasi pada pertanyaan tertentu. Kasus gagal ditelusuri ke sumber dan trace. Pemeriksaan membedakan informasi yang memang tidak tersedia dalam SOP, informasi yang terlewat saat pemodelan, pemilihan SOP yang salah, bukti yang tidak terambil atau berlebihan, dan jawaban yang tidak konsisten dengan bukti. Pada GraphRAG, kesalahan validasi atau eksekusi Cypher dicatat sebagai kategori tambahan.

Interpretasi hasil mempertimbangkan kesetaraan informasi pada kedua representasi, ukuran set uji, variasi keluaran LLM, dan konsistensi penilaian manual. Hasil pilot dipakai untuk memperbaiki rancangan pengujian. Kesimpulan perbandingan akan didasarkan pada eksperimen utama dengan konfigurasi dan set uji yang sudah ditetapkan.
