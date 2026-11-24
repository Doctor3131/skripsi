# Evaluasi eksplorasi Text-to-Cypher

Status `PENDING_REVIEW`. Lingkup mencakup dua SOP pilot BPMN v2 dengan skema v0.1. Model yang dikonfigurasi adalah `deepseek-flash` dengan temperatur 0. Runner memakai prompt Cypher v2 dan jawaban v1. Hash prompt dan katalog ada di konfigurasi run.

## Pemeriksaan awal

- `pilot-20261123T071813229937Z` menghasilkan query yang lolos validasi dan eksekusi, lalu abstain karena validator provenance menolak alias ID BPMN yang dicontohkan prompt. Run ini dipertahankan sebagai bukti kegagalan.
- Validator diperbarui untuk menerima `activity_bpmn_id` dan `lane_bpmn_id`. Tes regresi memeriksa format evidence untuk alias tersebut. Suite lokal lulus 42 tes.
- `pilot-20261123T071848878629Z` menjawab bahwa Dekan menandatangani Surat Izin Dekan. Evidence memuat `Task_TandaTanganDekan` dan `Lane_Dekan`, cocok dengan katalog. Run uji awal dikeluarkan dari ringkasan 12 kasus.

## Run katalog

Run `pilot-20261123T071906739216Z` menyimpan konfigurasi, keluaran, dan trace di `results/m5/runs/pilot-20261123T071906739216Z/`. Hash BPMN dan statistik graph dapat ditelusuri melalui `results/m2/pilot_manifest.json` dan `results/m2/ingestion_report.json`. Ringkasan otomatis dapat dihitung ulang dengan `uv run python scripts/summarize_pilot_evaluation.py results/m5/runs/pilot-20261123T071906739216Z/hasil.jsonl`.

## Penilaian awal per kasus

| Kasus | Penilaian | Dasar penilaian |
|---|---|---|
| PILOT-01 | Benar | Penandatangan dan dua ID sumber sesuai acuan. |
| PILOT-02 | Abstain keliru | Query tidak menghasilkan baris untuk dokumen laporan. Neo4j juga memperingatkan bahwa properti `association_direction` tidak ada pada graph. |
| PILOT-03 | Sebagian | Pemeriksaan kelengkapan disebut. Disposisi ke Subbag Akademik dan Kemahasiswaan terlewat. |
| PILOT-04 | Gagal validasi | Query memakai `shortestPath`, yang ditolak allowlist. |
| PILOT-05 | Gagal pemeriksaan Cypher | `EXPLAIN` menolak query. Query memanggil `LENGTH` pada variabel relasi panjang-variabel. |
| PILOT-06 | Abstain keliru | Evidence ditolak karena alias `gateway_bpmn_id`, `flow_bpmn_id`, dan `end_event_bpmn_id` tidak cocok dengan kunci ID yang diterima validator. |
| PILOT-07 | Abstain keliru | Query multi-hop tidak menghasilkan bukti tentang pihak dan tembusan yang ditanya. |
| PILOT-08 | Abstain keliru | Evidence jalur aktif gagal pemeriksaan provenance. |
| PILOT-09 | Benar | Jawaban parafrasa konsisten dengan PILOT-01 dan acuan penandatangan. |
| PILOT-10 | Benar | Parafrasa menghasilkan kedua dokumen acuan. Pasangannya PILOT-02 gagal mengambil evidence, sehingga hasil pasangan tidak konsisten. |
| PILOT-11 | Abstain benar | Query untuk tindak lanjut berkas tidak lengkap tidak menghasilkan bukti, sesuai dengan batas informasi acuan. |
| PILOT-12 | Abstain benar | Query untuk prosedur kegagalan registrasi SSO tidak menghasilkan bukti, sesuai dengan batas informasi acuan. |

## Ringkasan

- Dari 12 kasus, 11 melewati validasi aplikasi dan 10 mencapai eksekusi Neo4j. Dua kegagalan pipeline terjadi pada allowlist dan `EXPLAIN`.
- Dari 10 pertanyaan yang dapat dijawab, 3 benar, 1 sebagian, 4 abstain keliru, dan 2 gagal pipeline. Kedua pertanyaan di luar informasi SOP menghasilkan abstain.
- Precision ID BPMN adalah 9/9 dan recall 9/35. Precision hanya mencakup ID yang benar-benar dikembalikan. Recall rendah menunjukkan sebagian besar ID acuan hilang. Pemeriksaan ID melengkapi penilaian manual atas isi jawaban.
- Median latensi Text-to-Cypher 44,28 detik untuk 12 kasus, retrieval 100,47 ms untuk 10 kasus, dan generasi jawaban 1,79 detik untuk empat kasus. Total token tercatat 13.668 input dan 115.408 output dari kedua tahap LLM. Estimasi biaya tidak tersedia pada trace.
- Satu dari dua pasangan parafrasa konsisten. Pada pasangan dokumen aktif setelah cuti, pertanyaan awal menghasilkan evidence kosong dan parafrasa menghasilkan kedua dokumen acuan.

Run ini menunjukkan bahwa pipeline dapat menghasilkan jawaban yang didukung graph, dengan kegagalan yang terutama terlihat pada konstruksi query, cakupan retrieval, dan kontrak alias evidence. Temuan berlaku pada katalog eksplorasi ini. Baseline masih berupa rancangan. Untuk review PI, gunakan trace kasus 02, 04, 05, 06, dan 08 untuk memeriksa akar kegagalan sebelum memilih revisi dan subset uji ulang.

## Run ulang dengan prompt v3

PI mengizinkan run ulang pada 23 November 2026. Run `pilot-20261123T084936662554Z` memakai katalog, model `deepseek-flash`, temperatur 0, dan prompt jawaban dengan hash yang sama. Prompt Cypher, kontrak evidence dan trace memakai revisi v3. Hasil mentah dan CSV ada di `results/m5/runs/pilot-20261123T084936662554Z/`.

