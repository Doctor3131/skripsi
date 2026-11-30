# BAB II
# TINJAUAN PUSTAKA

> **Status draf:** `DRAFT` (2026-11-30 · menunggu tinjauan PI/pembimbing).  
> **Judul sementara:** *Perancangan dan Evaluasi Process-Aware GraphRAG Berbasis BPMN 2.0 dan Text-to-Cypher untuk Tanya Jawab SOP Layanan Akademik FSM Universitas Diponegoro*

Bab tinjauan pustaka ini menguraikan penelitian terdahulu yang relevan, landasan teori mengenai Standar Operasional Prosedur (SOP), pemodelan proses *Business Process Model and Notation* (BPMN), *Labeled Property Graph*, pendekatan *Retrieval-Augmented Generation* (RAG) beserta keterbatasan *Vector RAG* dan konsep *Process-Aware GraphRAG*, generasi kueri *Text-to-Cypher*, landasan evaluasi sistem secara berlapis, serta kerangka pemikiran penelitian.

## 2.1 Penelitian Terdahulu

Kajian penelitian terdahulu pada skripsi ini berfokus pada delapan studi primer dari jurnal terindeks Scopus yang dikelompokkan ke dalam tiga tema utama, yaitu pemodelan serta kualitas BPMN, keterbatasan *Vector RAG* pada dokumen teknis dan prosedural, serta generasi dan evaluasi kueri *Text-to-Cypher*. Pada tema pemodelan proses dan kualitas BPMN, Garaccione dkk. (2024) mengevaluasi kualitas model BPMN dengan memisahkan dimensi kualitas sintaktik, semantik, dan pragmatik. Sementara itu, Li dkk. (2025) meneliti ekstraksi teks prosedural ke model BPMN 2.0 pada domain ketenagalistrikan dengan verifikasi kesesuaian proses oleh dua pakar domain.

Pada tema tanya jawab dokumen prosedural dan SOP, Krainovskikh dan Samigulin (2026) menunjukkan bahwa pendekatan *Vector RAG* pada dokumentasi teknis rentan kehilangan rujukan lintas bagian serta informasi pada tabel dan diagram apabila hanya mengandalkan pemotongan teks standar, sehingga membutuhkan mekanisme tambahan seperti penulisan ulang kueri dan *reranking*. Temuan tersebut selaras dengan studi Bernardi dkk. (2024) mengenai *Business Process-Aware LLM* (BPLLM) yang memperlihatkan bahwa strategi pemotongan teks dan *embedding* memengaruhi ketepatan jawaban atas urutan aktivitas maupun percabangan proses (*gateway*). Pada korpus SOP laboratorium kimia, Mallouhy dkk. (2026) menerapkan *Vector RAG* untuk generasi SOP dengan evaluasi kemiripan teks (*cosine similarity*), tetapi metrik tersebut belum menjamin ketepatan relasi urutan maupun kondisi antarlangkah secara struktural.

Pada tema generasi kueri graph, Hornsteiner dkk. (2024) mengevaluasi *Text-to-Cypher* secara waktu nyata dan menekankan perlunya pemisahan antara validitas sintaks, akurasi eksekusi kueri, pengukuran latensi, serta toleransi terhadap variasi kueri yang ekuivalen. Mandilara dkk. (2025) memperluas diagnostik *Text-to-Cypher* pada *knowledge graph* yang kompleks dengan memisahkan pemeriksaan sintaks, kesesuaian skema, properti, dan kesamaan hasil eksekusi (*Jaccard*). Selain itu, Lehmacher dkk. (2026) mengkaji *Text-to-Cypher* pada *knowledge graph* domain khusus dan menunjukkan bahwa keberhasilan kueri sangat dipengaruhi oleh pemetaan istilah pengguna ke entitas serta skema domain. Perbandingan ringkas kedelapan studi primer tersebut ditunjukkan pada Tabel 2.1.

**Tabel 2.1 Matriks Perbandingan Penelitian Terdahulu**

