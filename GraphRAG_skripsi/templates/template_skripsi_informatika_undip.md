# Template Penulisan Skripsi — Departemen Informatika FSM Universitas Diponegoro

> Dokumen ini menyimpan isi dan petunjuk format resmi dari [02. Template dan Format Penulisan Skripsi V. 2024.10.docx](02.%20Template%20dan%20Format%20Penulisan%20Skripsi%20V.%202024.10.docx) (Program Studi Informatika, Fakultas Sains dan Matematika, Universitas Diponegoro) sebagai acuan struktur, bagian formal, aturan tipografi, penomoran, sitasi, dan daftar pustaka.

## Spesifikasi Halaman & Tipografi (dari file `.docx`)

- **Ukuran kertas:** A4 (`21,0 cm × 29,7 cm` / `11906 × 16838` twips)
- **Margin:** Atas `3,0 cm` (`1701`), Kiri `3,0 cm` (`1701`), Bawah `2,5 cm` (`1418`), Kanan `2,5 cm` (`1418`), Header/Footer `1,5 cm` (`851`)
- **Font isi utama:** `Times New Roman`, ukuran `12 pt` (`sz=24` half-pt)
- **Font source code:** `Courier New`, ukuran `10 pt` (`sz=20` half-pt)
- **Media tertanam di `.docx`:** 3 gambar (`word/media/image1.png`–`image3.png`)

---

## COVER

```text
APLIKASI DATA MINING
UNTUK PENGUKURAN LOYALITAS PELANGGAN TOKO
MENGGUNAKAN NAÏVE BAYES CLASSIFIER
(Studi Kasus di PT. ABCDEFG Semarang)

[Logo Universitas Diponegoro — tinggi 4,4 cm × lebar 4,0 cm]

SKRIPSI

Disusun Sebagai Salah Satu Syarat
untuk Memperoleh Gelar Sarjana Komputer
pada Program Studi Informatika

Disusun oleh:
Windi Chan Morsella
24060122140001

DEPARTEMEN INFORMATIKA
FAKULTAS SAINS DAN MATEMATIKA
UNIVERSITAS DIPONEGORO
2024
```

> **Petunjuk COVER (hapus tabel merah ini pada naskah final):**
> - Perhatikan kepantasan pemenggalan kata di setiap baris pada kalimat judul.
> - Ukuran logo UNDIP: **tinggi 4,4 cm dan lebar 4,0 cm** (Sesuai Surat Edaran Rektor No: 16 /UN7.P/SE/2021).
> - Upayakan jarak spasi antar teks sama.

---

## HALAMAN PERNYATAAN KEASLIAN SKRIPSI

Saya yang bertanda tangan di bawah ini :

- **Nama** : Windi Chan Morsella
- **NIM** : 24060122140001
- **Judul** : Aplikasi Data Mining Untuk Pengukuran Loyalitas Pelanggan Toko Menggunakan Naïve Bayes Classifier (Studi Kasus di PT. ABCDEFG Semarang)

Dengan ini saya menyatakan bahwa dalam skripsi ini tidak terdapat karya yang pernah diajukan untuk memperoleh gelar kesarjanaan di suatu Perguruan Tinggi, dan sepanjang pengetahuan saya juga tidak terdapat karya atau pendapat yang pernah ditulis atau diterbitkan oleh orang lain, kecuali yang secara tertulis diacu dalam naskah ini dan disebutkan di dalam daftar pustaka.

Semarang, 09 Juni 2024

*Materai Rp. 10.000,-*

Windi Chan Morsella  
24060122140001

---

## HALAMAN PENGESAHAN

- **Judul** : Aplikasi Data Mining untuk Pengukuran Loyalitas Pelanggan Toko Menggunakan Naïve Bayes Classifier (Studi Kasus di PT. ABCDEFG Semarang)
- **Nama** : Windi Chan Morsella
- **NIM** : 24060122140001

Telah diujikan pada sidang tugas akhir dan dinyatakan lulus pada tanggal …………………

Semarang, 13 Januari 2024

