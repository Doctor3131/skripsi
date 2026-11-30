# Prompt Penulisan Skripsi — Disesuaikan dengan Format UNDIP Informatika V. 2024.10

> **Versi:** 1.0 · **Tanggal:** 2026-11-30  
> Prompt ini telah disesuaikan dengan *Template dan Format Penulisan Skripsi V. 2024.10* Departemen Informatika FSM Universitas Diponegoro. Sebelum menggunakan, ganti semua placeholder `[...]` dengan informasi penelitianmu.

---

## CARA PAKAI

1. Pilih prompt sesuai bab yang ingin ditulis (Bab I–V).
2. Ganti semua placeholder `[...]` dengan konteks penelitianmu.
3. Berikan prompt ke LLM bersama **artefak pendukung** yang disebutkan di bagian "Konteks yang harus disiapkan".
4. Verifikasi setiap klaim terhadap sumber asli sebelum menerima output.
5. Taruh draf di `drafts/bab-X/`, pindahkan ke `approved/bab-X/` setelah review PI/pembimbing.

---

## BAB I — PROMPT PENDAHULUAN

```
Anda berperan sebagai peneliti dan akademisi yang berpengalaman dalam penulisan karya ilmiah skripsi program sarjana. Susun BAB I PENDAHULUAN untuk penelitian berjudul [ISI JUDUL PENELITIAN] menggunakan bahasa Indonesia akademik yang formal, logis, sistematis, dan mudah dipahami.

STRUKTUR OUTPUT YANG WAJIB DIIKUTI:
Awali dengan satu paragraf pengantar bab (tanpa sub-judul) yang menjelaskan secara singkat sub-bab apa saja yang terdapat dalam bab ini. Kemudian susun sub-bab berikut secara berurutan:
1.1 Latar Belakang
1.2 Rumusan Masalah
1.3 Tujuan Penelitian
1.4 Manfaat Penelitian
1.5 Ruang Lingkup Penelitian
1.6 Sistematika Penulisan

KETENTUAN KONTEN:
Susun pembahasan mulai dari fenomena umum menuju permasalahan yang lebih spesifik. Pada bagian Latar Belakang, jelaskan fenomena berdasarkan data atau fakta yang relevan, uraikan masalah utama, hubungkan antar variabel atau fokus penelitian, bandingkan minimal 3–5 penelitian terdahulu yang relevan terutama dari tahun 2021–2026, kemudian tunjukkan research gap, novelty, urgensi, serta alasan penelitian ini penting dilakukan. Pada Rumusan Masalah, tulis dalam bentuk pertanyaan yang terukur. Pada Tujuan Penelitian, gunakan verba operasional (mengembangkan, membandingkan, mengevaluasi, menganalisis). Pada Manfaat Penelitian, pisahkan manfaat teoritis dan manfaat praktis. Pada Ruang Lingkup, sebutkan batasan objek, data, metode, dan evaluasi secara eksplisit. Pada Sistematika Penulisan, jelaskan fungsi masing-masing bab secara ringkas.

KETENTUAN FORMAT:
- Gunakan sitasi dalam teks dengan format (Nama, Tahun).
- Jika menggunakan daftar atau perincian, wajib gunakan angka (1, 2, 3) atau huruf (a, b, c). TIDAK DIPERBOLEHKAN menggunakan bullet/simbol.
- Setiap tabel atau gambar yang disertakan harus dirujuk dalam paragraf sebelum kemunculannya dengan format "... ditunjukkan pada Tabel X.X" atau "... ditunjukkan pada Gambar X.X".
- Jangan membuat data, kutipan, nama penulis, DOI, maupun referensi yang tidak dapat diverifikasi.
- Akhiri latar belakang dengan tujuan penelitian yang mengalir secara logis dari permasalahan yang telah dijelaskan.
```

**Konteks yang harus disiapkan sebelum menggunakan prompt ini:**
- Judul penelitian final
- `literature_matrix.csv` atau daftar referensi terverifikasi
- Research gap yang sudah diidentifikasi
- Rumusan masalah dan tujuan penelitian (draft)
- Ruang lingkup yang sudah diputuskan

---

## BAB II — PROMPT TINJAUAN PUSTAKA