| No | Penulis dan Tahun | Fokus dan Objek | Metode | Dataset / Skala | Metrik Evaluasi | Keterbatasan / Celah |
|---|---|---|---|---|---|---|
| 1 | Bernardi dkk. (2024) | *Business Process-Aware LLM* (BPLLM) | Variasi representasi proses, *chunking*, *embedding*, dan PEFT | Domain *Food Delivery*, *E-commerce*, *Reimbursement* | Akurasi biner dan penilaian kualitatif alur/*gateway* | Tidak memakai *Text-to-Cypher* ber-*provenance* pada SOP resmi |
| 2 | Garaccione dkk. (2024) | Evaluasi kualitas pemodelan BPMN | Eksperimen perbandingan latihan pemodelan | Latihan pemodelan BPMN peserta pendidikan | Kualitas sintaktik, semantik, dan pragmatik | Berkonteks pendidikan; perlu adaptasi untuk audit fidelitas SOP |
| 3 | Hornsteiner dkk. (2024) | *Text-to-Cypher* waktu nyata dengan LLM | Perbandingan *zero-shot* dan *few-shot* pada Cypher | 500 pertanyaan per kondisi pada dataset CLEVR | Akurasi eksekusi, error sintaks/semantik, latensi | Menggunakan dataset umum CLEVR, bukan graph proses SOP |
| 4 | Li dkk. (2025) | Ekstraksi teks prosedural ke BPMN | *Fine-tuning* model domain dan verifikasi pakar | 2.000 pasangan latih dan 93 dokumen uji Mandarin | *Precision*, *recall*, F1, kesesuaian proses | Luaran berupa model BPMN pada domain listrik, bukan sistem QA |
| 5 | Mandilara dkk. (2025) | *Text-to-Cypher* pada graph kompleks | Evaluasi 13 model terbuka dan GPT-4o dengan CyVer | SustainGraph (52 pasangan pertanyaan–Cypher) | Sintaks, skema, properti, *pass@1*, *Jaccard* hasil | Tidak mengevaluasi tanya jawab prosedural SOP berbahasa Indonesia |
| 6 | Mallouhy dkk. (2026) | Generasi dan optimasi SOP laboratorium | *Vector RAG* pada korpus SOP kimia | 108 dokumen SOP pada tiga skenario evaluasi | *Cosine similarity* terhadap referensi | Mengukur kemiripan teks, belum menjamin ketepatan relasi proses |
| 7 | Lehmacher dkk. (2026) | *Text-to-Cypher* spesifik domain | *Embedding retrieval*, *fine-tuning*, dan *prompting* | *Knowledge graph* BMW (320 pasangan evaluasi) | *Exact retrieval*, keberhasilan kueri, kesamaan keluaran | Bergantung pada domain otomotif dan konfigurasi model |
| 8 | Krainovskikh dan Samigulin (2026) | *Vector RAG* pada dokumentasi teknis | Ablasi *embedder*, *reranking*, dan penulisan ulang kueri | 20.000 manual teknis dwibahasa | *Recall@5*, MRR, dan metrik QA berbasis bukti | Menguji *Vector RAG* pada manual industri, belum menguji *GraphRAG* |

Berdasarkan sintesis pada Tabel 2.1, penelitian sebelumnya umumnya berfokus pada salah satu komponen secara terpisah, seperti pemodelan dan evaluasi BPMN, generasi Cypher pada domain umum atau industri lain, atau evaluasi *Vector RAG* pada teks prosedural. Penelitian ini memposisikan diri dengan mengintegrasikan pemodelan BPMN 2.0 XML yang terverifikasi terhadap SOP resmi FSM Universitas Diponegoro, proyeksinya ke *Labeled Property Graph* di Neo4j, serta pengambilan bukti melalui *Text-to-Cypher* ber-*provenance* tanpa menjalankan eksperimen pembanding *Vector RAG* secara langsung. Fokus penelitian diarahkan pada perancangan dan evaluasi berlapis terhadap kapabilitas *Process-Aware GraphRAG* dalam menangani empat kasus keterbatasan *Vector RAG* prosedural dari literatur, yaitu urutan proses lintas langkah (*multi-hop*), kondisi percabangan dan jalur bawaan (*gateway*), relasi terstruktur aktor–aktivitas–dokumen, serta penolakan pertanyaan di luar cakupan (*abstain*) dengan ketertelusuran bukti.

Selain delapan studi primer pada Tabel 2.1, penyusunan landasan teori, arsitektur sistem, dan rancangan evaluasi berlapis dalam penelitian ini juga merujuk pada tiga buku referensi akademik yang relevan, yaitu Barrasa dan Webber (2023) mengenai pemodelan *Labeled Property Graph*, *Qualified Dependencies*, dan *Metadata Knowledge Graphs* (*provenance*) di Neo4j; Bratanič dan Hane (2025) mengenai arsitektur *GraphRAG*, praktik *Text-to-Cypher* (*terminology mapping*), serta evaluasi *Context Recall*, *Faithfulness*, dan *Answer Correctness*; serta Wei dan Wu (2026) mengenai paradigma *Graph-RAG* untuk *multi-hop reasoning*, metrik *Node-level Precision* dan *Edge-level Recall*, dekomposisi latensi, dan prinsip *Standardized Data Splits* anti-*leakage*.

## 2.2 Standar Operasional Prosedur

Standar Operasional Prosedur (SOP) merupakan dokumen acuan tertulis yang membakukan urutan kerja, tanggung jawab pelaksana, persyaratan administratif, serta ketentuan kondisi dalam penyelenggaraan layanan suatu organisasi (Mallouhy dkk., 2026). Dalam konteks layanan akademik dan kemahasiswaan di Fakultas Sains dan Matematika (FSM) Universitas Diponegoro, SOP berfungsi sebagai pedoman resmi bagi mahasiswa, tenaga kependidikan, dosen pembimbing, hingga pimpinan fakultas dalam memproses berbagai layanan administrasi. Keberadaan SOP menjamin bahwa setiap permohonan layanan berjalan sesuai aturan institusi yang berlaku, konsisten antarunit, serta dapat diaudit pelaksanaannya.

Secara struktural, sebuah dokumen SOP layanan akademik memuat unsur-unsur proses yang saling terhubung, yaitu:

1. **Aktivitas atau tahapan kerja:** rangkaian tindakan berurutan yang harus dijalankan oleh pemohon maupun petugas layanan sejak permohonan diajukan hingga dokumen luaran diterbitkan.
2. **Aktor atau pelaksana:** pihak atau jabatan yang berwenang melaksanakan, memverifikasi, atau menyetujui suatu aktivitas tertentu, seperti mahasiswa, bagian akademik, ketua program studi, atau dekan.
3. **Dokumen syarat dan luaran:** berkas masukan yang harus dilengkapi pada tahap tertentu serta dokumen hasil yang dihasilkan oleh suatu aktivitas.
4. **Kondisi percabangan dan pengecualian:** aturan keputusan yang menentukan jalur alur berikutnya apabila syarat terpenuhi atau terdapat kondisi khusus.
5. **Metadata dan waktu layanan:** identitas dokumen SOP, dasar hukum, serta estimasi durasi penyelesaian layanan yang tercantum pada sumber resmi.

Korpus SOP layanan akademik FSM Universitas Diponegoro tersaji dalam dua bentuk berkas, yaitu dokumen naratif PDF yang memuat rincian urutan langkah serta ketentuan kondisi, dan tabel pada dokumen pengolah kata (DOCX) yang merangkum pelaksana, kelengkapan berkas, serta metadata layanan. Sebagai pengetahuan privat internal institusi (*private domain knowledge*), rincian SOP tersebut tidak dimiliki oleh model bahasa umum sehingga rentan memicu halusinasi tanpa sistem pengambilan bukti yang terstruktur (Bratanič & Hane, 2025). Selain itu, pemisahan informasi antara narasi dan tabel menuntut representasi proses yang mampu menyatukan aktivitas, pelaksana, dokumen, dan kondisi percabangan secara eksplisit tanpa menambah asumsi atau jalur fiktif di luar dokumen resmi.

## 2.3 Pemodelan Proses BPMN

*Business Process Model and Notation* (BPMN) 2.0 merupakan standar notasi pemodelan proses bisnis yang banyak diadopsi di industri dan penelitian sistem informasi untuk merepresentasikan alur kerja secara formal dan terstruktur (Garaccione dkk., 2024; Li dkk., 2025). Format serialisasi **BPMN 2.0 XML** menyediakan skema elemen yang terstandarisasi dan dapat dibaca secara langsung oleh mesin (*machine-readable*), sehingga memiliki kejelasan batas tahapan dan elemen yang memudahkan transformasi model proses menjadi struktur data graph secara deterministik (Bernardi dkk., 2024; Li dkk., 2025).

Dalam memodelkan SOP layanan akademik ke dalam BPMN 2.0 XML, terdapat enam kelompok elemen inti yang digunakan untuk menangkap semantik proses secara utuh:

1. ***Event* (`startEvent`, `endEvent`):** menandai titik awal dimulainya suatu layanan serta titik akhir atau luaran penyelesaian proses.
2. ***Activity* (`task`, `userTask`, `manualTask`):** merepresentasikan langkah kerja atau tindakan konkret yang dilakukan dalam SOP.
3. ***Gateway* (`exclusiveGateway`, `parallelGateway`):** menggambarkan titik percabangan atau penggabungan alur proses berdasarkan kondisi tertentu, termasuk penetapan jalur bawaan (*default flow*) apabila tersedia dalam SOP.
4. ***Sequence Flow* (`sequenceFlow`):** menghubungkan elemen aktivitas, *event*, dan *gateway* secara berarah untuk menyatakan urutan eksekusi dan ekspresi kondisi antarlangkah.
5. ***Lane* dan *Participant* (`lane`, `participant`):** mengelompokkan aktivitas berdasarkan aktor atau unit organisasi yang bertanggung jawab melaksanakannya.
6. ***Data Object* dan *Data Input/Output* (`dataObject`, `dataObjectReference`):** merepresentasikan berkas persyaratan atau dokumen luaran yang terkait dengan suatu aktivitas melalui asosiasi data.

Penerapan BPMN sebagai sumber pengetahuan memerlukan pengujian kualitas model sebelum diproyeksikan ke basis data graph (**Evaluasi Lapisan 1: Kualitas dan Fidelitas Model**). Mengacu pada kerangka evaluasi model proses dari Garaccione dkk. (2024), kualitas model BPMN dipisahkan ke dalam tiga dimensi, yaitu kualitas **sintaktik** (kepatuhan struktur elemen dan keterhubungan XML terhadap aturan notasi BPMN), kualitas **semantik** (kelengkapan serta kesesuaian makna aktivitas, aktor, kondisi, dan jalur akhir terhadap dokumen SOP sumber), dan kualitas **pragmatik** (keterbacaan serta konsistensi penamaan elemen agar mudah dipahami dan ditelusuri). Selain itu, Li dkk. (2025) menekankan pentingnya verifikasi kesesuaian proses oleh penilai atau pakar domain guna memastikan bahwa model BPMN tidak menyimpang dari teks prosedural aslinya dan tidak menyisipkan jalur cabang yang tidak tertulis pada dokumen resmi.

## 2.4 Labeled Property Graph

*Labeled Property Graph* (LPG) merupakan model basis data graph yang merepresentasikan pengetahuan melalui simpul (*node*), sisi berarah (*relationship* atau *edge*), label kategori, serta pasangan kunci-nilai (*property*) yang melekat pada *node* maupun *relationship* (Barrasa & Webber, 2023). Berbeda dengan model relasional yang memisahkan data ke dalam banyak tabel dan memerlukan operasi gabungan (*join*) berulang, LPG menyimpan keterhubungan antar-entitas secara langsung sebagai struktur ketetanggaan. Pada platform Neo4j, operasi penelusuran umumnya berbentuk ***Graph Local Queries***—yakni kueri yang dimulai dari satu atau beberapa *node* teridentifikasi (misalnya aktivitas atau SOP tertentu) lalu menelusuri relasi di sekitarnya secara efisien—serta memanfaatkan perintah `MERGE` pada tahap pemasukan data (*ingestion*) untuk mencegah duplikasi *node* maupun relasi (Barrasa & Webber, 2023).

Untuk memodelkan alur proses yang memiliki percabangan bersyarat, Barrasa dan Webber (2023) memperkenalkan pola ***Qualified Dependencies***, yaitu relasi berarah yang dilengkapi properti syarat, jenis ketergantungan, atau status bawaan langsung pada *edge*. Pola ini sangat sesuai untuk memproyeksikan elemen `sequenceFlow` dari BPMN 2.0 XML—termasuk ekspresi kondisi dan jalur *default* dari *gateway*—ke dalam Neo4j tanpa kehilangan semantik percabangannya. Selain itu, melalui prinsip ***Metadata Knowledge Graphs***, keterhubungan antara data, proses, dan sumber dokumen disimpan secara eksplisit untuk mewujudkan ***provenance*** dan ***data lineage*** yang dapat diaudit (Barrasa & Webber, 2023; Wei & Wu, 2026). Setiap *node* dan relasi hasil proyeksi BPMN menyimpan properti *provenance* berupa identitas SOP (`sop_id`), identitas model (`model_id`), identitas elemen asli (`bpmn_element_id`), serta nama dan *hash* berkas sumber sehingga setiap hasil kueri graph dapat ditelusuri kembali ke elemen BPMN dan teks SOP aslinya. Contoh pemetaan elemen BPMN 2.0 ke struktur *node* dan relasi LPG pada Neo4j ditunjukkan pada Gambar 2.1.

**Gambar 2.1 Contoh Elemen BPMN 2.0 dan Pemetaannya ke Node dan Relasi Labeled Property Graph**

```mermaid
flowchart LR
    subgraph BPMN["Model BPMN 2.0 XML"]
        direction LR
        B_LANE["Lane: Mahasiswa"]
        B_ACT["Task: Ajukan Cuti<br/>(id: Activity_1)"]
        B_DOC["DataObject: Formulir Cuti<br/>(id: DataObject_1)"]
        B_GW["ExclusiveGateway: Lengkap?<br/>(id: Gateway_1)"]
        B_ACT -->|sequenceFlow| B_GW
        B_DOC -.->|dataInputAssociation| B_ACT
        B_LANE -.->|flowNodeRef| B_ACT
    end

    subgraph LPG["Neo4j Labeled Property Graph"]
        direction LR
        N_LANE["(:Lane {name: 'Mahasiswa',<br/>bpmn_element_id: 'Lane_1'})"]
        N_ACT["(:Activity {name: 'Ajukan Cuti',<br/>sop_id: 'SOP-01',<br/>bpmn_element_id: 'Activity_1'})"]
        N_DOC["(:DataObject {name: 'Formulir Cuti',<br/>bpmn_element_id: 'DataObject_1'})"]
        N_GW["(:Gateway {name: 'Lengkap?',<br/>gateway_type: 'exclusive'})"]
        N_ACT -->|":NEXT_FLOW {condition, is_default}"| N_GW
        N_ACT -->|":REQUIRES_DOC"| N_DOC
        N_ACT -->|":PERFORMED_BY"| N_LANE
    end

    BPMN -->|"Proyeksi Deterministik (MERGE)<br/>+ Provenance & Qualified Dependencies"| LPG
```

*(Catatan visual sementara: diagram Mermaid di atas mendokumentasikan konsep Gambar 2.1 dan akan digambar ulang mengikuti aturan tata letak template UNDIP pada tahap finalisasi naskah.)*

## 2.5 Retrieval-Augmented Generation

*Retrieval-Augmented Generation* (RAG) menggabungkan komponen pencarian informasi (*retriever*) dengan model bahasa generatif (*generator*) untuk mengatasi keterbatasan LLM standar—seperti batas waktu pengetahuan (*knowledge cutoff*), halusinasi murni, dan ketiadaan pengetahuan privat organisasi—agar jawaban berlandaskan pada sumber pengetahuan eksternal yang terverifikasi (Bratanič & Hane, 2025; Wei & Wu, 2026). Pemilihan mekanisme representasi dan pencarian konteks pada komponen *retriever* sangat menentukan keandalan sistem, terutama ketika berhadapan dengan dokumen prosedural yang memiliki struktur alur ketat.

### 2.5.1 Keterbatasan Vector RAG Prosedural

Pendekatan *Vector RAG* konvensional bekerja dengan memecah dokumen menjadi potongan teks datar (*flat text chunks*), mengubah setiap potongan menjadi vektor numerik (*embedding*), lalu mengambil potongan dengan skor kemiripan kosinus (*cosine similarity*) tertinggi terhadap kueri pengguna (Krainovskikh & Samigulin, 2026; Wei & Wu, 2026). Meskipun efektif untuk pencarian fakta ringkas yang berdiri sendiri dalam satu paragraf, pendekatan ini menghadapi keterbatasan mendasar pada dokumen prosedural dan SOP karena informasi proses tersebar pada relasi antarlangkah, tabel aktor, dan ketentuan kondisi.

Berdasarkan sintesis literatur terkini, terdapat empat keterbatasan utama *Vector RAG* pada domain prosedural:

1. **Terputusnya urutan proses dan penalaran *multi-hop*:** Pertanyaan prosedural sering menuntut penelusuran berantai (*multi-hop*), misalnya menanyakan aktivitas yang terjadi beberapa langkah setelah tahap verifikasi atau menelusuri rantai persetujuan dari awal hingga akhir. Pemotongan teks menjadi potongan terisolasi berisiko memutus keterhubungan kausal antarlangkah dan rujukan lintas bagian (Bernardi dkk., 2024; Krainovskikh & Samigulin, 2026; Wei & Wu, 2026).
2. **Hilangnya konteks percabangan dan jalur bawaan:** Kondisi keputusan (*gateway*) serta cabang pengecualian dalam SOP sangat bergantung pada relasi ketergantungan bersyarat dari langkah sebelumnya. Ketika syarat cabang terpecah dari simpul keputusannya ke potongan teks berbeda, konteks kondisional mudah hilang dan menghasilkan jawaban yang tertukar antarjalur (Bernardi dkk., 2024; Barrasa & Webber, 2023).
3. **Kegagalan menangkap relasi terstruktur aktor, aktivitas, dan dokumen:** Matriks tanggung jawab pelaksana serta daftar berkas syarat dalam tabel SOP sering kehilangan struktur relasionalnya ketika diubah menjadi vektor teks datar, dan evaluasi kemiripan teks (*cosine similarity*) belum menjamin ketepatan relasi antar-entitas (Li dkk., 2025; Mallouhy dkk., 2026).
4. **Risiko halusinasi dan lemahnya mekanisme penolakan (*abstain*):** Pengambilan berbasis kemiripan vektor cenderung tetap mengembalikan potongan teks yang mirip secara leksikal (*false positive*) meskipun informasi yang ditanyakan tidak ada dalam SOP, sehingga memicu LLM menghasilkan jawaban yang tampak meyakinkan tetapi tidak berdasar (Bratanič & Hane, 2025; Krainovskikh & Samigulin, 2026; Wei & Wu, 2026).

### 2.5.2 Konsep Process-Aware GraphRAG

*GraphRAG* memperluas paradigma RAG dengan menggantikan pencarian potongan teks datar menggunakan penelusuran *knowledge graph* yang menyimpan entitas dan relasi secara eksplisit (Bratanič & Hane, 2025; Wei & Wu, 2026). Wei dan Wu (2026) merumuskan pergeseran paradigma *Graph-RAG* dalam dua prinsip utama yang relevan bagi domain SOP, yaitu pergeseran dari sekadar pencarian kemiripan menuju penalaran relasional (*from search to reasoning*) dan dari konteks buram menuju penalaran yang dapat diaudit (*from opaque to transparent*). Tahapan *Graph-based Indexing* pada kerangka ini mencakup definisi skema, perakitan graph, penjaminan kualitas (*quality assurance*), serta pengayaan metadata dan *provenance* (*graph enrichment*). Dalam *Process-Aware GraphRAG*, basis pengetahuan dibangun bukan dari ekstraksi teks bebas yang rentan eror, melainkan dari model proses terstruktur BPMN 2.0 XML yang telah diverifikasi terhadap SOP sumber (Bernardi dkk., 2024; Li dkk., 2025).

Keunggulan konseptual *Process-Aware GraphRAG* terletak pada kemampuannya melakukan penalaran **`multi-hop`** dan menjaga **`provenance`** bukti secara langsung pada tingkat struktur data. Ketika pengguna menanyakan alur berantai lintas aktor atau syarat setelah percabangan tertentu, sistem menelusuri lintasan *node* dan relasi berarah di dalam graph tanpa bergantung pada kedekatan posisi teks atau kemiripan kosinus semata (Bratanič & Hane, 2025; Wei & Wu, 2026). Selain itu, setiap sub-graph yang dikembalikan oleh kueri membawa identitas elemen BPMN dan referensi SOP asal sebagai bukti eksplisit. Apabila penelusuran graph tidak menemukan lintasan atau properti yang diminta, ketiadaan bukti tersebut menjadi sinyal objektif bagi model bahasa untuk melakukan **`abstain`** alih-alih mengarang jawaban (Bratanič & Hane, 2025; Krainovskikh & Samigulin, 2026).

## 2.6 Generasi Kueri Text-to-Cypher

*Text-to-Cypher* adalah teknik penerjemahan pertanyaan pengguna berbahasa alami menjadi kueri bahasa Cypher yang dapat dieksekusi langsung pada basis data Neo4j (Barrasa & Webber, 2023; Hornsteiner dkk., 2024). Mengacu pada praktik terbaik *Text-to-Cypher* oleh Bratanič dan Hane (2025), kualitas generasi kueri ditentukan oleh empat elemen utama pada perancangan *prompt*, yaitu:

1. ***Few-shot examples*:** menyertakan contoh pasangan pertanyaan dan kueri Cypher yang benar sebagai panduan *in-context learning*.
2. **Penyertaan skema basis data (*database schema prompting*):** memberikan daftar label *node*, tipe relasi, dan nama properti graph secara eksplisit agar LLM tidak mengarang struktur skema (Bratanič & Hane, 2025; Mandilara dkk., 2025).
3. ***Terminology mapping*:** memetakan istilah atau variasi bahasa pengguna ke nama entitas, alias SOP, atau nilai properti resmi di dalam graph guna mengurangi kegagalan pencocokan domain (Bratanič & Hane, 2025; Lehmacher dkk., 2026).
4. **Instruksi format dan pengamanan (*guardrails*):** mewajibkan keluaran kueri baca-saja (*read-only*) tanpa perintah mutasi data (`CREATE`, `MERGE`, `DELETE`, `SET`), dilengkapi validasi *allowlist* skema, pemeriksaan rencana eksekusi melalui `EXPLAIN`, pembatasan jumlah baris (`LIMIT`), serta batas waktu eksekusi (Barrasa & Webber, 2023; Bratanič & Hane, 2025).

Untuk menilai keandalan komponen penerjemahan kueri ini, diperlukan **Evaluasi Lapisan 2 (Diagnostik *Text-to-Cypher*)** yang memisahkan kesalahan sintaksis dari kesalahan semantik. Mengacu pada Mandilara dkk. (2025), diagnostik kueri Cypher mencakup pemeriksaan validitas sintaks, kesesuaian label skema, kesesuaian properti, serta perbandingan hasil eksekusi terhadap kueri acuan (*execution accuracy*). Hornsteiner dkk. (2024) menegaskan bahwa satu pertanyaan bahasa alami dapat dijawab oleh beberapa variasi penulisan Cypher yang berbeda secara sintaksis tetapi ekuivalen secara hasil, sehingga evaluasi perlu menerima kueri yang ekuivalen sekaligus mencatat kasus kueri valid yang mengembalikan hasil kosong. Selain itu, Lehmacher dkk. (2026) menunjukkan bahwa kegagalan *Text-to-Cypher* pada domain khusus sering bersumber dari ketidaksesuaian pemetaan istilah pengguna ke entitas atau properti skema, sehingga ketepatan *terminology mapping* menjadi bagian penting dalam diagnostik kueri.

## 2.7 Evaluasi Sistem Process-Aware GraphRAG

Evaluasi sistem *Process-Aware GraphRAG* tidak cukup hanya menilai kelancaran teks jawaban akhir, karena kegagalan pada satu komponen dapat tertutup oleh kebetulan atau sebaliknya memicu halusinasi pada komponen berikutnya (Bratanič & Hane, 2025; Wei & Wu, 2026). Oleh karena itu, selain evaluasi kualitas model BPMN (Lapisan 1 pada Sub-bab 2.3) dan diagnostik *Text-to-Cypher* (Lapisan 2 pada Sub-bab 2.6), evaluasi sistem mencakup penilaian retrieval dan dukungan bukti, ketepatan jawaban per kategori pertanyaan, serta aspek operasional.

### 2.7.1 Evaluasi Retrieval dan Dukungan Bukti

Pada **Evaluasi Lapisan 3 (Kelengkapan Bukti dan *Faithfulness*)**, kinerja komponen pengambilan informasi pada graph diukur dengan membandingkan sub-graph bukti yang diambil sistem (identitas `bpmn_element_id` pada *node* maupun relasi) terhadap himpunan bukti acuan (*ground truth*). Mengacu pada kerangka metrik *retrieval* berbasis graph oleh Wei dan Wu (2026) serta evaluasi berbasis bukti oleh Krainovskikh dan Samigulin (2026), pengukuran dilakukan melalui ***Node-level Precision*** (proporsi *node* elemen bukti yang relevan di antara seluruh *node* yang diambil sistem), ***Node-level Recall*** dan ***Edge-level Recall*** (proporsi *node* dan relasi penting acuan yang berhasil ditemukan oleh sistem), serta ***Context Recall*** (kecukupan konteks terambil untuk menopang setiap pernyataan pada jawaban acuan sebagaimana dirumuskan Bratanič & Hane, 2025). Nilai *precision* yang tinggi menunjukkan konteks graph tidak dipenuhi *noise* dari elemen SOP lain, sementara nilai *recall* yang tinggi memastikan tidak ada syarat, aktor, atau cabang penting yang terlewat sebelum jawaban disusun.

Selanjutnya, kesetiaan jawaban akhir terhadap bukti yang diambil diukur melalui metrik ***faithfulness*** (Bratanič & Hane, 2025; Wei & Wu, 2026). Pada evaluasi berbasis klaim atau pernyataan (*statement/claim-level faithfulness*), setiap pernyataan faktual atau prosedural di dalam jawaban yang dihasilkan LLM diperiksa apakah memiliki dukungan eksplisit dari sub-graph dan properti **`provenance`** yang dikembalikan oleh tahap *retrieval*. Jawaban dinilai *faithful* apabila tidak menambahkan langkah, aktor, dokumen, ataupun syarat cabang yang tidak tercantum pada bukti graph hasil eksekusi kueri. Penerapan validasi *provenance* dan pengukuran *faithfulness* secara langsung menekan risiko halusinasi dan memastikan setiap klaim jawaban dapat ditelusuri ke sumber SOP resmi (Bratanič & Hane, 2025; Krainovskikh & Samigulin, 2026).

### 2.7.2 Kategori Pertanyaan dan Rubrik Jawaban

Untuk menguji kapabilitas sistem secara menyeluruh pada domain prosedural, pertanyaan uji perlu dikelompokkan berdasarkan kompleksitas struktur prosesnya (Bernardi dkk., 2024). Kategori pertanyaan yang digunakan mencakup:

1. **Pertanyaan faktual:** menanyakan atribut tunggal pada suatu elemen SOP, seperti pelaksana suatu aktivitas atau dokumen syarat pada satu tahap tertentu.
2. **Pertanyaan urutan proses:** menanyakan langkah sebelum atau sesudah suatu aktivitas dalam alur linear.
3. **Pertanyaan kondisional (*gateway*):** menanyakan tindakan atau jalur yang harus ditempuh ketika suatu syarat terpenuhi, tidak terpenuhi, atau mengikuti jalur bawaan (*default*).
4. **Pertanyaan *multi-hop*:** menanyakan keterkaitan yang menuntut penelusuran berantai melintasi beberapa aktivitas, *gateway*, aktor, atau lintas SOP yang saling terhubung (Wei & Wu, 2026).
5. **Pertanyaan di luar cakupan (*abstain*):** menanyakan informasi yang tidak diatur di dalam dokumen SOP resmi guna menguji kemampuan sistem menolak menjawab secara jujur tanpa mengarang fakta.

Pada **Evaluasi Lapisan 4 (Ketepatan Jawaban)**, jawaban sistem dinilai menggunakan rubrik tiga tingkat—yaitu **benar**, **sebagian**, dan **salah**—untuk membedakan jawaban yang lengkap dan akurat dari jawaban yang hanya mencakup sebagian syarat atau keliru alurnya (Bernardi dkk., 2024), selaras dengan pendekatan *Answer Correctness* berbasis pencocokan pernyataan terhadap *ground truth* (*true positive*, *false positive*, dan *false negative*) oleh Bratanič dan Hane (2025). Pada **Evaluasi Lapisan 5 (Ketepatan *Abstain* dan Konsistensi Parafrasa)**, sistem diuji apakah mampu melakukan *abstain* secara tepat pada pertanyaan tidak terjawab (*abstain* benar) tanpa menolak pertanyaan yang sebenarnya ada jawabannya (*abstain* keliru), serta diuji konsistensinya terhadap variasi parafrasa pertanyaan. Untuk menjaga validitas evaluasi dan mencegah kebocoran data (*data leakage*), Wei dan Wu (2026) menetapkan prinsip ***Standardized Data Splits***, yakni pemisahan tegas antara set data pengembangan (*development set*) yang digunakan selama perancangan *prompt* dengan set data uji final yang dikunci (*locked test set*).

### 2.7.3 Evaluasi Aspek Operasional

Selain ketepatan *retrieval* dan jawaban, penerapan *Process-Aware GraphRAG* dalam skenario layanan nyata menuntut pemantauan biaya komputasi dan waktu tanggap pada **Evaluasi Lapisan 6 (Aspek Operasional)**. Mengacu pada kerangka metrik kinerja sistem oleh Wei dan Wu (2026) serta pengukuran waktu tanggap *Text-to-Cypher* oleh Hornsteiner dkk. (2024), **latensi** diukur secara terpilah per tahap—meliputi waktu generasi dan validasi kueri ($L_{\text{query}}$), waktu penelusuran basis data graph ($L_{\text{retrieval}}$), serta waktu inferensi LLM untuk menyusun jawaban ($L_{\text{generation}}$)—guna mengidentifikasi komponen yang menjadi hambatan waktu tanggap. Sejalan dengan itu, pencatatan **konsumsi token** masukan dan keluaran LLM digunakan sebagai indikator efisiensi sumber daya guna menilai kelayakan operasional ketika sistem diperluas ke seluruh korpus SOP (Wei & Wu, 2026).

## 2.8 Kerangka Pemikiran

Kerangka pemikiran penelitian ini berangkat dari permasalahan praktis bahwa pengguna layanan akademik FSM Universitas Diponegoro membutuhkan jawaban prosedural yang akurat, lengkap, dan dapat ditelusuri terhadap dokumen SOP resmi sebagai *private domain knowledge*, sedangkan pendekatan *Vector RAG* konvensional memiliki empat keterbatasan utama pada dokumen terstruktur—yakni terputusnya urutan *multi-hop*, hilangnya konteks percabangan *gateway*, lemahnya penangkapan relasi terstruktur aktor–aktivitas–dokumen, serta risiko halusinasi akibat ketiadaan mekanisme *abstain* berbasis bukti. Untuk menjawab tantangan tersebut, dokumen SOP (PDF naratif dan tabel DOCX) dimodelkan ke dalam **BPMN 2.0 XML** yang diaudit fidelitasnya, lalu diproyeksikan secara deterministik ke dalam **Neo4j *Labeled Property Graph*** dengan menerapkan pola *Qualified Dependencies* dan pelestarian identitas serta properti *provenance*.

Pada tahap tanya jawab, pertanyaan pengguna diproses melalui ***Process-Aware GraphRAG*** menggunakan *terminology mapping* dan *Text-to-Cypher* yang dilindungi *guardrails* baca-saja (*read-only*) serta validasi *provenance* bukti sebelum jawaban disusun oleh LLM (atau melakukan *abstain* jika bukti tidak tersedia). Kapabilitas sistem tersebut selanjutnya dievaluasi secara menyeluruh pada *locked test set* anti-*leakage* melalui enam lapisan evaluasi—mulai dari fidelitas BPMN dan graph, diagnostik *Text-to-Cypher*, *Node/Edge-level Precision & Recall* dan *faithfulness*, ketepatan jawaban 3 tingkat pada lima kategori pertanyaan, ketepatan *abstain* dan konsistensi parafrasa, hingga dekomposisi latensi per tahap dan konsumsi token—disertai analisis taksonomi kesalahan untuk memetakan batas kemampuan sistem. Alur logis kerangka pemikiran penelitian ini ditunjukkan pada Gambar 2.2.

**Gambar 2.2 Diagram Kerangka Pemikiran Penelitian**

```mermaid
flowchart TD
    A["Masalah Domain<br/>Tanya jawab SOP layanan akademik FSM Undip<br/>(private domain knowledge: urutan, cabang, aktor-dokumen, batas cakupan)"]
    B["Keterbatasan Vector RAG (Literatur)<br/>1. Urutan & multi-hop terputus<br/>2. Konteks gateway hilang<br/>3. Relasi aktor-aktivitas-dokumen lemah<br/>4. False positive & halusinasi (tanpa abstain)"]
    C["Representasi Terstruktur<br/>Pemodelan BPMN 2.0 XML terverifikasi SOP<br/>→ Proyeksi Neo4j LPG (Qualified Dependencies + Provenance)"]
    D["Pipeline Process-Aware GraphRAG<br/>Terminology Mapping + Text-to-Cypher (read-only guardrails)<br/>→ Retrieval bukti ber-provenance → Jawaban / Abstain"]
    E["Evaluasi Berlapis (6 Lapisan) & Error Analysis<br/>1. Fidelitas BPMN-Graph | 2. Diagnostik Text-to-Cypher<br/>3. Node/Edge Precision-Recall & Faithfulness | 4. Akurasi 3 Tingkat<br/>5. Abstain & Konsistensi Parafrasa | 6. Latensi per Tahap & Token"]

    A --> B --> C --> D --> E
```

*(Catatan visual sementara: diagram Mermaid di atas mendokumentasikan konsep Gambar 2.2 dan akan digambar ulang mengikuti aturan tata letak template UNDIP pada tahap finalisasi naskah.)*
