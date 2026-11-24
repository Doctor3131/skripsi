"""Uji GraphRAG retriever lokal dengan Cypher tetap; tidak memanggil layanan LLM."""

from __future__ import annotations

import argparse
import json
from datetime import UTC, datetime
from pathlib import Path

from neo4j import GraphDatabase
from neo4j_graphrag.llm import OpenAILLM
from neo4j_graphrag.llm.types import LLMResponse

from fsm_graphrag.config import load_settings
from fsm_graphrag.graphrag_pipeline import (
    TEXT_TO_CYPHER_PROMPT,
    GuardedText2CypherRetriever,
    _graph_schema,
)
from fsm_graphrag.text_to_cypher import (
    APPROVED_MODELS,
    APPROVED_SOPS,
    PipelineTrace,
)

ROOT = Path(__file__).resolve().parents[1]
PROMPT = (ROOT / "prompts" / TEXT_TO_CYPHER_PROMPT).read_text(encoding="utf-8")
QUERY = (
    "MATCH (p:Process {sop_id: $sop_id, model_id: $model_id}) "
    "-[:HAS_ELEMENT]->(a:Activity) "
    "RETURN p.sop_id AS sop_id, p.model_id AS model_id, a.bpmn_id AS bpmn_id, "
    "a.name AS nama, a.source_file_id AS source_file_id, "
    "a.source_sha256 AS source_sha256 LIMIT $maks_hasil"
)


def _hitung_graph(tx, model: dict) -> dict[str, int]:
    params = {"sop_id": model["sop_id"], "model_id": model["model_id"]}
    nodes = tx.run(
        "MATCH (n {sop_id: $sop_id, model_id: $model_id}) RETURN count(n) AS jumlah",
        **params,
    ).single(strict=True)
    relationships = tx.run(
        "MATCH ()-[r {sop_id: $sop_id, model_id: $model_id}]->() RETURN count(r) AS jumlah",
        **params,
    ).single(strict=True)
    actual = {"jumlah_node": nodes["jumlah"], "jumlah_relasi": relationships["jumlah"]}
    expected = {key: model[key] for key in actual}
    if actual != expected:
        raise RuntimeError(
            f"Jumlah graph {model['model_id']} tidak cocok dengan laporan ingest: "
            f"aktual {actual}, acuan {expected}."
        )
    return actual


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--verifikasi-ingest",
        action="store_true",
        help="Cocokkan jumlah graph dengan laporan ingest dan provenance dengan manifest beku.",
    )
    args = parser.parse_args()
    ingest_models = {}
    frozen_models = {}
    if args.verifikasi_ingest:
        m2 = ROOT / "results/m2"
        ingest = json.loads((m2 / "ingestion_report.json").read_text(encoding="utf-8"))
        manifest = json.loads((m2 / "pilot_manifest.json").read_text(encoding="utf-8"))
        if ingest["status"] != "INGEST_LULUS" or manifest["status"] != "DISETUJUI_PI_DIBEKUKAN":
            raise RuntimeError("Verifikasi memerlukan manifest beku dan laporan ingest lulus.")
        ingest_models = {entry["sop_id"]: entry for entry in ingest["models"]}
        frozen_models = {entry["sop_id"]: entry for entry in manifest["models"]}

    settings = load_settings()
    llm = OpenAILLM(
        model_name="offline-smoke-placeholder",
        api_key="not-used-for-this-smoke-check",
        base_url="http://127.0.0.1:1/v1",
        max_retries=0,
    )
    llm.invoke = lambda *args, **kwargs: LLMResponse(  # noqa: E731
        content=json.dumps(
            {"cypher": QUERY, "parameters": {}},
            ensure_ascii=False,
        )
    )
    outcomes = []
    with GraphDatabase.driver(
        settings.neo4j_uri,
        auth=(settings.neo4j_user, settings.neo4j_password),
    ) as driver:
        for sop_id, title in APPROVED_SOPS.items():
            counts = {}
            if args.verifikasi_ingest:
                ingest_model = ingest_models[sop_id]
                frozen_model = frozen_models[sop_id]
                if (
                    ingest_model["model_id"] != APPROVED_MODELS[sop_id]
                    or frozen_model["model_id"] != APPROVED_MODELS[sop_id]
                    or ingest_model["source_sha256"] != frozen_model["bpmn_sha256"]
                ):
                    raise RuntimeError(f"Model atau checksum ingest {sop_id} tidak cocok.")
                with driver.session(database=settings.neo4j_database) as session:
                    counts = session.execute_read(_hitung_graph, ingest_model)

            trace = PipelineTrace(request_id=f"smoke-{sop_id}")
            retriever = GuardedText2CypherRetriever(
                driver=driver,
                llm=llm,
                schema=_graph_schema(),
                custom_prompt=PROMPT,
                examples=[],
                database=settings.neo4j_database,
                timeout_seconds=settings.neo4j_query_timeout_seconds,
                trace=trace,
            )
            result = retriever.search(
                query_text=f"Tampilkan aktivitas pada {title}.",
                sop_id=sop_id,
                model_id=APPROVED_MODELS[sop_id],
            )
            if not result.items:
                raise RuntimeError(f"Graph pilot tidak menghasilkan activity untuk {sop_id}.")
            for item in result.items:
                data = (item.metadata or {}).get("data", {})
                if not data.get("source_sha256"):
                    raise RuntimeError(f"Evidence/provenance tidak lengkap untuk {sop_id}.")
                if args.verifikasi_ingest and (
                    data.get("source_file_id") != frozen_model["bpmn_file"]
                    or data["source_sha256"] != frozen_model["bpmn_sha256"]
                ):
                    raise RuntimeError(f"Provenance evidence {sop_id} tidak cocok dengan manifest.")
            outcomes.append(
                {
                    "sop_id": sop_id,
                    "model_id": APPROVED_MODELS[sop_id],
                    "jumlah_evidence": len(result.items),
                    "evidence_ids": [item.metadata["evidence_id"] for item in result.items],
                    "query_validation": trace.query_validation,
                    "query_execution": trace.query_execution,
                    **counts,
                }
            )

    report = {
        "status": "LULUS",
        "run_id": datetime.now(UTC).strftime("graphrag-smoke-%Y%m%dT%H%M%S%fZ"),
        "llm_api_dipanggil": False,
        "llm_object": "OpenAILLM dengan invoke diganti respons tetap",
        "database_access": (
            "akun Community tetap admin; query dibatasi guardrail aplikasi, EXPLAIN, "
            "dan routing READ"
        ),
        "hasil": outcomes,
    }
    if args.verifikasi_ingest:
        report["run_id_acuan_ingest"] = ingest["run_id"]
    output = ROOT / "results/m4/graphrag_local_smoke.json"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Smoke GraphRAG lokal lulus untuk {len(outcomes)} SOP; tanpa panggilan LLM.")


if __name__ == "__main__":
    main()