| Pembimbing 1, | Pembimbing 2, |
|---|---|
| **Dinar, M.K.N, S.T., M.InfoTech.(Comp)., Ph.D.**<br>NIP. 19760110 200912 2 002 | **Priyo Sidik Sasongko, S.Si., M.Kom.**<br>NIP. 19700705 199702 1 001 |

Mengetahui,

| Ketua Departemen Informatika | Ketua Panitia Penguji Tugas Akhir |
|---|---|
| **Dr. Aris Sugiharto, S.Si., M.Kom.**<br>NIP. 19710811 199702 1 004 | **………………………………..**<br>NIP. |

> **Petunjuk HALAMAN PENGESAHAN (hapus tabel merah ini pada naskah final):**
> - Biarkan tanggal lulus dalam keadaan kosong. Tanggal lulus tersebut ditentukan oleh ketua penguji Tugas Akhir setelah proses revisi selesai.

---

## KATA PENGANTAR

Bagian ini adalah kata pengantar. Bagian ini digunakan untuk memberikan penjelasan kepada pembaca tentang apa yang ingin disampaikan penulis mengenai redaksional penulisan tugas akhir ini. Misalnya tentang panduan kepada pembaca, ucapan terima kasih, pendedikasian kepada siapa tugas akhir ini dibuat, dan sebagainya (bukan menceritakan tentang kandungan / isi tugas akhir).

Buatlah kata pengantar dengan bahasa yang baik dan sopan. Sebagai seorang sarjana Anda tentu dapat membedakan kalimat yang baik dan yang buruk. Gunakan kaidah penulisan bahasa yang sesuai EYD, jangan menggunakan kalimat-kalimat yang dirasa lucu dan berlebihan. Naskah ini akan dibaca oleh orang lain, oleh karena itu tunjukanlah intelligensia Anda dengan membuat kalimat yang baik, benar, dan sopan.

Semarang, 03 Juni 2024  
Penulis

---

## HALAMAN PERNYATAAN PERSETUJUAN PUBLIKASI SKRIPSI UNTUK KEPENTINGAN AKADEMIS

Sebagai civitas akademik Universitas Diponegoro, saya yang bertanda tangan di bawah ini:

- **Nama** : Windi Chan Morsella
- **NIM** : 24060122140001
- **Program Studi** : Informatika
- **Departemen** : Informatika
- **Fakultas** : Sains dan Matematika
- **Jenis Karya** : Skripsi

demi pengembangan ilmu pengetahuan, menyetujui untuk memberikan Hak Bebas Royalti Noneksklusif (Non-exclusive Royalty Free Right) kepada Universitas Diponegoro atas karya ilmiah saya yang berjudul:

**Aplikasi Data Mining untuk Pengukuran Loyalitas Pelanggan Toko Menggunakan Naïve Bayes Classifier (Studi Kasus di PT. ABCDEFG Semarang)**

beserta perangkat yang ada (jika diperlukan). Dengan Hak Bebas Royalti Non-eksklusif ini Universitas Diponegoro berhak menyimpan, mengalihmedia/formatkan, mengelola dalam bentuk pangkalan data (database), merawat, dan mempublikasikan skripsi saya tanpa meminta izin dari saya selama tetap mencantumkan nama saya sebagai penulis/pencipta dan sebagai pemilik Hak Cipta.

Demikian pernyataan ini saya buat dengan sebenarnya.

Semarang, 09 Juni 2024

*Materai Rp. 10.000,-*

Windi Chan Morsella  
24060122140001

---

## ABSTRAK

Bagian ini adalah abstrak yang digunakan sebagai sarana untuk menyampaikan benang merah dari isi naskah tugas akhir. Diharapkan dengan membaca abstrak ini, pembaca dapat mengerti secara umum makna apa yang terkandung dalam naskah tugas akhir yang disampaikan oleh penulis. Abstrak bukan hanya menyajikan simpulan, melainkan suatu bentuk ringkas lain dari naskah tugas akhir yang disajikan dalam sebuah paragraf. Ditulis **satu spasi**, **tanpa adanya indentasi di baris pertama**, **maksimal sebanyak 300 kata**. Pada umumnya, bagian abstrak ini setidaknya memiliki 4 (empat) kandungan, yaitu:
1. **WHY** (menjelaskan tentang urgensi atau latar belakang penulisan)
2. **WHAT** (menjelaskan hal apa yang dihasilkan)
3. **HOW** (menjelaskan tentang bagaimana proses implementasinya)
4. **CONCLUSION** (menjelaskan kesimpulan yang didapat)

