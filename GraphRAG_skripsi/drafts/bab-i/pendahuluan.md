# BAB I
# PENDAHULUAN

> **Status draf:** `DRAFT` (2026-11-30 · menunggu tinjauan PI/pembimbing).  
> **Judul sementara:** *Perancangan dan Evaluasi Process-Aware GraphRAG Berbasis BPMN 2.0 dan Text-to-Cypher untuk Tanya Jawab SOP Layanan Akademik FSM Universitas Diponegoro*

Bab pendahuluan ini membahas latar belakang masalah, rumusan masalah, tujuan penelitian, manfaat penelitian, ruang lingkup penelitian, serta sistematika penulisan yang digunakan dalam penyusunan skripsi ini.

## 1.1 Latar Belakang

Standar Operasional Prosedur (SOP) layanan akademik dan kemahasiswaan di Fakultas Sains dan Matematika (FSM) Universitas Diponegoro mengatur alur pelayanan resmi bagi mahasiswa dan sivitas akademika mulai dari permohonan izin cuti akademik, izin aktif kuliah setelah cuti, hingga pengajuan rekomendasi beasiswa dan legalisir ijazah. Sebagai pengetahuan internal institusi (*private domain knowledge*) yang tidak tersedia dalam data latih umum *Large Language Model* (LLM), dokumen SOP rentan memicu halusinasi apabila dijawab tanpa landasan konteks yang tepat (Bratanič & Hane, 2025). Dalam praktiknya, pengguna layanan kerap mengajukan pertanyaan operasional yang menuntut ketepatan alur proses, seperti tindakan setelah tahap tertentu, syarat dokumen pada suatu aktivitas, serta pihak yang berwenang memeriksa atau menandatangani berkas. Menjawab pertanyaan operasional semacam ini memerlukan penelusuran hubungan struktural antaraktivitas, pelaksana, dokumen, dan kondisi percabangan alur di dalam SOP.

Pendekatan *Retrieval-Augmented Generation* (RAG) berbasis vektor (*Vector RAG*) lazim dipakai untuk tanya jawab dokumen dengan memecah teks menjadi potongan (*chunks*), mengubahnya menjadi vektor (*embeddings*), lalu mengambil potongan paling mirip sebagai konteks bagi LLM. Meski efektif untuk pencarian fakta tunggal, penelitian terbaru menunjukkan keterbatasan *Vector RAG* pada dokumen prosedural dan teknis yang terstruktur. Studi pada dokumentasi teknis melaporkan bahwa pemotongan teks sering gagal menjaga rujukan lintas bagian serta informasi dalam tabel atau diagram, sehingga membutuhkan mekanisme tambahan seperti penulisan ulang kueri dan *reranking* (Krainovskikh & Samigulin, 2026). Pada domain proses bisnis dan SOP, penelitian juga menunjukkan bahwa pemotongan teks memengaruhi ketepatan jawaban atas urutan langkah dan percabangan karena relasi antaraktivitas mudah terputus antar-potongan, sementara evaluasi berbasis kemiripan teks (*cosine similarity*) pada korpus SOP belum menjamin ketepatan relasi urutan maupun kondisi langkah (Bernardi dkk., 2024; Mallouhy dkk., 2026).

Untuk mengatasi keterputusan konteks tersebut, pendekatan berbasis *knowledge graph* (*GraphRAG*) menyajikan entitas dan relasi secara eksplisit sehingga penalaran lintas langkah (*multi-hop reasoning*) dapat dilakukan secara transparan tanpa hanya bergantung pada kedekatan leksikal potongan teks (Bratanič & Hane, 2025; Wei & Wu, 2026). Penyimpanan relasi berarah beserta properti kondisional dan metadata *provenance* di dalam graph membantu menjaga ketertelusuran bukti ke dokumen sumber, sekaligus menjadi sinyal objektif bagi LLM untuk menolak menjawab (*abstain*) saat bukti tidak tersedia (Barrasa & Webber, 2023; Krainovskikh & Samigulin, 2026; Wei & Wu, 2026).

Berdasarkan sintesis literatur tersebut, terdapat empat kelas kasus prosedural yang menjadi keterbatasan *Vector RAG* dan ditangani melalui pendekatan berbasis graph pada penelitian ini, sebagaimana ditunjukkan pada Tabel 1.1.

**Tabel 1.1 Pemetaan Keterbatasan Vector RAG Prosedural**

