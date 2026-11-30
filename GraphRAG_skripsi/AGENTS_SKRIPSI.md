---
title: Checklist Penyusunan Skripsi — Research to Writing
type: research-workflow
status: active
created: 2026-11-15
tags:
  - skripsi
  - penelitian
  - checklist
  - obsidian
  - agentic-writing
aliases:
  - Thesis Master Checklist
---

# Checklist Penyusunan Skripsi — dari Riset sampai Naskah Final

Instruksi dan workflow penulisan ini berada di `GraphRAG_skripsi/AGENTS_SKRIPSI.md`.
Workflow penelitian bersama ada di root `../AGENTS.md`; data sumber bersama ada di `../data/`.

> [!abstract] Tujuan vault note ini
> Ini adalah **checklist eksekusi**, bukan hanya daftar isi. Setiap tugas mempunyai **apa yang dilakukan → bagaimana melakukannya → bukti/output → cara menyerahkannya kepada agent penulis → kondisi selesai**. Struktur Bab I–V mengikuti contoh skripsi *Perbandingan Kinerja Framework RASA dan RAG pada Chatbot Layanan Kemahasiswaan*; **metode RAG/RASA bukan metode wajib skripsimu**. Contoh penerapan khusus ASAG diberi tanda `ASAG`.

> [!important] Pembagian tanggung jawab
> **Peneliti (kamu)** menetapkan masalah, desain, sumber data, aturan eksperimen, memverifikasi hasil, dan menyetujui klaim. **Agent coding/analisis** membantu mengimplementasikan pipeline serta menghasilkan artefak yang bisa diaudit. **Agent penulis** mengubah artefak yang telah disetujui menjadi narasi akademik, bukan membuat fakta, angka, pustaka, atau keputusan penelitian baru.

## Fungsi AGENTS_SKRIPSI.md

File ini menjadi indeks dan katalog referensi untuk panduan rinci di folder `docs/`. Gunakan dokumen sesuai topik; perubahan isi checklist dilakukan pada dokumen topiknya, lalu tautan dan statusnya dirawat di indeks ini.

| Dokumen | Isi |
|---|---|
| [`writing_task_tracker.md`](writing_task_tracker.md) | Tracker progres penulisan per bab, tabel/visual, dan status sumber aktif |
| [`docs/literature_landscape.md`](docs/literature_landscape.md) | Peta literatur M1 (ringkasan desain & hipotesis awal) |
| [`docs/literature_improvement_options.md`](docs/literature_improvement_options.md) | Ekstraksi 12 paper + 3 buku & rancangan pengembangan |
| [`docs/reading_questions.md`](docs/reading_questions.md) | Pertanyaan review PI untuk literatur M1 |
| [`docs/master_checklist/`](docs/master_checklist/) | Panduan master checklist (`00_` s.d. `09_`) sebagai rujukan umum |
| [`decisions/writing_decisions.md`](decisions/writing_decisions.md) | Keputusan arah penelitian, struktur Bab I–III, dan aturan visual |
| [`drafts/outline_proposal_bab_i_iii.md`](drafts/outline_proposal_bab_i_iii.md) | Outline terkunci Bab I–III beserta *mapping* tabel dan gambar |
| [`figures/README_catatan_visual.md`](figures/README_catatan_visual.md) | Daftar tabel dan diagram/flowchart yang direncanakan |
| [`templates/prompts_penulisan_bab.md`](templates/prompts_penulisan_bab.md) | **5 prompt penulisan Bab I–V** (disesuaikan format UNDIP V. 2024.10) |
| [`templates/template_skripsi_informatika_undip.md`](templates/template_skripsi_informatika_undip.md) | Ringkasan format resmi template UNDIP (margin, font, struktur, tabel, gambar) |
| [`templates/02. Template dan Format Penulisan Skripsi V. 2024.10.docx`](<templates/02. Template dan Format Penulisan Skripsi V. 2024.10.docx>) | File template resmi dari Departemen Informatika FSM UNDIP |

## Aturan penggunaan

- `AGENTS_SKRIPSI.md` berfungsi sebagai daftar isi dan rujukan pusat; detail checklist dan template berada di dokumen-dokumen `docs/` di atas.
- Ikuti gerbang persetujuan peneliti. Jangan menandai keputusan, bukti, atau draf sebagai disetujui hanya karena sudah ditulis.
- Instruksi riset lintas-workspace ada di root [`AGENTS.md`](../AGENTS.md); instruksi engineering ada di [`../GraphRAG_Implementation/AGENTS_IMPLEMENT.md`](../GraphRAG_Implementation/AGENTS_IMPLEMENT.md).
- Penyusunan proposal Bab I–III boleh berjalan paralel dengan implementasi. Bab I–II hanya menggunakan masalah dan pustaka yang dapat ditelusuri; Bab III boleh menjelaskan rancangan yang direncanakan. Tandai pilihan yang belum diputuskan PI sebagai sementara, dan perbarui metode agar sesuai implementasi aktual.
- Bab IV–V, abstrak final, kesimpulan, serta klaim hasil tidak boleh disusun sebagai temuan final sebelum eksperimen selesai, evidence diperiksa, dan PI menyetujui hasil.

## Panduan prompt penulisan

Gunakan [`templates/prompts_penulisan_bab.md`](templates/prompts_penulisan_bab.md) sebagai dasar penulisan tiap bab. Prompt telah disesuaikan dengan format resmi Template UNDIP V. 2024.10 dan mencakup:
- Instruksi paragraf pengantar bab (wajib di awal setiap bab)
- Struktur sub-bab yang sesuai konvensi UNDIP
- Ketentuan daftar/perincian (angka/huruf, bukan bullets)
- Ketentuan sitasi tabel dan gambar dalam paragraf
- Format sitasi (Nama, Tahun) sesuai APA Seventh Edition
- Placeholder `[ISI DATA PENELITIAN]` / `[MASUKKAN HASIL/DATA DI SINI]` untuk bagian yang belum tersedia

Alur penggunaan prompt: siapkan artefak input → jalankan prompt → verifikasi klaim → taruh di `drafts/bab-X/` → review PI → pindah ke `approved/bab-X/`.