Kata kunci : Data Mining, Naïve Bayes, loyalitas, entropi

---

## ABSTRACT

Bagian ini adalah abstrak yang diterjemahkan ke dalam bahasa Inggris. Bagian ini **tidak ditulis miring** meskipun menggunakan bahasa Inggris. Kaidah penulisannya sama persis seperti abstrak dalam bahasa Indonesia. Gunakan tata bahasa Inggris yang mudah dimengerti. Jangan mengartikan kalimat bahasa Indonesia ke dalam bahasa Inggris berdasarkan kata per kata (yang mungkin terjadi saat dilakukan transliterasi menggunakan mesin penterjemah), karena Anda akan mengalami kesulitan dalam mencari padanan kata yang cocok. Terjemahkanlah abstrak ke dalam bahasa Inggris secara maknawi dengan menggunakan kosa kata yang mudah. Hal ini dapat memudahkan Anda dalam membuat kalimat dalam bahasa Inggris yang dapat dimengerti pembaca. Kendatipun demikian, Anda tidak dilarang menggunakan alat bantu seperti mesin penterjemah, kamus, dan sebagainya.

Keywords : Data Mining, Naïve Bayes, loyality, entropy

---

## DAFTAR ISI

```text
HALAMAN PERNYATAAN KEASLIAN SKRIPSI                                     ii
HALAMAN PENGESAHAN                                                      iii
KATA PENGANTAR                                                          iv
HALAMAN PERNYATAAN PERSETUJUAN PUBLIKASI SKRIPSI                        v
ABSTRAK                                                                 vi
ABSTRACT                                                                vii
DAFTAR ISI                                                              viii
BAB I   PENDAHULUAN                                                     1
1.1.    Sub Bab 1.1                                                     3
1.1.1.  Sub Sub Bab 1.1.1. Ini contoh judul yang melewati satu baris
        sehingga membuat nomor halaman pada daftar isi harus turun
        ke bawah                                                        5
1.1.2.  Sub Sub Bab 1.1.2                                               7
1.2.    Sub Bab 1.2                                                     9
1.3.    Sub Bab 1.3                                                     11
1.3.1.  Sub Sub Bab 1.3.1                                               13
1.3.1.1. Sub Sub Sub Bab 1.3.1.1                                        15
1.3.1.2. Sub Sub Sub Bab 1.3.1.2.                                       17
1.3.2.  Sub Sub Bab 1.3.2                                               19
BAB II  TINJAUAN PUSTAKA                                                23
BAB III METODOLOGI PENELITIAN                                           30
BAB IV  HASIL DAN PEMBAHASAN                                            50
BAB V   PENUTUP                                                         55
DAFTAR PUSTAKA                                                          56
LAMPIRAN 1. Surat Ijin Pengambilan Data                                 57
LAMPIRAN 2. Tabel Pengujian Aplikasi                                    59
```

> **Petunjuk DAFTAR ISI (hapus tabel merah ini pada naskah final):**
> - Halaman ini harus dibuat secara otomatis menggunakan fasilitas *References* (atau sejenisnya) dalam aplikasi pengolah kata, melalui proses memasukkan *Table of Contents* (atau sejenisnya). Diijinkan editing secara manual agar sesuai dengan format di atas.

---

## DAFTAR TABEL

```text
Tabel 1.1. Perbandingan Nilai Koefesien x dan y pada Grafik Pengamatan        2
Tabel 1.2. Daftar Harga Komponen Komputer di Bhineka.com                      17
Tabel 2.1. Nama-nama Petugas yang Bekerja di PT. Pos Indonesia                20
Tabel 4.1. Daftar Perangkat Keras yang Dibutuhkan                             30
```