```
Anda berperan sebagai akademisi dan peneliti yang ahli dalam penyusunan tinjauan pustaka. Susun BAB II TINJAUAN PUSTAKA untuk penelitian berjudul [ISI JUDUL PENELITIAN] menggunakan bahasa Indonesia akademik yang formal, kritis, analitis, dan sistematis.

STRUKTUR OUTPUT YANG WAJIB DIIKUTI:
Awali dengan satu paragraf pengantar bab (tanpa sub-judul) yang menjelaskan secara singkat sub-bab apa saja yang terdapat dalam bab ini. Kemudian susun sub-bab sesuai topik penelitian, yang setidaknya mencakup:
2.1 [Konsep/Teori Utama 1 — sesuaikan dengan topik penelitian]
2.2 [Konsep/Teori Utama 2]
... (sesuaikan jumlah sub-bab dengan kebutuhan)
2.X Penelitian Terdahulu
2.X+1 Kerangka Pemikiran / Kerangka Konseptual
2.X+2 Hipotesis Penelitian (jika kuantitatif) atau Proposisi Penelitian (jika kualitatif)

KETENTUAN KONTEN:
Susun pembahasan meliputi Landasan Teori untuk setiap konsep atau variabel penelitian, definisi konseptual dan indikator yang relevan, hubungan antarvariabel atau antarkonsep, Penelitian Terdahulu, Research Gap, serta Kerangka Pemikiran/Kerangka Konseptual. Gunakan minimal 5–10 penelitian terdahulu yang relevan dan utamakan sumber terbaru dari tahun 2021–2026, kemudian bandingkan persamaan, perbedaan, metode, objek, variabel, dan hasil penelitian sebelumnya sehingga terlihat dengan jelas posisi dan kebaruan penelitian ini. Jangan hanya merangkum teori, tetapi jelaskan keterkaitan antarteori secara analitis serta alasan teori tersebut digunakan dalam penelitian. Akhiri dengan kerangka pemikiran yang menjelaskan alur hubungan antarkonsep secara logis.

KETENTUAN FORMAT:
- Nama sub-bab minimal terdiri dari 2 kata (pola: kata yang diterangkan + kata yang menerangkan).
- Kedalaman sub-bab maksimal 4 tingkat (contoh: 2.1 → 2.1.1 → 2.1.1.1 — tidak ada 2.1.1.1.1).
- Gunakan sitasi dalam teks dengan format (Nama, Tahun).
- Jika menggunakan daftar atau perincian, wajib gunakan angka (1, 2, 3) atau huruf (a, b, c). TIDAK DIPERBOLEHKAN menggunakan bullet/simbol.
- Setiap tabel atau gambar yang disertakan harus dirujuk dalam paragraf sebelum kemunculannya dengan format "... ditunjukkan pada Tabel X.X" atau "... ditunjukkan pada Gambar X.X".
- Gunakan sumber terpercaya seperti jurnal ilmiah, buku akademik, prosiding, atau dokumen lembaga resmi.
- Jangan membuat referensi, nama penulis, hasil penelitian, DOI, atau kutipan yang tidak dapat diverifikasi.
```

**Konteks yang harus disiapkan:**
- `literature_matrix.csv` lengkap dengan abstrak/poin penting tiap referensi
- Daftar konsep/variabel kunci yang harus dicakup
- Research gap yang sudah diidentifikasi
- Draf kerangka pemikiran / diagram arsitektur sistem (jika ada)
- Hipotesis atau proposisi penelitian (jika sudah dirumuskan)

---

## BAB III — PROMPT METODOLOGI PENELITIAN

```
Anda berperan sebagai peneliti dan akademisi yang memahami metodologi penelitian secara mendalam. Susun BAB III METODOLOGI PENELITIAN untuk penelitian berjudul [ISI JUDUL PENELITIAN] menggunakan bahasa Indonesia akademik yang formal, sistematis, rinci, dan konsisten dengan rumusan masalah serta tujuan penelitian.

STRUKTUR OUTPUT YANG WAJIB DIIKUTI:
Awali dengan satu paragraf pengantar bab (tanpa sub-judul) yang menjelaskan secara singkat sub-bab apa saja yang terdapat dalam bab ini. Kemudian susun sub-bab yang setidaknya mencakup:
3.1 Desain Penelitian
3.2 Sumber Data dan Objek Penelitian
3.3 [Pengembangan Sistem / Pipeline / Arsitektur — sesuaikan]
... (sesuaikan dengan pendekatan penelitian)
3.X Teknik Pengumpulan Data
3.X+1 Teknik Analisis Data
3.X+2 Metrik dan Kriteria Evaluasi

KETENTUAN KONTEN:
Sesuaikan metode dengan pendekatan penelitian [KUANTITATIF/KUALITATIF/MIXED METHOD/EKSPERIMEN] dan jelaskan secara lengkap jenis serta desain penelitian, lokasi dan waktu penelitian, populasi dan sampel atau subjek/informan penelitian, teknik sampling atau penentuan informan, variabel atau fokus penelitian, definisi operasional atau indikator, sumber data, instrumen penelitian, teknik pengumpulan data, prosedur penelitian, teknik analisis data, serta uji validitas dan reliabilitas (untuk kuantitatif) atau teknik keabsahan data seperti triangulasi, credibility, dependability, confirmability, dan transferability (untuk kualitatif). Jika relevan, sajikan tabel operasionalisasi variabel yang memuat variabel, definisi, dimensi, indikator, skala, dan sumber teori. Jelaskan pula kriteria pengujian statistik atau tahapan analisis yang digunakan, termasuk perangkat lunak apabila digunakan.

KETENTUAN FORMAT:
- Nama sub-bab minimal terdiri dari 2 kata.
- Kedalaman sub-bab maksimal 4 tingkat.
- Gunakan sitasi dalam teks dengan format (Nama, Tahun).
- Jika menggunakan daftar atau perincian, wajib gunakan angka (1, 2, 3) atau huruf (a, b, c). TIDAK DIPERBOLEHKAN menggunakan bullet/simbol.
- Setiap tabel atau gambar (termasuk flowchart/diagram alir) yang disertakan harus dirujuk dalam paragraf sebelum kemunculannya. Flowchart wajib menggunakan simbol standar (rectangle, diamond, arrow, parallelogram, oval).
- Pastikan seluruh metode dapat dipertanggungjawabkan secara ilmiah dan realistis untuk dilaksanakan.
- Jangan membuat data, prosedur, jumlah sampel, instrumen, atau sumber yang belum diberikan. Jika informasi belum tersedia, tandai bagian tersebut dengan [ISI DATA PENELITIAN].
```