| No  | Kelas Kasus Prosedural                                          | Keterbatasan Vector RAG (Literatur)                                                                                                                                            |
| --- | --------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| 1   | Urutan proses dan rujukan lintas langkah                        | Pemotongan teks berisiko memutus keterhubungan langkah sebelum dan sesudah (Bernardi dkk., 2024; Krainovskikh & Samigulin, 2026; Wei & Wu, 2026).                              |
| 2   | Kondisi percabangan dan jalur bawaan                            | Syarat cabang dan jalur *default* mudah kehilangan konteks ketika terpecah ke potongan berbeda (Bernardi dkk., 2024; Barrasa & Webber, 2023).                                  |
| 3   | Relasi terstruktur aktor, aktivitas, dan dokumen                | Matriks aktor dan daftar dokumen syarat dalam tabel SOP tidak tertangkap utuh oleh *embedding* (Li dkk., 2025; Mallouhy dkk., 2026).                                           |
| 4   | Pertanyaan di luar cakupan (*abstain*) dan ketertelusuran bukti | Potongan teks yang mirip secara leksikal tetap terambil (*false positive*) sehingga memicu halusinasi (Bratanič & Hane, 2025; Krainovskikh & Samigulin, 2026; Wei & Wu, 2026). |

Untuk menangani keempat kasus tersebut, penelitian ini merancang *Process-Aware GraphRAG* dengan memodelkan dokumen SOP ke dalam format **BPMN 2.0 XML** sebagai bahasa pemodelan proses yang terstandarisasi dan banyak diadopsi di industri (Li dkk., 2025; Garaccione dkk., 2024). Selain berfungsi sebagai standar representasi proses, BPMN memiliki kejelasan batas tahapan dan elemen yang terstruktur seperti *activity*, *event*, *gateway*, *sequence flow*, *lane*, dan *data object* sehingga memudahkan transformasi model proses menjadi *Labeled Property Graph* di Neo4j secara deterministik dan terjaga (Barrasa & Webber, 2023; Bernardi dkk., 2024; Li dkk., 2025). Pemodelan BPMN yang diverifikasi terhadap dokumen SOP asli menjaga urutan langkah, aktor, dokumen, dan kondisi tanpa menambah jalur fiktif yang tidak tertulis di sumber resmi (Garaccione dkk., 2024; Li dkk., 2025). Selanjutnya, bukti dari graph diambil melalui *Text-to-Cypher* yang dilengkapi pengamanan baca-saja (*read-only guardrails*) serta validasi agar setiap klaim jawaban merujuk pada identitas elemen BPMN di dalam graph (Hornsteiner dkk., 2024; Mandilara dkk., 2025; Lehmacher dkk., 2026; Bratanič & Hane, 2025).

Walaupun rancangan ini menjanjikan secara konseptual, keandalannya pada SOP berbahasa Indonesia tetap perlu diuji secara empiris. Penerapan *Text-to-Cypher* masih berisiko gagal pada validasi skema, logika kueri, pemetaan entitas SOP, maupun kelengkapan penyusunan jawaban (Hornsteiner dkk., 2024; Mandilara dkk., 2025). Oleh karena itu, penelitian ini bertujuan merancang, mengimplementasikan, dan mengevaluasi secara berlapis kemampuan sistem *Process-Aware GraphRAG* berbasis BPMN 2.0 dan *Text-to-Cypher* dalam menjawab pertanyaan SOP layanan FSM Universitas Diponegoro pada kasus-kasus prosedural yang menjadi tantangan *Vector RAG*.

## 1.2 Rumusan Masalah

Berdasarkan latar belakang di atas, rumusan masalah dalam penelitian ini adalah sebagai berikut:

1. Bagaimana merancang dan mengimplementasikan *pipeline* *Process-Aware GraphRAG* berbasis BPMN 2.0 XML, Neo4j *Labeled Property Graph*, dan *Text-to-Cypher* tervalidasi untuk merepresentasikan dan menelusuri pengetahuan prosedural SOP layanan FSM Universitas Diponegoro?
2. Bagaimana kinerja sistem *Process-Aware GraphRAG* yang diukur dari ketepatan jawaban, kelengkapan bukti (*precision* dan *recall* identitas elemen BPMN), dukungan klaim terhadap bukti (*faithfulness*), serta ketepatan *abstain* pada pertanyaan faktual, urutan proses, kondisional, *multi-hop*, dan pertanyaan di luar cakupan SOP?
3. Jenis kegagalan apa yang muncul pada tiap lapisan *pipeline* (pemodelan graph, *Text-to-Cypher*, pengambilan bukti, dan generasi jawaban) serta bagaimana penanganannya?

## 1.3 Tujuan Penelitian

Tujuan yang ingin dicapai dalam penelitian ini adalah sebagai berikut:

1. Membangun dan mengimplementasikan *pipeline* *Process-Aware GraphRAG* yang memproyeksikan model BPMN 2.0 SOP FSM Universitas Diponegoro ke Neo4j serta mengambil bukti secara aman melalui *Text-to-Cypher* ber-*provenance*.
2. Mengevaluasi kemampuan sistem secara berlapis pada kategori pertanyaan faktual, urutan proses, kondisional, *multi-hop*, dan kasus tidak terjawab (*abstain*) menggunakan metrik ketepatan jawaban, kelengkapan bukti, *faithfulness*, serta aspek operasional (latensi dan konsumsi token).
3. Menganalisis akar kegagalan pada setiap tahapan *pipeline* melalui taksonomi kesalahan untuk mengidentifikasi batas kemampuan dan perbaikan sistem.

