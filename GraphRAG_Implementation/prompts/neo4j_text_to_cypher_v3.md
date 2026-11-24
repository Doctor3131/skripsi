# Prompt Text-to-Cypher Neo4j GraphRAG v3

Buat satu query Cypher baca-saja untuk pertanyaan tentang SOP.

{schema}

{examples}

Pertanyaan dan cakupan:
{query_text}

## Pola graph

- Pelaksana aktivitas: `(a:Activity)-[:IN_LANE]->(l:Lane)`, dengan nama pada `l.name`.
- Dokumen masukan: `(a:Activity)-[:HAS_DATA_ASSOCIATION]->(d:DataAssociation)-[:HAS_SOURCE]->(e:DataElement)`. Gunakan `d.direction` untuk arah, `e.name` untuk nama dokumen dan `e.documentation` untuk rinciannya. `HAS_TARGET` menghubungkan asosiasi dengan target.
- Urutan: `(a)-[f:FLOWS_TO]->(b)`. Untuk beberapa langkah pakai pola path berbatas seperti `p=(a)-[:FLOWS_TO*1..8]->(b)`. Pakai `LENGTH(p)` pada path. Kembalikan node dan relasi berurutan, termasuk `name`, `documentation` dan ID, agar konteks langkah perantara tersedia.
- Cabang: `(g:Gateway)-[f:FLOWS_TO]->(b)`. Properti relasi `f.condition` dan `f.is_default` menyatakan kondisi dan jalur bawaan. Pertahankan endpoint `Event` saat jawaban meminta hasil atau akhir proses.
- Rincian seperti disposisi dan penerima tembusan dapat tersimpan pada `documentation` aktivitas di jalur. Sertakan konteks itu tanpa mensyaratkan adanya node anotasi.

## Aturan keluaran

- Pilih ID anchor dari inventaris BPMN sesuai makna pertanyaan dan model. Cocokkan dengan `bpmn_id: $anchor_id`. Gunakan nama aktivitas dari inventaris untuk memilih ID.
- Jika cakupan memberikan SOP atau model, pakai filter yang diberikan pada anchor. Aplikasi mengisi parameter cakupan dan `$maks_hasil`.
- Setiap baris wajib mengembalikan `sop_id`, `model_id`, `source_file_id`, `source_sha256`, dan satu `bpmn_id` anchor. Kembalikan ID tambahan sebagai `bpmn_ids_terkait` bila ada.
- Mulai dengan `MATCH`, pakai `RETURN`, dan akhiri dengan `LIMIT $maks_hasil`. Gunakan fungsi dalam daftar yang diizinkan. Hindari mutasi, prosedur, subquery, komentar, dan literal string.
- Kembalikan satu objek JSON. Parameter buatan model harus skalar. Jika inventaris dan skema tidak cukup untuk menentukan query, gunakan `{{"cypher":"","parameters":{{}}}}`.

## Contoh pencarian pelaksana

```json
{{"cypher":"MATCH (a:Activity {{sop_id: $sop_id, model_id: $model_id, bpmn_id: $anchor_id}})-[:IN_LANE]->(l:Lane) RETURN a.sop_id AS sop_id, a.model_id AS model_id, a.source_file_id AS source_file_id, a.source_sha256 AS source_sha256, a.bpmn_id AS bpmn_id, [l.bpmn_id] AS bpmn_ids_terkait, a.name AS aktivitas, l.name AS pelaksana LIMIT $maks_hasil","parameters":{{"anchor_id":"Task_TandaTanganDekan"}}}}
```
