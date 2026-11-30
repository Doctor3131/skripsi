# Draf Proposal Skripsi

**Judul sementara**  
*Evaluasi Process-Aware GraphRAG Berbasis BPMN dan Text-to-Cypher untuk Tanya Jawab SOP Layanan FSM Universitas Diponegoro*

**Status draf**  
Cakupan eksperimen utama, jumlah pertanyaan uji, konfigurasi baseline, dan penilai acuan masih berupa usulan. Dua SOP pilot sudah dimodelkan dalam BPMN dan digunakan dalam pengujian eksplorasi. Proposal ini merancang evaluasi utama untuk menjawab pertanyaan penelitian.

# BAB I — PENDAHULUAN

## 1.1 Latar Belakang

Standar Operasional Prosedur (SOP) mendokumentasikan tahapan pelaksanaan layanan, pihak yang terlibat, dokumen yang diperlukan, serta kondisi yang menentukan kelanjutan proses. Pada layanan akademik dan kemahasiswaan, pengguna dapat memerlukan jawaban yang lebih spesifik daripada ringkasan prosedur. Misalnya, pengguna dapat menanyakan tindakan setelah mahasiswa melapor untuk aktif kuliah kembali, kondisi yang menentukan cara penyampaian surat izin cuti, atau pihak yang menerima tembusan. Untuk menjawab pertanyaan seperti ini, sistem perlu memperoleh aktivitas yang relevan sekaligus hubungan aktivitas tersebut dengan langkah, kondisi, atau pihak lain di dalam SOP.