> **Petunjuk DAFTAR TABEL / DAFTAR GAMBAR (hapus tabel merah ini pada naskah final):**
> - Halaman ini harus dibuat secara otomatis menggunakan fasilitas *References* (atau sejenisnya) dalam aplikasi pengolah kata, melalui proses *Insert Table of Figures* (atau sejenisnya). Diijinkan editing secara manual agar sesuai dengan format di atas.

---

## DAFTAR GAMBAR

```text
Gambar 1.1. Tampilan Splash Screen Aplikasi Sistem Informasi Kesehatan Sapi
            Wilayah Propinsi Jawa Tengah                                       1
Gambar 2.1. Tampilan Menu Utama Perangkat Lunak SIPENDA                       11
Gambar 2.2. Tampilan Menu Bantuan Perangkat Lunak SIPENDA                     21
Gambar 3.1. Grafik Pengamatan Penggunaan Internet                             27
```

---

## BAB I — PENDAHULUAN (Contoh Format & Kaidah Penulisan)

Teks pengantar bab digunakan untuk menjelaskan isi bab (ada sub bab apa saja isi dalam bab ini). Teks ini memiliki **spasi 1,5**, **tanpa before / after paragraph**. Jarak baris pertama dengan judul adalah **2 × 1,5 spasi**. Contoh:

> Bab pendahuluan ini membahas mengenai latar belakang masalah, rumusan masalah, tujuan dan manfaat, ruang lingkup, serta sistematika penulisan yang akan digunakan dalam dokumen skripsi ini.

### 1.1 Latar Belakang *(Space Before Paragraph: 12 pt, Space After Paragraph: 0 pt)*

Teks ini merupakan contoh isi paragraf utama dalam Sub Bab 1.1. Memiliki jarak *Space Before Paragraph: 12 pt, Space After Paragraph: 0 pt*, dan **hanya memiliki 1 (satu) pokok pikiran** atau ide utama paragraf.

Satu paragraf dapat berisi satu kalimat utama dan beberapa kalimat penjelas. Jangan memaksakan menulis semua hal dalam satu paragraf, bijaklah dalam memilah pokok pikiran.

#### 1.1.1 Pengertian Sistem *(Minimum 2 kata: Diterangkan - Menerangkan)*

Teks ini merupakan contoh isi paragraf dalam Sub Sub Bab 1.1.1. Format pada paragraf sama dengan paragraf Sub Bab 1.1 di atas.

##### 1.1.1.1 Contoh Sub Sub Sub Bab

Format pada paragraf sama dengan Sub Bab 1.1 atau Sub Sub Bab 1.1.1 di atas. **Sub Sub Sub Bab ini merupakan sub bab terdalam yang diperkenankan** dalam penulisan skripsi ini (**tidak diperbolehkan** ada Sub Sub Sub Sub Bab `1.1.1.1.1`). Jika membutuhkannya, gunakanlah pemerian (perincian).

##### 1.1.1.2 Paragraf Pemerian (Perincian)

Tiga jenis format pemerian yang diperbolehkan:

1. **Pemerian jenis 1 (poin singkat):**
   Macam-macam binatang ternak yang biasa dipelihara para petani di Indonesia sebagai berikut:
   1. Sapi
   2. Kambing

2. **Pemerian jenis 2 (poin panjang):**
   Macam-macam binatang ternak yang biasa dipelihara para petani di Indonesia sebagai berikut:
   1. Sapi, yang merupakan binatang ternak berkaki empat yang biasa dimanfaatkan susu, daging, maupun kulitnya.
   2. Kambing, yang merupakan binatang ternak berkaki empat yang biasa dimanfaatkan daging dan kulitnya, tetapi ada pula yang memanfaatkan susunya.

