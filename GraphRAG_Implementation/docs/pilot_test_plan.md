# Rencana evaluasi pilot Text-to-Cypher

Status `PENDING_REVIEW` untuk M5-01 dan M5-03–M5-05. Katalog dan jawaban acuan M5-02 disetujui PI untuk eksplorasi.

## Tujuan dan cakupan

Uji apakah Cypher yang dihasilkan dapat mengambil bukti yang relevan dari dua BPMN pilot v2 dan apakah jawaban akhir akurat serta didukung bukti. Gunakan 12 kasus pada [katalog pilot](../../data/evaluation/pilot_ground_truth.csv). Tujuh kasus mencakup SOP cuti dan lima kasus mencakup SOP aktif setelah cuti. Ada dua kasus per kategori faktual, urutan proses, kondisi cabang, multi-hop, parafrasa, dan tidak terjawab. Pasangan parafrasa dilaporkan sebagai pasangan untuk pemeriksaan konsistensi.

## Prosedur

1. Gunakan BPMN v2 beku dan skema v0.1. Catat run ID, model, temperatur, hash katalog dan prompt dari runner. Rujuk manifest BPMN dan laporan ingest yang dipakai.
2. Setelah PI menyetujui penggunaan model dan protokol, jalankan `PILOT-01` sebagai uji awal. Periksa validasi Cypher, hasil retrieval, dan dukungan bukti untuk jawaban. Simpan run awal sebagai uji teknis. Jalankan katalog lengkap dengan konfigurasi yang sama jika uji awal lulus.
3. Nilai hasil per kasus dengan rubrik di bawah. Rekam tingkat penilaian, ID bukti yang cocok atau hilang, serta kategori kesalahan beserta alasannya.

## Metrik dan rubrik

| Lapisan | Pengukuran |
|---|---|
| Graph | Laporkan jumlah node, relasi, jalur dan kondisi yang cocok dengan proyeksi BPMN, masing-masing terhadap total yang diharapkan pada laporan ingest. |
| Cypher | Laporkan jumlah query yang lulus validasi aplikasi, lulus `EXPLAIN`, dan berhasil dieksekusi, masing-masing terhadap jumlah kasus yang dicoba. Catat tahap terakhir untuk kegagalan. Nilai relevansi logika query terhadap maksud pertanyaan. |
| Retrieval | Pada setiap kasus yang dapat dijawab, cocokkan ID BPMN unik dalam evidence dengan ID acuan. Precision adalah jumlah ID cocok dibagi jumlah ID yang dikembalikan. Recall adalah jumlah ID cocok dibagi jumlah ID acuan. Laporkan precision kosong sebagai N/A dan recall nol jika tidak ada evidence. Catat bukti alternatif yang mendukung agar PI dapat meninjau perbedaan dengan acuan. |
| Jawaban | Beri nilai **benar** bila seluruh unsur acuan dipenuhi, termasuk urutan atau kondisi yang relevan. Beri nilai **sebagian** bila unsur utama didukung tetapi ada detail wajib yang hilang. Beri nilai **salah** bila inti jawaban keliru atau bertentangan dengan evidence. Laporkan jumlah tiap nilai terhadap kasus yang dapat dijawab dan jumlah kegagalan pipeline secara terpisah dengan penyebut yang sama. |
| Dukungan bukti | Untuk jawaban substantif, catat apakah seluruh klaim proses didukung evidence yang dirujuk. Laporkan jumlah jawaban yang seluruh klaimnya didukung terhadap jumlah jawaban substantif. |
| Abstain | Laporkan abstain benar terhadap jumlah kasus tidak terjawab. Laporkan abstain keliru terhadap jumlah kasus dapat dijawab. |
| Operasional | Laporkan latensi retrieval dan generasi per kasus. Ringkas median, jumlah observasi, dan data yang hilang. Laporkan token dan biaya jika tersedia. |

Pisahkan ringkasan per SOP dan kategori. Untuk parafrasa, periksa apakah kedua jawaban menyampaikan fakta proses yang sama. Untuk kegagalan, catat tahap pertama yang didukung trace seperti model BPMN, ingest graph, pencocokan SOP, validasi atau eksekusi Cypher, logika query, bukti kurang, atau jawaban tanpa dukungan. PI meninjau penilaian beserta kasus ambigu.

## Rancangan baseline untuk review PI

Gunakan RAG berbasis teks dengan indeks yang dibangun dari ekspor BPMN v2 yang sama. Teks untuk tiap SOP memuat aktivitas dan aktornya, urutan, kondisi cabang, pilihan bawaan, dokumen, serta ID BPMN yang dapat dirujuk. Audit ekspor terhadap manifest dan proyeksi graph sebelum pengujian.

Gunakan pertanyaan, cakupan SOP, model generasi, temperatur, dan rubrik yang sama. Terapkan instruksi jawaban berbasis bukti dan abstain yang sama. Catat metode retrieval teks, unit chunk, jumlah bukti yang dikembalikan dan ukuran konteks yang benar-benar diterima model. Pilih parameter retrieval pada kasus pengembangan sebelum evaluasi komparatif. Gunakan ID BPMN untuk membandingkan bukti kedua sistem. Laporkan akurasi, dukungan bukti, abstain, latensi, dan token per SOP serta kategori. Katalog eksplorasi ini pernah dipakai untuk pengembangan pipeline sehingga hasilnya digunakan untuk diagnosis. Komparasi berikutnya memerlukan set uji terpisah yang disetujui PI.

## Reproduksi ringkasan

Jalankan `uv run python scripts/summarize_pilot_evaluation.py <hasil.jsonl>` untuk CSV per kasus, SOP, kategori dan total. Precision dan recall kelompok dihitung dengan menjumlahkan pembilang serta penyebut kasus yang dapat dijawab. Penilaian akurasi jawaban dan dukungan bukti dilakukan dengan rubrik manual.

## Pelaksanaan

Lihat [laporan pilot](pilot_evaluation_report.md) untuk run 12 kasus dan uji PILOT-04 terpisah. Rujukan model yang dipakai adalah manifest BPMN v2 beku di `results/m2/pilot_manifest.json`. Penilaian hasil dan rancangan baseline masih menunggu review PI.