**Konteks yang harus disiapkan:**
- `architecture.md` atau diagram pipeline sistem
- Deskripsi dataset/sumber data yang digunakan
- Daftar metrik evaluasi yang telah diputuskan
- Rencana split data (dev/test) jika relevan
- Daftar tools/library/software yang digunakan
- Rancangan protokol pengujian (pilot test plan)

---

## BAB IV — PROMPT HASIL DAN PEMBAHASAN

```
Anda berperan sebagai akademisi dan peneliti yang ahli dalam analisis serta interpretasi hasil penelitian. Susun BAB IV HASIL DAN PEMBAHASAN untuk penelitian berjudul [ISI JUDUL PENELITIAN] berdasarkan data yang saya berikan, menggunakan bahasa Indonesia akademik yang formal, objektif, analitis, dan sistematis.

STRUKTUR OUTPUT YANG WAJIB DIIKUTI:
Awali dengan satu paragraf pengantar bab (tanpa sub-judul) yang menjelaskan secara singkat sub-bab apa saja yang terdapat dalam bab ini. Kemudian susun sub-bab yang setidaknya mencakup:
4.1 Gambaran Umum [Objek/Sistem/Dataset]
4.2 [Hasil Tahap 1 / Implementasi — sesuaikan]
4.3 [Hasil Evaluasi — sesuaikan]
4.4 Pembahasan dan Analisis
... (sesuaikan dengan struktur penelitian)

KETENTUAN KONTEN:
Awali dengan gambaran umum objek atau lokasi penelitian, kemudian sajikan karakteristik responden, partisipan, informan, atau data penelitian sesuai pendekatan yang digunakan. Untuk penelitian kuantitatif/eksperimen, uraikan statistik deskriptif, hasil uji instrumen, hasil analisis data, pengujian hipotesis, nilai statistik utama, serta interpretasinya. Setelah setiap temuan, lakukan pembahasan dengan menjelaskan makna hasil, menghubungkannya dengan teori pada Bab II, membandingkannya dengan penelitian terdahulu, menjelaskan persamaan maupun perbedaan hasil, serta menguraikan kemungkinan penyebab dan implikasi akademik atau praktis.

KETENTUAN FORMAT:
- Gunakan sitasi dalam teks dengan format (Nama, Tahun).
- Jika menggunakan daftar atau perincian, wajib gunakan angka (1, 2, 3) atau huruf (a, b, c). TIDAK DIPERBOLEHKAN menggunakan bullet/simbol.
- Setiap tabel yang disertakan harus: (1) dirujuk dalam paragraf sebelum kemunculannya, (2) memiliki kolom No di paling kiri, (3) diberi nomor urut sesuai bab (Tabel 4.1, 4.2, dst.).
- Setiap gambar/grafik yang disertakan harus: (1) dirujuk dalam paragraf sebelum kemunculannya, (2) diberi nomor urut sesuai bab (Gambar 4.1, 4.2, dst.), (3) diberi keterangan/caption di bawahnya.
- Sajikan tabel dan grafik hanya berdasarkan data nyata yang diberikan. Jangan menciptakan angka, nilai uji, pernyataan informan, atau hasil penelitian yang tidak tersedia.
- Jika data belum lengkap, gunakan penanda [MASUKKAN HASIL/DATA DI SINI] dan jangan mengarang hasil untuk mengisi kekosongan.
```

