# Writing Task Tracker — Skripsi Process-Aware GraphRAG

> **Status aktif:** 2026-11-30 · Fase penulisan proposal (Bab I–III) paralel dengan eksplorasi engineering.  
> **Batas fase wajib:** Bab IV–V, abstrak final, kesimpulan, dan klaim hasil tetap `BLOCKED` hingga eksperimen final (`INT-05`/`INT-06`) selesai dan disetujui PI.

## 1. Fondasi & Tata Kelola Penulisan

| Kode | Tugas | Status | Bukti / Berkas |
|---|---|---|---|
| `W0-01` | Reorganisasi struktur folder `GraphRAG_skripsi/` | `DONE` | [README.md](README.md), [ARCHITECTURE.md](ARCHITECTURE.md) |
| `W0-02` | Ekstraksi spesifikasi format resmi Template UNDIP V. 2024.10 | `DONE` | [template_skripsi_informatika_undip.md](templates/template_skripsi_informatika_undip.md) |
| `W0-03` | Penyesuaian 5 prompt penulisan Bab I–V (tanpa batas jumlah kata) | `DONE` | [prompts_penulisan_bab.md](templates/prompts_penulisan_bab.md) |
| `W0-04` | Penguncian keputusan arah riset, 8 *paper* `VENUE_ONLY` + 3 buku, dan Opsi B | `DONE` | [writing_decisions.md](decisions/writing_decisions.md) |
| `W0-05` | Penguncian outline proposal Bab I–III | `DONE` | [outline_proposal_bab_i_iii.md](drafts/outline_proposal_bab_i_iii.md) |

## 2. Progres Naskah per Bab

| Bab | Status | Lokasi Draf | Catatan / Tindak Lanjut |
|---|---|---|---|
| **Bab I — Pendahuluan** | `PENDING_REVIEW` | [pendahuluan.md](drafts/bab-i/pendahuluan.md) | Draf lengkap (`1.1`–`1.6` + `Tabel 1.1`), selaras 8 *paper* + 3 buku + Opsi B; menunggu review PI untuk dipindah ke `approved/bab-i/` |
| **Bab II — Tinjauan Pustaka** | `PENDING_REVIEW` | [tinjauan_pustaka.md](drafts/bab-ii/tinjauan_pustaka.md) | Draf lengkap (`2.1`–`2.8` + `Tabel 2.1` + Mermaid `Gambar 2.1` & `2.2`), mencakup *provenance*, *multi-hop*, *precision/recall*, *faithfulness*, dan Opsi B; menunggu review PI |
| **Bab III — Metodologi Penelitian** | `TODO` | — | Siap disusun dari outline terkunci; bagian `3.4` & `3.5` diberi penanda `[RENCANA — mengacu INT-05/INT-06]` |
| **Bab IV — Hasil dan Pembahasan** | `BLOCKED` | — | Menunggu selesainya `INT-05`/`INT-06` dan persetujuan PI atas hasil |
| **Bab V — Penutup** | `BLOCKED` | — | Menunggu selesainya Bab IV dan persetujuan PI |
| **Bagian Awal & Daftar Pustaka** | `TODO` | — | Disusun mengikuti template UNDIP & format APA 7th setelah draf Bab I–III disetujui |

## 3. Progres Tabel & Visual Sementara (Markdown/Mermaid)

Rincian lengkap tersedia di [README_catatan_visual.md](figures/README_catatan_visual.md).

| Item | Bab | Status Saat Ini |
|---|---|---|
| `Tabel 1.1` | Bab I (`1.1`) | Draf Markdown tersedia di `drafts/bab-i/pendahuluan.md` |
| `Tabel 2.1` | Bab II (`2.1`) | Draf Markdown (8 studi primer) tersedia di `drafts/bab-ii/tinjauan_pustaka.md` |
| `Gambar 2.1`, `Gambar 2.2` | Bab II (`2.4`, `2.8`) | Draf Mermaid tersedia di `drafts/bab-ii/tinjauan_pustaka.md` (gambar final dibuat terpisah) |
| `Tabel 3.1`–`3.5`, `Gambar 3.1`–`3.4` | Bab III (`3.1`–`3.5`) | `TODO` — disiapkan saat penulisan Bab III |

## 4. Cakupan Sumber Pustaka Aktif

1. **8 *paper* berstatus `VENUE_ONLY`** (jurnal terindeks Scopus): Bernardi dkk. (2024), Garaccione dkk. (2024), Hornsteiner dkk. (2024), Li dkk. (2025), Mandilara dkk. (2025), Mallouhy dkk. (2026), Lehmacher dkk. (2026), Krainovskikh & Samigulin (2026).
2. **3 buku referensi (`N/A_BOOK`)**: Barrasa & Webber (2023), Bratanič & Hane (2025), Wei & Wu (2026).
3. **Dikecualikan dari naskah:** 4 *paper* berstatus `NOT_VERIFIED` (Uifălean dkk., 2022; Edge dkk., 2025; Achmad dkk., 2026; Sumardiyono dkk., 2026) serta OMG (2014).