3. **Pemerian jenis 3 (poin memiliki paragraf di bawahnya):**
   Macam-macam binatang ternak yang biasa dipelihara para petani di Indonesia sebagai berikut:
   1. Sapi
      Sapi merupakan binatang ternak berkaki empat yang biasa dimanfaatkan susu, daging, maupun kulitnya. Dilihat dari asal negaranya, sapi memiliki jenis:
      a. Sapi India
      b. Sapi Australia
   2. Kambing
      Kambing merupakan binatang ternak berkaki empat yang biasa dimanfaatkan daging dan kulitnya, tetapi ada pula yang memanfaatkan susunya.

> **Petunjuk PARAGRAF PEMERIAN (PERINCIAN) (hapus tabel merah ini pada naskah final):**
> - **Tidak diperbolehkan menggunakan simbol (bullets)** pada pemerian, wajib menggunakan **nomor (1, 2, 3, dst)** atau **huruf (a, b, c, dst)**.
> - Pemerian (perincian) hanya memiliki tiga jenis pemformatan seperti di atas. Jika membutuhkan penjelasan panjang (lebih dari satu paragraf tiap poinnya), gunakanlah Sub Bab.
> - Kepala pemerian (kalimat awal pemerian) wajib ada dan ditulis sebagai awal paragraf. Pastikan teks kepala pemerian ini tidak terpisah dengan isi pemeriannya.

##### 1.1.1.3 Penampilan Tabel, Gambar, Flowchart, Bagan, atau Komponen Lain

Setiap tabel, gambar, flowchart, bagan, atau komponen lain **harus disitasi oleh paragraf** (terdapat penjelasan yang menyebut keberadaannya). Misal, macam-macam binatang ternak ditunjukkan pada Tabel 5.1. Contoh binatang ternak sapi ditunjukkan pada Gambar 5.10.

**Tabel 5.1 Macam-macam Binatang Ternak**

| No | Binatang Ternak | Penjelasan |
|---|---|---|
| 1 | Sapi | Sapi merupakan binatang ternak berkaki empat yang biasa dimanfaatkan susu, daging, maupun kulitnya. |
| 2 | Kambing | Kambing merupakan binatang ternak berkaki empat yang biasa dimanfaatkan daging dan kulitnya. Tetapi ada pula yang memanfaatkan susunya. |
| 3 | Ayam | Ayam merupakan binatang ternak berkaki dua yang biasa dimanfaatkan daging dan bulunya. |

> **Petunjuk TABEL (hapus tabel merah ini pada naskah final):**
> - Isi tabel **satu spasi**, lebar kolom dan alignment-nya disesuaikan agar rapi dan estetis.
> - Untuk tabel dengan teks header 1 baris: **tinggi header 1,0 cm** dan **warna shading abu-abu 25%**. Jika teks header lebih dari 1 baris, tinggi header dapat disesuaikan.
> - Jika tabel bersambung ke halaman setelahnya, header tabel harus ditampilkan ulang (*Repeat Header Rows*).
> - Jika tabel memenuhi lebih dari 3 halaman, sebaiknya diletakkan dalam lampiran.
> - Disarankan setiap tabel memiliki kolom **No** pada kolom paling kiri.
> - Garis tabel terluar tidak diperkenankan melewati marjin. Jika perlu, gunakan format *landscape* hanya untuk halaman yang memuat tabel tersebut.
> - Diperbolehkan mengurangi ukuran font teks hingga **10 pt** dalam tabel asalkan masih jelas terbaca.
> - Nomor urut pada tabel diurutkan mulai dari **no. 1** sejak muncul pertama kali dalam bab tersebut (berlaku juga untuk Gambar, Persamaan, Source Code, dan sejenisnya).

Contoh sitasi gambar: Gambar hewan ternak sapi yang memiliki lonceng di lehernya dapat ditunjukkan pada Gambar 5.10.

`[Contoh Gambar 5.10 Contoh Hewan Ternak Sapi]`

> **Petunjuk GAMBAR atau LAINNYA (hapus tabel merah ini pada naskah final):**
> - Gambar tidak diberi garis tepi.
> - Tidak boleh melewati batas marjin dan memiliki ukuran yang terlihat baik secara normal.
> - Jika di dalam gambar terdapat teks, ukuran teks tersebut harus **setara 12 pt**.
> - Penggunaan flowchart harus menggunakan kaidah simbol flowchart secara umum (*rectangle, diamond, arrow, etc*).

