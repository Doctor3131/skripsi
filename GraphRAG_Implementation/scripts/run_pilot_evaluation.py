"""Validasi katalog pilot atau jalankan evaluasi dengan model yang disetujui PI."""

from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
from datetime import UTC, datetime
from pathlib import Path

from fsm_graphrag.config import load_settings
from fsm_graphrag.graphrag_pipeline import TEXT_TO_CYPHER_PROMPT, GraphRAGService
from fsm_graphrag.text_to_cypher import (
    APPROVED_MODELS,
    PipelineError,
    QuestionRequest,
    trace_to_dict,
)

ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / "../data/evaluation/pilot_ground_truth.csv"
PROMPTS = (TEXT_TO_CYPHER_PROMPT, "neo4j_grounded_answer_v1.md")


def _read_catalog(content: bytes) -> dict[str, dict[str, str]]:
    cases = {}
    columns = (
        "id_kasus",
        "kategori",
        "sop_id",
        "model_id",
        "pertanyaan",
        "dapat_dijawab",
        "jawaban_acuan_atau_alasan_abstain",
        "bpmn_id_bukti",
        "status_review",
    )
    reader = csv.DictReader(io.StringIO(content.decode("utf-8-sig"), newline=""))
    if not set(columns).issubset(reader.fieldnames or ()):
        raise ValueError("Kolom katalog pilot tidak lengkap.")
    for case in reader:
        if any(not case[key] or not case[key].strip() for key in columns):
            raise ValueError(f"Isian wajib kosong pada baris {reader.line_num}.")
        case_id = case["id_kasus"]
        if case_id in cases:
            raise ValueError(f"ID kasus ganda: {case_id}.")
        if APPROVED_MODELS.get(case["sop_id"]) != case["model_id"]:
            raise ValueError(f"SOP atau model BPMN tidak cocok pada {case_id}.")
        if case["dapat_dijawab"] not in {"ya", "tidak"}:
            raise ValueError(f"Nilai dapat_dijawab tidak valid pada {case_id}.")
        cases[case_id] = case
    if not cases:
        raise ValueError("Katalog pilot kosong.")
    return cases


def _run_case(service: GraphRAGService, case: dict[str, str], run_id: str) -> dict:
    case_id = case["id_kasus"]
    request = QuestionRequest(
        question=case["pertanyaan"],
        sop_id=case["sop_id"],
        model_id=case["model_id"],
    )
    result = {"kasus": case, "status_review_jawaban": "PENDING_REVIEW"}
    try:
        response = service.answer(request, request_id=f"{run_id}-{case_id}")
    except PipelineError as exc:
        return {
            **result,
            "status": "GAGAL_PIPELINE",
            "kategori_error": exc.category,
            "trace": exc.trace,
        }
    return {
        **result,
        "status": "JAWABAN_TERSEDIA",
        "jawaban": response.answer,
        "evidence": [{"id": item.evidence_id, "data": item.data} for item in response.evidence],
        "abstain_sesuai_acuan": response.abstain == (case["dapat_dijawab"] == "tidak"),
        "trace": trace_to_dict(response),
    }


def _write_json(path: Path, data: dict) -> None:
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--jalankan",
        action="store_true",
        help="Panggil model yang dikonfigurasi. Tanpa opsi ini hanya validasi katalog.",
    )
    parser.add_argument("--kasus", action="append", help="Pilih ID kasus. Dapat diulang.")
    args = parser.parse_args()
    content = CATALOG.read_bytes()
    try:
        cases = _read_catalog(content)
    except ValueError as exc:
        parser.error(str(exc))
    case_ids = list(dict.fromkeys(args.kasus)) if args.kasus else list(cases)
    if unknown := set(case_ids) - cases.keys():
        parser.error(f"ID kasus tidak ditemukan: {', '.join(sorted(unknown))}.")
    selected = [cases[case_id] for case_id in case_ids]
    if not args.jalankan:
        print(f"Katalog valid: {len(cases)} kasus, {len(selected)} dipilih. LLM tidak dipanggil.")
        return 0

    if any(case["status_review"] != "APPROVED" for case in selected):
        parser.error("Kasus yang dipilih harus berstatus APPROVED.")
    settings = load_settings()
    if not (settings.llm_api_key and settings.llm_base_url and settings.llm_model):
        parser.error("Isi LLM_API_KEY, LLM_BASE_URL, dan LLM_MODEL di konfigurasi proyek.")

    run_id = datetime.now(UTC).strftime("pilot-%Y%m%dT%H%M%S%fZ")
    output = ROOT / "results/m5/runs" / run_id
    service = GraphRAGService.from_settings(settings=settings)
    failures = 0
    try:
        service.driver.verify_connectivity()
        output.mkdir(parents=True)
        _write_json(
            output / "konfigurasi.json",
            {
                "run_id": run_id,
                "kasus": case_ids,
                "katalog_sha256": hashlib.sha256(content).hexdigest(),
                "model_llm": settings.llm_model,
                "temperature": settings.llm_temperature,
                "prompt_sha256": {
                    name: hashlib.sha256((service.prompt_dir / name).read_bytes()).hexdigest()
                    for name in PROMPTS
                },
            },
        )
        with (output / "hasil.jsonl").open("x", encoding="utf-8", buffering=1) as report:
            for case in selected:
                result = _run_case(service, case, run_id)
                failures += result["status"] == "GAGAL_PIPELINE"
                report.write(json.dumps(result, ensure_ascii=False) + "\n")
                print(case["id_kasus"], result["status"], flush=True)
    finally:
        service.close()
    print(f"Hasil tersimpan di {output}. Kasus gagal: {failures}/{len(selected)}.")
    return int(failures > 0)


if __name__ == "__main__":
    raise SystemExit(main())
