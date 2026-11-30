# Direktori Skripsi GraphRAG

> [!note]
> Direktori ini menjadi ruang kerja penyusunan proposal dan naskah skripsi **Process-Aware GraphRAG** untuk SOP FSM Undip. Draf proposal Bab I–III dapat berjalan paralel dengan engineering; Bab IV–V menunggu hasil eksperimen yang disetujui PI.

## Struktur

```text
GraphRAG_skripsi/
├── AGENTS_SKRIPSI.md        # Indeks utama & panduan penulisan
├── writing_task_tracker.md  # Tracker progres penulisan per bab, tabel, dan gambar
├── ARCHITECTURE.md          # Batas tanggung jawab workspace penulisan vs engineering
├── README.md                # Ringkasan struktur & alur kerja
├── docs/                    # Dokumen riset literatur aktif
│   ├── literature_landscape.md
│   ├── literature_improvement_options.md
│   ├── reading_questions.md
│   └── master_checklist/    # Panduan umum warisan master checklist (00_–09_)
├── templates/               # Format resmi UNDIP & 5 prompt penulisan Bab I–V
├── drafts/                  # Outline & draf aktif per bab (bab-i/ s.d. bab-v/)
├── approved/                # Naskah/bagian yang sudah disetujui PI/pembimbing
├── decisions/               # Keputusan penulisan skripsi (writing_decisions.md)
├── figures/                 # Catatan visual Markdown/Mermaid & gambar final
├── evidence/                # Indeks dan bukti terverifikasi untuk penulisan
├── results/                 # Tabel, log, dan ringkasan hasil terverifikasi
└── references/              # Matriks literatur, verifikasi Scopus, dan reading cards
```

## Alur penggunaan

1. Periksa keputusan penulisan di [writing_decisions.md](decisions/writing_decisions.md) dan outline terkunci di [outline_proposal_bab_i_iii.md](drafts/outline_proposal_bab_i_iii.md).
2. Siapkan artefak input dari `references/`, `figures/`, `evidence/`, atau `../GraphRAG_Implementation/docs/`.
3. Gunakan prompt sesuai bab di [prompts_penulisan_bab.md](templates/prompts_penulisan_bab.md) dan simpan hasil di `drafts/bab-X/`.
4. Setelah review PI/pembimbing, simpan versi yang disetujui di `approved/bab-X/`.

Folder kosong dipertahankan dengan `.gitkeep`. Sumber data bersama berada di `../data/`; catatan engineering berada di `../GraphRAG_Implementation/`.