##### 1.1.1.4 Penampilan Persamaan atau Rumus

Perhitungan mendapatkan akar persamaan kuadrat dapat ditunjukkan pada Persamaan 3.1:

`x1,2 = (-b ± √(b² - 4ac)) / (2a)` `(3.1)`

Keterangan:
- `x1,2` : Akar persamaan yang dicari
- `a` : Koefisien polinomial derajat 2
- `b` : Koefisien polinomial derajat 1
- `c` : Koefisien polinomial derajat 0

> **Petunjuk PERSAMAAN atau RUMUS (hapus tabel merah ini pada naskah final):**
> - Persamaan ditulis **rata kiri** (bukan *center*).
> - Semua simbol yang ada dalam persamaan harus dijelaskan pada bagian keterangan.

##### 1.1.1.5 Penampilan Source Code

Kode sumber (*source code*) ditampilkan dalam bentuk **tabel 2 baris 1 kolom** dengan garis yang tidak melewati batas margin. Fontasi yang digunakan adalah **Courier New 10 pt**. **Tidak perlu** diberi Caption dan Daftar Source Code di bagian depan.

Misalnya, implementasi kode untuk menyelesaikan sistem persamaan non linier menggunakan metode Iterasi Titik-Tetap ditunjukkan pada Source Code 4.1:

| Source Code 4.1: Penyelesaian sistem persamaan non linear menggunakan metode Iterasi Titik-Tetap |
|---|
| `err = 100`<br>`iter = 0`<br>`eps = 0.00000001`<br>`while (err > eps) :`<br>`    x.append(f1(x[iter],y[iter]))`<br>`    y.append(f2(x[iter+1],y[iter]))`<br>`    print("%3d %12.8f %12.8f %12.8f" % (iter, x[iter], y[iter], err))`<br>`    err = abs(x[iter+1]-x[iter])`<br>`    iter += 1`<br>`print("Pendekatan terbaik pada x = %12.8f dan y = %12.8f" % (x[iter], y[iter]))` |

---

## DAFTAR PUSTAKA

```text
Birgiawan, A., Damayanti, C., & Faradhiba, E. (2019). Perbandingan Kinerja Komputer Berprosesor Intel dan AMD Pada Pengolahan Data Statistik. Jurnal Masyarakat Informatika, 26-28.
Saklitnov, S. (2021, January 1). Belajar Mengetik Cepat Sebelas Jari. Diambil kembali dari Tutorial Komputer Mudah: www.tutorialkomputermudah.com
Suharno, B. (2009). Mengapa Kita Tidak Memilih Menjadi Penulis yang Baik. Bangka Belitung: ABC Press.
Tyson, M., & Holyfields, E. (1999). Pedoman Cara Bertinju yang Baik Bagi Pemula. Bandung: Penerbit Gudang Ilmu.
```

> **Petunjuk DAFTAR PUSTAKA (hapus tabel merah ini pada naskah final):**
> - Halaman ini harus dibuat secara otomatis menggunakan fasilitas *References* (atau sejenisnya) dalam aplikasi pengolah kata, melalui sub menu *Citations & Bibliography* (atau sejenisnya).
> - Style referensi yang digunakan: **APA Seventh Edition** (atau yang setara).
> - Jika diperlukan, dipersilakan edit secara manual agar tampilannya sesuai format di atas.

---

## LAMPIRAN

### LAMPIRAN 1. Surat Ijin Pengambilan Data

```text
DEPARTEMEN PENDIDIKAN NASIONAL
FAKULTAS EKONOMIKA DAN BISNIS
UNIVERSITAS DIPONEGORO
Jl. Prof Soedarto, SH Tembalang Semarang
______________________________________________________________________
No   :
Lamp :
Hal  :
Dengan hormat,
dan seterusnya...
```

### LAMPIRAN 2. Tabel Pengujian Aplikasi
