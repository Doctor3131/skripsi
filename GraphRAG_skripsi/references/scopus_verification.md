# Verifikasi Scopus — M1

Pemeriksaan publik pada 2026-11-24. Pencarian memakai DOI dan judul persis untuk menemukan halaman dokumen Scopus atau bukti bibliografi yang menyertakan EID dan DOI yang cocok. Halaman penerbit mengonfirmasi metadata dan, pada tiga jurnal, cakupan pada level venue. Sesi ini belum mendapatkan record artikel Scopus yang dapat dicocokkan untuk kelima studi yang dibaca. Tidak ada artikel yang ditetapkan `CONFIRMED_ARTICLE` atau `NOT_INDEXED`.

| ID | Kunci pencarian | Status | Bukti yang diperiksa |
|---|---|---|---|
| P-BPMN-LPG | 10.62036/ISD.2022.17 | NOT_VERIFIED | [Record prosiding AIS](https://aisel.aisnet.org/isd2014/proceedings2022/knowledge/2/) mengonfirmasi bibliografi. Record indeks artikel belum ditemukan. |
| P-BPLLM | 10.1007/s10844-024-00898-1 | VENUE_ONLY | [Springer, Journal information](https://link.springer.com/journal/10844#journal-information) mencantumkan Scopus. |
| P-T2C | 10.3390/fi16120438 | VENUE_ONLY | [MDPI, Indexing & Archiving](https://www.mdpi.com/journal/futureInternet/indexing) mencantumkan Scopus. [Repositori Regensburg](https://epub.uni-regensburg.de/59695/) mengonfirmasi identitas artikel. |
| P-GRAPHRAG | arXiv:2404.16130v2 | NOT_VERIFIED | [arXiv v2](https://arxiv.org/abs/2404.16130v2), cocok dengan tanggal revisi dan penulis di PDF lokal. |
| P-BPMN-QUALITY | 10.1007/s10270-024-01171-3 | VENUE_ONLY | [Springer, Journal information](https://link.springer.com/journal/10270#journal-information) mencantumkan Scopus. |

Tindak lanjut melalui akses Scopus institusi: cari DOI atau judul persis, cocokkan DOI, penulis, dan tahun dengan record publikasi, lalu catat tanggal, URL dokumen/EID dan ekspor metadata yang diizinkan. Ketiadaan hasil pencarian publik tetap berstatus `NOT_VERIFIED` atau `VENUE_ONLY` sesuai bukti.

Ketiga buku berstatus `N/A_BOOK`. Identitas penerbit dan ISBN tiap edisi tercatat di [matriks literatur](literature_matrix.csv).

## Pemeriksaan PDF tambahan · 2026-11-24

DOI dan tipe publikasi diperiksa dari halaman judul serta footer PDF IEEE. [Bibliometrics IEEE Access](https://ieeeaccess.ieee.org/about/bibliometrics/) mencantumkan Scopus pada level jurnal. DOI, record penerbit, dan bukti level jurnal belum memberikan EID yang cocok pada level artikel. Kedua DOI iSemantic mengidentifikasi paper prosiding tahun 2026; cakupan edisi dan record masing-masing masih perlu diperiksa.

| ID | DOI | Status |
|---|---|---|
| P-PROCEDURAL-BPMN | 10.1109/ACCESS.2025.3611811 | VENUE_ONLY |
| P-SOP-GENERATION | 10.1109/ACCESS.2026.3660770 | VENUE_ONLY |
| P-T2C-COMPLEX | 10.1109/ACCESS.2025.3567759 | VENUE_ONLY |
| P-T2C-DOMAIN | 10.1109/ACCESS.2026.3712468 | VENUE_ONLY |
| P-RAG-TECHDOC | 10.1109/ACCESS.2026.3668910 | VENUE_ONLY |
| P-SEMANTIC-GRAG | 10.1109/ISEMANTIC71495.2026.11742632 | NOT_VERIFIED |
| P-SEMANTIC-IR | 10.1109/ISEMANTIC71495.2026.11742798 | NOT_VERIFIED |

## Keputusan cakupan sumber naskah · 2026-11-30

Atas keputusan PI (tercatat di [writing_decisions.md](../decisions/writing_decisions.md)), penyusunan naskah skripsi **hanya menggunakan 8 *paper* berstatus `VENUE_ONLY`** (`P-BPLLM`, `P-T2C`, `P-BPMN-QUALITY`, `P-PROCEDURAL-BPMN`, `P-SOP-GENERATION`, `P-T2C-COMPLEX`, `P-T2C-DOMAIN`, `P-RAG-TECHDOC`) dan **3 buku referensi (`N/A_BOOK`)**. Keempat *paper* berstatus `NOT_VERIFIED` (`P-BPMN-LPG`, `P-GRAPHRAG`, `P-SEMANTIC-GRAG`, `P-SEMANTIC-IR`) serta OMG (2014) **dikecualikan dari rancangan dan naskah skripsi**, namun tetap dipertahankan pada inventaris M1 sebagai jejak audit.
