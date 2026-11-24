"""Ringkas hasil pilot per kasus, SOP, dan kategori ke CSV."""

import argparse
import csv
import json
import sys
from collections import defaultdict
from pathlib import Path
from statistics import median


def bpmn_ids(value):
    if isinstance(value, dict):
        for key, child in value.items():
            if key in {"bpmn_id", "bpmn_ids_terkait"} or key.endswith(("_bpmn_id", "_bpmn_ids")):
                if isinstance(child, str):
                    yield child
                elif isinstance(child, list):
                    yield from (item for item in child if isinstance(item, str))
            else:
                yield from bpmn_ids(child)
    elif isinstance(value, list):
        for child in value:
            yield from bpmn_ids(child)


def summarize(group_type, group_name, rows):
    answerable = [row for row in rows if row["kasus"]["dapat_dijawab"] == "ya"]
    retrieval = []
    for row in answerable:
        expected = set(row["kasus"]["bpmn_id_bukti"].split(";"))
        actual = set(bpmn_ids(row.get("evidence", [])))
        retrieval.append((len(expected & actual), len(actual), len(expected)))

    result = {
        "jenis_grup": group_type,
        "grup": group_name,
        "jumlah_kasus": len(rows),
        "gagal_pipeline": sum(row["status"] == "GAGAL_PIPELINE" for row in rows),
        "query_lolos_allowlist": sum(
            (row.get("trace") or {}).get("query_validation") == "LOLOS_ALLOWLIST_DAN_PARAMETER"
            for row in rows
        ),
        "query_dieksekusi": sum(
            (row.get("trace") or {}).get("query_execution")
            in {"BERHASIL", "BERHASIL_TANPA_EVIDENCE"}
            for row in rows
        ),
        "kasus_dapat_dijawab": len(answerable),
        "abstain_keliru": sum(row.get("abstain_sesuai_acuan") is False for row in answerable),
        "kasus_tidak_terjawab": len(rows) - len(answerable),
        "abstain_benar": sum(
            row.get("abstain_sesuai_acuan") is True
            for row in rows
            if row["kasus"]["dapat_dijawab"] == "tidak"
        ),
    }
    matches = sum(counts[0] for counts in retrieval)
    retrieved = sum(counts[1] for counts in retrieval)
    expected = sum(counts[2] for counts in retrieval)
    result["precision_id_bpmn"] = matches / retrieved if retrieved else None
    result["recall_id_bpmn"] = matches / expected if expected else None
    for stage in ("text_to_cypher", "retrieval", "jawaban"):
        durations = [
            timing[stage]
            for row in rows
            if stage in (timing := (row.get("trace") or {}).get("latensi_ms", {}))
        ]
        result[f"jumlah_latensi_{stage}"] = len(durations)
        result[f"median_ms_{stage}"] = median(durations) if durations else None
    for stage in ("text_to_cypher", "jawaban"):
        for direction in ("input", "output"):
            token_key = f"{stage}_{direction}"
            token_counts = [
                usage[token_key]
                for row in rows
                if token_key in (usage := (row.get("trace") or {}).get("token_usage", {}))
            ]
            result[f"observasi_token_{token_key}"] = len(token_counts)
            result[f"total_token_{token_key}"] = sum(token_counts) if token_counts else None
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("hasil", type=Path, help="Berkas hasil.jsonl dari runner pilot.")
    args = parser.parse_args()
    groups = defaultdict(list)
    for line in args.hasil.read_text(encoding="utf-8").splitlines():
        row = json.loads(line)
        groups["total", "semua"].append(row)
        for field in ("sop_id", "kategori", "id_kasus"):
            groups[field, row["kasus"][field]].append(row)
    if not groups:
        parser.error("Berkas hasil belum berisi kasus.")
    summaries = [summarize(*key, rows) for key, rows in groups.items()]
    writer = csv.DictWriter(sys.stdout, fieldnames=list(summaries[0]))
    writer.writeheader()
    writer.writerows(summaries)


if __name__ == "__main__":
    main()
