"""Pasang konstrain skema v0.1 dan uji ingest fixture dengan rollback."""

import json
from datetime import UTC, datetime

from ingest_pilot_graph import (
    ALLOWED_LABELS,
    ALLOWED_RELATIONSHIPS,
    ROOT,
    _projection_rows,
    _write_and_validate,
)
from neo4j import GraphDatabase

from fsm_graphrag.bpmn import map_bpmn_to_graph, parse_bpmn_file
from fsm_graphrag.config import load_settings

FIXTURE_MODEL_ID = "SYNTHETIC-GATEWAY-BPMN-v1"


def prepare_schema(session) -> dict:
    for label in sorted(ALLOWED_LABELS):
        session.run(
            f"CREATE CONSTRAINT fsm_node_{label.lower()}_graph_id IF NOT EXISTS "
            f"FOR (n:{label}) REQUIRE n.graph_id IS UNIQUE"
        ).consume()
    for kind in sorted(ALLOWED_RELATIONSHIPS):
        session.run(
            f"CREATE CONSTRAINT fsm_rel_{kind.lower()}_graph_id IF NOT EXISTS "
            f"FOR ()-[r:{kind}]-() REQUIRE r.graph_id IS UNIQUE"
        ).consume()

    session.run("CALL db.awaitIndexes(60)").consume()
    constraints = [
        dict(row)
        for row in session.run(
            "SHOW CONSTRAINTS YIELD type, entityType, labelsOrTypes, properties, ownedIndex "
            "WHERE properties = ['graph_id'] AND type ENDS WITH 'UNIQUENESS' "
            "RETURN type, entityType, labelsOrTypes, properties, ownedIndex ORDER BY ownedIndex"
        )
    ]
    indexes = {
        row["name"]: row["state"]
        for row in session.run("SHOW INDEXES YIELD name, state RETURN name, state")
    }
    required = {("NODE", label) for label in ALLOWED_LABELS} | {
        ("RELATIONSHIP", kind) for kind in ALLOWED_RELATIONSHIPS
    }
    online = {
        (constraint["entityType"], constraint["labelsOrTypes"][0])
        for constraint in constraints
        if indexes.get(constraint["ownedIndex"]) == "ONLINE"
    }
    if missing := required - online:
        raise RuntimeError(f"Konstrain atau indeks belum aktif: {sorted(missing)}")
    return {"konstrain": constraints, "status_indeks": indexes}


def fixture_counts(session) -> dict:
    return dict(
        session.run(
            "MATCH (n {model_id: $id}) WITH count(n) AS node "
            "OPTIONAL MATCH ()-[r {model_id: $id}]->() RETURN node, count(r) AS relasi",
            id=FIXTURE_MODEL_ID,
        ).single(strict=True)
    )


def check_fixture(session) -> dict:
    document = parse_bpmn_file(ROOT / "tests/fixtures/synthetic_gateway.bpmn")
    sop_id = "SYNTHETIC-GATEWAY"
    projection = map_bpmn_to_graph(document, sop_id=sop_id, model_id=FIXTURE_MODEL_ID)
    if projection.unsupported_elements:
        raise RuntimeError(f"Elemen fixture tidak didukung: {projection.unsupported_elements}")
    nodes, relationships = _projection_rows(projection)
    projections = [
        {
            "sop_id": sop_id,
            "model_id": FIXTURE_MODEL_ID,
            "projection": projection,
            "node_rows": nodes,
            "relationship_rows": relationships,
        }
    ]

    before = fixture_counts(session)
    if before != {"node": 0, "relasi": 0}:
        raise RuntimeError("ID model fixture sudah digunakan di database target.")
    with session.begin_transaction() as tx:
        first, _ = _write_and_validate(tx, projections)
        repeat, validation = _write_and_validate(tx, projections)
        tx.rollback()

    after = fixture_counts(session)
    if after != before:
        raise RuntimeError("Data fixture terdeteksi setelah rollback.")
    return {
        "hasil_ingest": first,
        "hasil_ingest_ulang": repeat,
        "validasi": validation,
        "jumlah_sebelum": before,
        "jumlah_setelah_rollback": after,
    }


def main() -> None:
    settings = load_settings()
    with (
        GraphDatabase.driver(
            settings.neo4j_uri, auth=(settings.neo4j_user, settings.neo4j_password)
        ) as driver,
        driver.session(database=settings.neo4j_database) as session,
    ):
        schema = prepare_schema(session)
        fixture = check_fixture(session)
    report = {
        "status": "LULUS",
        "waktu_utc": datetime.now(UTC).isoformat(),
        "database": settings.neo4j_database,
        "skema": schema,
        "fixture_sintetis": fixture,
    }
    output = ROOT / "results/m3/database_preflight.json"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Skema dan fixture lulus; laporan {output.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