## 1.4 Manfaat Penelitian

Penelitian ini diharapkan memberikan manfaat teoretis dan praktis sebagai berikut:

1. **Manfaat teoretis:** Memberikan kajian empiris mengenai penerapan *Process-Aware GraphRAG* berbasis BPMN 2.0 dan *Text-to-Cypher* pada dokumen prosedural berbahasa Indonesia, disertai rancangan evaluasi berlapis yang memisahkan fidelitas graph, validitas kueri, kelengkapan bukti, dan ketepatan jawaban.
2. **Manfaat praktis:** Menghasilkan prototipe sistem tanya jawab SOP layanan akademik dan kemahasiswaan FSM Universitas Diponegoro yang terstruktur, dapat ditelusuri ke elemen SOP sumber (*traceable*), dan mampu menolak menjawab (*abstain*) ketika informasi tidak tersedia di dokumen resmi.

## 1.5 Ruang Lingkup Penelitian

Ruang lingkup penelitian ditetapkan sebagai berikut:

1. **Korpus dokumen:** Korpus induk terdiri atas tujuh SOP layanan akademik dan kemahasiswaan FSM Universitas Diponegoro, yaitu SOP Permohonan Izin Cuti Akademik, SOP Permohonan Izin Aktif Setelah Cuti, SOP Pengisian Isian Rencana Studi (IRS), SOP Permohonan Izin Keterlambatan Pembayaran UKT, SOP Legalisir Ijazah dan Transkrip, SOP Surat Pengajuan Rekomendasi Beasiswa, dan SOP Pengajuan Proposal Kegiatan Organisasi Mahasiswa (dengan PDF naratif sebagai acuan utama urutan dan kondisi, serta tabel DOCX sebagai pelengkap pelaksana dan metadata). Tahap pilot awal difokuskan pada dua SOP yang saling berkaitan, yaitu SOP Permohonan Izin Cuti Akademik dan SOP Permohonan Izin Aktif Setelah Cuti, sedangkan perluasan ke lima SOP lainnya bersifat tentatif `[TENTATIF — menunggu keputusan PI]`.
2. **Pemodelan dan basis data graph:** Model proses disusun dalam format BPMN 2.0 XML sesuai informasi eksplisit pada SOP tanpa menambah cabang fiktif, lalu diproyeksikan ke Neo4j Community Edition.
3. **Pengambilan bukti dan evaluasi:** Sistem menggunakan *Process-Aware GraphRAG* dengan kueri baca-saja (*read-only*) melalui *Text-to-Cypher* yang dibatasi oleh *allowlist* skema, pemeriksaan `EXPLAIN`, batas hasil, serta validasi *provenance*. Penelitian ini tidak menjalankan eksperimen pembanding *Vector RAG* secara langsung, melainkan memfokuskan pengujian pada kapabilitas GraphRAG menangani kasus keterbatasan *Vector RAG* dari literatur. Set uji akhir akan disusun terpisah dari 12 kasus pilot pengembangan `[TENTATIF — mengacu rancangan INT-05]`.
4. **Bahasa dan pendekatan LLM:** Sistem tanya jawab dirancang untuk bahasa Indonesia menggunakan pendekatan *prompting* terstruktur dan *terminology mapping* pada LLM tanpa melakukan pelatihan ulang (*fine-tuning*) bobot model bahasa.

## 1.6 Sistematika Penulisan

Penulisan skripsi ini disusun dalam lima bab sebagai berikut:

1. **BAB I PENDAHULUAN:** Menguraikan latar belakang masalah, rumusan masalah, tujuan penelitian, manfaat penelitian, ruang lingkup penelitian, dan sistematika penulisan.
2. **BAB II TINJAUAN PUSTAKA:** Menyajikan sintesis penelitian terdahulu, landasan teori mengenai SOP, pemodelan BPMN 2.0, *Labeled Property Graph*, *Retrieval-Augmented Generation*, generasi kueri *Text-to-Cypher*, serta landasan evaluasi sistem secara berlapis.
3. **BAB III METODOLOGI PENELITIAN:** Menjelaskan desain penelitian, inventaris dan pemodelan BPMN dari korpus SOP, arsitektur *Process-Aware GraphRAG*, penyusunan set uji dan jawaban acuan, serta definisi metrik dan prosedur evaluasi berlapis.
4. **BAB IV HASIL DAN PEMBAHASAN:** Memaparkan hasil implementasi, hasil pengujian evaluasi berlapis pada seluruh kategori pertanyaan, analisis kesalahan, serta pembahasan temuan terhadap kajian pustaka.
5. **BAB V PENUTUP:** Berisi kesimpulan yang menjawab rumusan masalah penelitian, keterbatasan penelitian, serta saran praktis dan akademis untuk pengembangan selanjutnya.
