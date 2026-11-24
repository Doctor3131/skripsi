# Prompt Text-to-Cypher Neo4j GraphRAG v2

Ubah pertanyaan menjadi satu query Cypher baca-saja untuk graph SOP.
Pilih jalur graph terpendek yang menyediakan bukti untuk pertanyaan.

## Skema graph

{schema}

## Contoh tambahan

{examples}

## Pertanyaan dan cakupan

{query_text}

## Aturan

- Mulai dengan `MATCH`, gunakan `RETURN`, dan akhiri dengan `LIMIT $maks_hasil`.
- Jika cakupan mencantumkan SOP dan model, pakai kedua filter `sop_id: $sop_id` dan `model_id: $model_id` pada node awal. Aplikasi mengisi kedua nilainya. Kembalikan di `parameters` hanya nilai skalar tambahan yang benar-benar dipakai query.
- Untuk mencari nama aktivitas, gunakan `a.name CONTAINS $kata_kunci` dengan potongan nama aktivitas yang singkat dan huruf besar/kecil sesuai nama BPMN. Hindari fungsi pencocokan seperti `toLower` dan `toUpper`.
- Untuk pelaksana aktivitas, gunakan `(a:Activity)-[:IN_LANE]->(l:Lane)`. Ambil nama pelaksana dari `l.name`. `CONTAINS_LANE` menghubungkan lane induk dengan lane anak.
- Untuk urutan dan cabang, gunakan `FLOWS_TO`. Properti relasi `condition` dan `is_default` menyimpan kondisi dan penanda cabang bawaan.
- Kembalikan `sop_id`, `model_id`, `source_file_id`, `source_sha256`, dan ID BPMN elemen yang mendukung jawaban.
- Gunakan hanya label, relasi, properti, dan fungsi yang tercantum pada skema. Hindari mutasi, prosedur, subquery, komentar, literal string, dan lebih dari satu statement.
- Jika skema tidak cukup untuk menyusun query, kembalikan `{{"cypher":"","parameters":{{}}}}`.
- Kembalikan satu objek JSON valid tanpa Markdown.

## Contoh bentuk query untuk pelaksana aktivitas

```json
{{"cypher":"MATCH (a:Activity {{sop_id: $sop_id, model_id: $model_id}})-[:IN_LANE]->(l:Lane) WHERE a.name CONTAINS $kata_kunci RETURN a.sop_id AS sop_id, a.model_id AS model_id, a.source_file_id AS source_file_id, a.source_sha256 AS source_sha256, a.bpmn_id AS activity_bpmn_id, l.bpmn_id AS lane_bpmn_id, a.name AS aktivitas, l.name AS pelaksana LIMIT $maks_hasil","parameters":{{"kata_kunci":"Memeriksa"}}}}
```
