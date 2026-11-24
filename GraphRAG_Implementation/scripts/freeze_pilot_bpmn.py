"""Bekukan checksum BPMN pilot setelah persetujuan eksplisit PI."""

from __future__ import annotations

import argparse
import hashlib
import json
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
VAULT = ROOT.parent
RESULTS = ROOT / "results/m2"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--tanggal-persetujuan", required=True, type=date.fromisoformat)
    parser.add_argument("--bukti-persetujuan", required=True)
    args = parser.parse_args()
    if not args.bukti_persetujuan.strip():
        parser.error("--bukti-persetujuan harus berisi rujukan keputusan PI.")

    manifest_path = RESULTS / "pilot_manifest.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    validation = json.loads((RESULTS / "bpmn_validation.json").read_text(encoding="utf-8"))
    if validation.get("status") != "LULUS":
        raise SystemExit("Validasi BPMN belum lulus; manifest tidak dibekukan.")
    validated_hashes = {
        item["model_id"]: item["sha256"]
        for item in validation["hasil"]
        if item["status"] == "LULUS"
    }
    for model in manifest["models"]:
        for directory, kind in (("bpmn", "bpmn"), ("diagram", "preview")):
            path = VAULT / "data" / directory / model[f"{kind}_file"]
            if hashlib.sha256(path.read_bytes()).hexdigest() != model[f"{kind}_sha256"]:
                raise SystemExit(f"Checksum tidak cocok untuk {path.name}; freeze dibatalkan.")
        if validated_hashes.get(model["model_id"]) != model["bpmn_sha256"]:
            raise SystemExit(f"Validasi tidak mencakup checksum {model['model_id']}.")
    manifest["status"] = "DISETUJUI_PI_DIBEKUKAN"
    manifest["persetujuan_pi"] = {
        "status": "DISETUJUI_PI",
        "tanggal": args.tanggal_persetujuan.isoformat(),
        "bukti": args.bukti_persetujuan,
    }
    manifest_path.write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print("Manifest BPMN disetujui PI dan checksum dibekukan.")


if __name__ == "__main__":
    main()
