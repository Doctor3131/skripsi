# Kartu bacaan tambahan — SOP dan BPMN

Status `READ`, menunggu review PI. DOI dan klasifikasi publikasi ada di [matriks](literature_matrix.csv). Dua paper iSemantic berasal dari prosiding, sedangkan dua paper lainnya artikel IEEE Access.

## P-SEMANTIC-GRAG — Achmad, Alam, dan Pratiwi (2026)

- **Metode.** Deskripsi proses diubah ke BPMN XML menggunakan representasi perantara, konteks relasional dari graph, serta validasi dan koreksi terbatas. Uji mencakup SAP-SAM dan XPDL-FuncReq, dengan XPDL-FuncReq dikeluarkan dari basis pengetahuan untuk skenario di luar domain. Kondisi pembanding mencakup Direct XML, RAG vektor, dan beberapa ablation. Lihat §III–IV dan Tabel VIII. [DOI](https://doi.org/10.1109/ISEMANTIC71495.2026.11742632)
- **Temuan.** Di XPDL, F1 GRAG-KG 0,9107 vs RAG 0,8935 dan Graph Edit Distance 0,4466 vs 0,5533. Di SAP-SAM, RAG memperoleh F1 0,8825 vs 0,8304 untuk GRAG-KG. Metrik yang membaik di satu korpus dapat turun di korpus lain.
- **Relevansi FSM.** Studi ini mendukung hipotesis bahwa konteks relasional dapat membantu mempertahankan urutan dan gateway pada **generasi BPMN**. Efeknya pada **QA SOP dari BPMN yang sudah tersedia** masih perlu diuji. Kondisi pembanding juga mengubah beberapa komponen pipeline, sehingga selisih penuh tidak dapat diatribusikan ke retrieval graph saja.
- **Pertanyaan PI.** Apakah kategori cabang dan urutan perlu dilaporkan terpisah? Bagaimana menyetarakan informasi proses yang diterima baseline teks dan graph?

## P-SEMANTIC-IR — Sumardiyono, Alam, dan Pratiwi (2026)

- **Metode.** PMo v1.0.0 memuat 55 pasangan deskripsi proses dan BPMN acuan. Lima konfigurasi membandingkan generasi XML langsung, JSON perantara, penambahan contoh hasil retrieval, dan kontrol contoh acak; kompleksitas alur dipakai untuk pengelompokan. Lihat §III–IV. [DOI](https://doi.org/10.1109/ISEMANTIC71495.2026.11742798)
- **Temuan.** Overall F1 Direct 0,339, Direct+IR 0,467, RAG 0,357, dan RAG+IR 0,522. Performa retrieval bergantung pada relevansi contoh dan cara struktur direpresentasikan. Metrik mencakup task, gateway, flow, serta kualitas sintaks.
- **Relevansi FSM.** Pisahkan efek representasi dari efek retrieval dalam desain perbandingan. Hasilnya mengukur generasi model BPMN, sehingga tidak menetapkan akurasi QA.
- **Pertanyaan PI.** Bagaimana mengontrol perbedaan representasi saat membandingkan baseline? Perlukah kompleksitas cabang menjadi strata evaluasi?

## P-PROCEDURAL-BPMN — Li dkk. (2025)

- **Metode.** Prosedur industri listrik berbahasa Mandarin dipetakan ke PiperFlow, lalu ke BPMN. Ada 2.000 pasangan pelatihan yang dikurasi dan 93 dokumen uji. Dua pakar domain memeriksa BPMN. Lihat bagian evaluasi dataset dan hasil. [DOI](https://doi.org/10.1109/ACCESS.2025.3611811)
- **Temuan.** F1 pengenalan aktor mencapai 0,9147 pada Lumina BPM-10B (Tabel 2). Evaluasi juga mencakup kesesuaian proses dan kelengkapan elemen.
- **Relevansi FSM.** Mendukung penilaian fidelity SOP terhadap BPMN pada level aktor, aktivitas, dan alur. Akurasi dari korpus Mandarin dengan fine-tuning domain tidak dapat langsung diterapkan ke SOP FSM.
- **Pertanyaan PI.** Siapa yang memeriksa kesesuaian aktor dan alur? Bagaimana menyelesaikan perbedaan antara narasi PDF dan tabel DOCX?

## P-SOP-GENERATION — Mallouhy, Alqahtani, dan Lardhi (2026)

- **Metode.** Korpus 108 dokumen mendasari pipeline RAG berbasis Chroma untuk penyusunan SOP laboratorium. Benchmark membandingkan keluaran dengan acuan pada tiga skenario dengan ketersediaan dokumentasi berbeda. Lihat bagian dataset dan Tabel 4. [DOI](https://doi.org/10.1109/ACCESS.2026.3660770)
- **Temuan dan keterbatasan.** Tabel 4 melaporkan cosine similarity 0,84, 0,75, dan 0,83. Skor overlap semantik tersebut tidak menetapkan kesesuaian urutan tiap langkah. Ketersediaan dokumentasi berbeda antarskenario, sehingga perbandingan tidak mengisolasi efek retrieval.
- **Relevansi FSM.** Bukti untuk penggunaan RAG pada korpus SOP dan pengaruh kualitas sumber terhadap konteks; tidak menguji graph retrieval atau kelemahan vektor untuk QA SOP.
- **Pertanyaan PI.** Apa yang perlu diberi label sebagai kekosongan sumber dan apa yang perlu dicatat sebagai kegagalan retrieval? Bagaimana menilai kondisi yang terlewat walaupun jawaban secara keseluruhan tampak mirip dengan acuan?