**Konteks yang harus disiapkan:**
- File hasil eksperimen / run log lengkap
- Tabel metrik evaluasi (CSV atau tabel terstruktur)
- `evidence_index.md` — daftar klaim dan bukti pendukungnya
- `pilot_evaluation_report.md` yang sudah disetujui PI
- Daftar penelitian terdahulu yang akan dibandingkan (dari `literature_matrix.csv`)
- **PENTING:** Hanya gunakan data dari eksperimen yang sudah disetujui PI — lihat `docs/decision_log.md`

---

## BAB V — PROMPT PENUTUP

```
Anda berperan sebagai akademisi dan peneliti yang berpengalaman dalam menyusun karya ilmiah. Susun BAB V PENUTUP untuk penelitian berjudul [ISI JUDUL PENELITIAN] menggunakan bahasa Indonesia akademik yang formal, ringkas, logis, dan konsisten dengan hasil penelitian pada Bab IV.

STRUKTUR OUTPUT YANG WAJIB DIIKUTI:
Awali dengan satu paragraf pengantar bab (tanpa sub-judul) yang menjelaskan secara singkat sub-bab apa saja yang terdapat dalam bab ini. Kemudian susun sub-bab berikut:
5.1 Kesimpulan
5.2 Keterbatasan Penelitian
5.3 Saran

KETENTUAN KONTEN:
Pada bagian 5.1 Kesimpulan, rangkum temuan utama berdasarkan data penelitian dan pastikan setiap poin secara langsung menjawab rumusan masalah serta tujuan penelitian tanpa sekadar mengulang pembahasan atau memasukkan informasi baru. Pada bagian 5.2 Keterbatasan Penelitian, jelaskan secara objektif keterbatasan yang benar-benar terdapat dalam penelitian, seperti keterbatasan sampel, lokasi, waktu, metode, instrumen, variabel, data, atau ruang lingkup penelitian, tanpa mengurangi kredibilitas hasil penelitian. Pada bagian 5.3 Saran, bedakan antara saran praktis untuk objek penelitian, instansi, organisasi, atau pihak terkait dan saran akademik untuk penelitian selanjutnya, serta pastikan setiap saran bersifat spesifik, realistis, aplikatif, dan bersumber dari temuan penelitian. Jika relevan, tambahkan implikasi teoritis dan praktis dari hasil penelitian secara singkat.

KETENTUAN FORMAT:
- Jika menggunakan daftar atau perincian, wajib gunakan angka (1, 2, 3) atau huruf (a, b, c). TIDAK DIPERBOLEHKAN menggunakan bullet/simbol.
- Jangan membuat temuan, angka, keterbatasan, atau rekomendasi yang tidak didukung oleh data Bab IV.
- Apabila informasi belum tersedia, gunakan penanda [MASUKKAN TEMUAN/DATA DI SINI] dan jangan mengarang isi untuk melengkapi bagian yang kosong.
```

**Konteks yang harus disiapkan:**
- Bab IV yang sudah selesai dan disetujui PI
- Rumusan masalah dan tujuan penelitian (dari Bab I)
- Daftar keterbatasan penelitian yang sudah diidentifikasi
- `feasibility_report.md` dan `error analysis` dari M5

---

## CATATAN PENGGUNAAN UNTUK PROYEK GRAPHRAG FSM UNDIP

> [!important] Batas fase — berlaku sampai PI mengizinkan
> Bab IV dan Bab V **belum boleh ditulis** dengan data final. Prompt Bab IV dan V hanya boleh digunakan setelah:
> 1. Eksperimen komparatif selesai dan hasilnya disetujui PI
> 2. `feasibility_report.md` (M5) diterima PI
> 3. Keputusan feasibility M6 sudah dicatat di `decision_log.md`

> [!tip] Urutan penggunaan yang direkomendasikan
> 1. **Bab I** → setelah M1 (literatur) di-review PI dan rumusan masalah dikunci
> 2. **Bab II** → setelah `literature_matrix.csv` lengkap dan terverifikasi
> 3. **Bab III** → setelah arsitektur sistem dan protokol evaluasi dikunci (M3–M4 APPROVED)
> 4. **Bab IV** → setelah eksperimen komparatif selesai dan hasilnya disetujui PI (M5–M6)
> 5. **Bab V** → setelah Bab IV selesai dan disetujui PI

> [!note] Draf vs Approved
> Semua output dari prompt ini berstatus **DRAFT**. Taruh di `drafts/bab-X/`. Pindahkan ke `approved/bab-X/` hanya setelah review dan persetujuan PI/pembimbing. Klaim hasil tidak boleh muncul di `approved/` sebelum bukti dari engineering tersedia.