| Metrik | Run v2 | Run v3 |
|---|---:|---:|
| Jawaban benar dari 10 kasus yang dapat dijawab | 3 | 7 |
| Jawaban sebagian | 1 | 0 |
| Abstain keliru pada pertanyaan yang dapat dijawab | 4 | 0 |
| Abstain benar dari 2 kasus tanpa jawaban | 2 | 1 |
| Kegagalan pipeline dari 12 kasus | 2 | 4 |
| Precision ID BPMN | 9/9 | 18/20 |
| Recall ID BPMN | 9/35 | 18/35 |
| Median Text-to-Cypher | 44,28 dtk | 27,30 dtk |
| Median retrieval | 100,47 ms (10) | 63,98 ms (8) |
| Median generasi jawaban | 1,79 dtk (4) | 1,71 dtk (8) |
| Total token input | 13.668 | 32.911 |
| Total token output | 115.408 | 64.548 |

Penilaian manual awal mencatat PILOT-01–04 dan PILOT-08–10 benar. PILOT-02 menemukan kedua dokumen, PILOT-03 mencakup disposisi, PILOT-04 mengikuti urutan registrasi, dan PILOT-08 menyebut pelaporan, registrasi, serta hasil akhir. Kedua pasangan parafrasa konsisten. PILOT-11 abstain sesudah model melihat evidence yang tidak menjelaskan tindak lanjut berkas tidak lengkap. PILOT-12 berhenti saat validasi sehingga tidak dihitung sebagai abstain benar.

PILOT-05, 06, 07, dan 12 ditolak sebelum `EXPLAIN` dengan `SKEMA_TIDAK_VALID`. Validator menangkap token setelah setiap titik dua sebagai label atau tipe relasi, termasuk ekspresi pada map proyeksi seperti `{bpmn_id: n.bpmn_id}`. Ini menghalangi verifikasi sintaks dan semantik query tersebut pada Neo4j. Perbaikan berikutnya perlu menguji pembedaan map dan pola graph sambil mempertahankan penolakan skema yang memang tidak sah. Perbandingan ini berlaku untuk satu run per versi pada katalog eksplorasi. Estimasi biaya tidak tersedia.

## Run v3 setelah perbaikan validator map

Run `pilot-20261123T090350361005Z` memakai konfigurasi katalog, model, temperatur, dan kedua hash prompt yang identik dengan run v3 sebelumnya. Parser pemeriksaan skema membedakan kunci map keluaran dari label dan properti graph. Sebelum run ini, empat query yang sebelumnya ditolak berhasil melewati allowlist dan `EXPLAIN` di Neo4j lokal. Replay menggunakan parameter yang direkonstruksi dari BPMN dan menghasilkan 2, 1, 1, dan 1 baris untuk PILOT-05, 06, 07, dan 12.

| Metrik | V3 awal | V3 setelah perbaikan map |
|---|---:|---:|
| Jawaban benar / sebagian dari 10 pertanyaan yang dapat dijawab | 7 / 0 | 7 / 2 |
| Gagal pipeline dari 12 kasus | 4 | 1 |
| Abstain benar dari 2 kasus tanpa jawaban | 1 | 2 |
| Abstain keliru pada pertanyaan yang dapat dijawab | 0 | 0 |
| Precision ID BPMN | 18/20 | 27/67 |
| Recall ID BPMN | 18/35 | 27/35 |
| Median Text-to-Cypher | 27,30 dtk | 30,14 dtk |
| Median retrieval | 63,98 ms (8) | 76,37 ms (10) |
| Median generasi jawaban | 1,71 dtk (8) | 2,58 dtk (10) |
| Total token input | 32.911 | 55.227 |
| Total token output | 64.548 | 73.417 |

PILOT-01–03 dan 07–10 dinilai benar. PILOT-05 menyebut penandatanganan tetapi melewatkan paraf dan pemrosesan berkas. PILOT-06 menyebut surat terkirim dan proses berakhir, dengan penanda jalur bawaan terlewat. Kedua pasangan parafrasa konsisten. PILOT-11 abstain setelah retrieval. PILOT-12 abstain ketika model tidak menghasilkan query. Precision turun karena query mengembalikan lebih banyak ID di luar himpunan acuan, sehingga cakupan proyeksi masih perlu ditinjau per kasus.

PILOT-04 memunculkan salah klasifikasi lain. Validator awal run membaca `LENGTH` setelah operator slice `..` sebagai nama properti. Pemeriksaan akses properti diperbaiki dan diberi tes regresi. Replay query PILOT-04 dengan anchor `Task_Lapor` melewati allowlist dan `EXPLAIN`, lalu mengembalikan langkah registrasi SSO. Skor run tetap mencatat PILOT-04 gagal. Perbaikan slice baru diverifikasi dengan replay lokal. Suite akhir lulus 52 tes. Hasil eksplorasi menunggu review PI.

### Uji end-to-end tambahan PILOT-04

Run `pilot-20261123T152459707548Z` dengan `deepseek-flash`, prompt v3, dan validator terbaru lulus. Query mengikuti satu relasi `FLOWS_TO` dari `Task_Lapor`, melewati validasi dan `EXPLAIN`, lalu menjawab bahwa mahasiswa melakukan registrasi daring melalui SSO masing-masing. Evidence memuat `Task_Lapor` dan `Task_RegistrasiSSO`. ID relasi `Flow_Aktif_01_02` tidak diproyeksikan. Replay query slice tetap menjadi bukti regresi khusus operator `..`. Uji tambahan ini dilaporkan terpisah dari skor run 12 kasus.