*Retrieval-augmented generation* (RAG) menggabungkan pengambilan informasi dari sumber eksternal dengan generasi jawaban. Salah satu penerapannya adalah vector RAG, yang merepresentasikan potongan dokumen dan pertanyaan sebagai vektor, lalu mengambil potongan yang dinilai paling relevan untuk menjawab pertanyaan. Lewis dkk. memperlihatkan pendekatan ini dengan menggunakan indeks vektor sebagai sumber konteks untuk model generatif. Dalam dokumen prosedural, bukti yang diperlukan untuk satu jawaban dapat tersebar di beberapa potongan. Potongan yang menyebut suatu aktivitas, misalnya, belum tentu memuat kondisi yang membuat aktivitas tersebut berlaku atau langkah yang mendahuluinya. [Lewis dkk., 2020](https://arxiv.org/abs/2005.11401)

Studi pada dokumentasi teknis menunjukkan bahwa kemiripan isi antarversi, rujukan lintas bagian, serta informasi dalam tabel atau diagram dapat mempersulit pengambilan bukti. Krainovskikh dan Samigulin juga menunjukkan bahwa adaptasi model embedding, penulisan ulang kueri, dan *reranking* dapat memperbaiki retrieval vektor pada korpus yang mereka teliti. Pada tugas yang berbeda, Achmad dkk. membandingkan pemanfaatan konteks vektor dan graph untuk generasi BPMN. Hasil perbandingan berubah menurut korpus dan metrik. Kedua studi memberi alasan untuk menguji jenis bukti yang terlewat pada pertanyaan SOP FSM, terutama bukti tentang urutan, kondisi, dan hubungan lintas langkah. [Krainovskikh dan Samigulin, 2026](https://doi.org/10.1109/ACCESS.2026.3668910) · [Achmad dkk., 2026](https://doi.org/10.1109/ISEMANTIC71495.2026.11742632)

Penelitian ini mengusulkan *process-aware GraphRAG* dengan menggunakan *Business Process Model and Notation* (BPMN) untuk merepresentasikan proses dalam SOP. Aktivitas, kejadian, gateway, dan alur yang telah diverifikasi dipetakan ke *labeled property graph* pada Neo4j. Pertanyaan pengguna diterjemahkan menjadi Cypher melalui LLM. Query yang lolos pemeriksaan dijalankan untuk mengambil bukti dari graph. LLM kemudian menyusun jawaban berdasarkan bukti tersebut. Susunan ini memungkinkan sistem mencari hubungan proses secara eksplisit, misalnya menelusuri aktivitas berikutnya melalui relasi alur dan membaca kondisi pada cabang yang dilalui. [Spesifikasi BPMN 2.0.2](https://www.omg.org/spec/BPMN/2.0.2/) · [Uifălean dkk., 2022](https://doi.org/10.62036/ISD.2022.17) · [Hornsteiner dkk., 2024](https://doi.org/10.3390/fi16120438)

Pertanyaan empiris penelitian ini adalah apakah akses eksplisit terhadap hubungan proses membantu sistem memperoleh bukti yang lebih lengkap dan menghasilkan jawaban yang lebih tepat pada SOP layanan FSM Undip. Untuk mengujinya, GraphRAG dibandingkan dengan vector RAG yang menerima representasi teks dari BPMN sumber yang sama. Perbandingan dilakukan pada pertanyaan yang sama dan dinilai menurut jenis pertanyaan. Dengan demikian, penelitian dapat mengamati kapan struktur graph membantu, kapan retrieval teks sudah memadai, dan di tahap mana masing-masing sistem mengalami kegagalan.

## 1.2 Rumusan Masalah

1. Bagaimana perbandingan ketepatan jawaban dan kelengkapan bukti antara *process-aware GraphRAG* berbasis BPMN dan Text-to-Cypher dengan vector RAG pada pertanyaan SOP layanan FSM Undip?
2. Bagaimana perbedaan kinerja kedua pendekatan pada pertanyaan faktual, urutan proses, kondisi cabang, dan multi-hop, serta pada pertanyaan yang jawabannya tidak tersedia dalam SOP?
3. Jenis kegagalan apa yang muncul pada tahap pengambilan bukti dan penyusunan jawaban, dan bagaimana kegagalan tersebut memengaruhi hasil kedua sistem?

## 1.3 Tujuan Penelitian

1. Membangun pipeline tanya jawab SOP yang memetakan BPMN ke Neo4j, mengambil bukti menggunakan Text-to-Cypher, dan menghasilkan jawaban berdasarkan bukti yang diperoleh.
2. Membandingkan ketepatan jawaban, kelengkapan bukti, dan ketepatan abstain antara GraphRAG dan vector RAG dengan informasi sumber yang setara.
3. Mengidentifikasi kategori pertanyaan yang terbantu oleh struktur graph serta menganalisis kesalahan retrieval dan generasi pada kedua pendekatan.

## 1.4 Manfaat Penelitian

Bagi pengembangan sistem informasi layanan, penelitian ini dapat memberi dasar untuk memilih cara merepresentasikan dan mengambil informasi SOP sesuai jenis pertanyaan pengguna. Rancangan yang mengaitkan jawaban dengan elemen BPMN dan dokumen asal juga memudahkan penelusuran ketika jawaban perlu diperiksa. Bagi penelitian berikutnya, studi ini menyediakan prosedur evaluasi yang membedakan kesalahan dalam pemodelan SOP, pengambilan bukti, dan generasi jawaban.

## 1.5 Ruang Lingkup

- Korpus induk terdiri atas tujuh SOP layanan akademik dan kemahasiswaan FSM Undip. Dua SOP pilot adalah **Permohonan Izin Cuti Akademik** dan **Permohonan Izin Aktif Kuliah Setelah Cuti**. Jumlah SOP dalam eksperimen utama ditetapkan setelah pemeriksaan kesiapan model dan data uji.
- Sistem menjawab pertanyaan berdasarkan informasi yang tersedia pada SOP yang dimodelkan. Kondisi, langkah, dan hasil proses mengikuti sumber yang telah ditinjau. Untuk informasi yang tidak tersedia, sistem dapat menyatakan bahwa bukti belum cukup.
- Penelitian berfokus pada tanya jawab prosedural. Menjalankan layanan, menentukan status individual mahasiswa, dan mengubah data akademik berada di luar ruang lingkup.
- Perbandingan dilakukan antara konfigurasi GraphRAG dan vector RAG yang ditetapkan untuk penelitian ini. Kesimpulan dibatasi pada korpus, set pertanyaan, dan konfigurasi yang diuji.

## 1.6 Sistematika Penulisan

Bab I memuat latar belakang, rumusan masalah, tujuan, manfaat, dan ruang lingkup. Bab II menjelaskan konsep yang mendasari pendekatan serta hubungan penelitian ini dengan studi sebelumnya. Bab III menjelaskan sumber data, pembangunan kedua sistem, penyusunan set uji, dan prosedur evaluasi.
