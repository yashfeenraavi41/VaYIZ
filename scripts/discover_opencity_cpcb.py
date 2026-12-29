"""Discover and selectively download CPCB-attributed Mumbai CSV resources from OpenCity CKAN."""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import re
from pathlib import Path
from typing import Any

import requests

PACKAGE_ID = "a99667bf-a5b8-40ae-9553-1329847292f4"
API_URL = "https://data.opencity.in/api/3/action/package_show"


def fetch_package() -> dict[str, Any]:
    response = requests.get(
        API_URL,
        params={"id": PACKAGE_ID},
        headers={"User-Agent": "VAYIZ-data-pipeline/0.1 (research use)"},
        timeout=60,
    )
    response.raise_for_status()
    payload = response.json()
    if not payload.get("success"):
        raise RuntimeError(f"OpenCity CKAN returned an unsuccessful response: {payload}")
    return payload["result"]


def safe_name(value: str) -> str:
    name = re.sub(r"[^A-Za-z0-9._-]+", "_", value).strip("._")
    return name or "resource"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--download-resource-ids", default="",
                        help="Comma-separated resource IDs selected after reviewing inventory")
    parser.add_argument("--outdir", default="data/raw/opencity_cpcb")
    parser.add_argument("--inventory", default="data/metadata/opencity_cpcb_resource_inventory.csv")
    args = parser.parse_args()

    package = fetch_package()
    resources = package.get("resources", [])
    inventory_path = Path(args.inventory)
    inventory_path.parent.mkdir(parents=True, exist_ok=True)
    fields = [
        "resource_id", "name", "format", "url", "size_bytes", "last_modified",
        "created", "package_license_title", "package_license_id", "state",
        "download_status", "local_path", "sha256",
    ]
    selected = {v.strip() for v in args.download_resource_ids.split(",") if v.strip()}
    rows = []
    outdir = Path(args.outdir)
    outdir.mkdir(parents=True, exist_ok=True)

    for resource in resources:
        resource_id = str(resource.get("id", ""))
        fmt = str(resource.get("format", "")).upper()
        row = {
            "resource_id": resource_id,
            "name": resource.get("name"),
            "format": fmt,
            "url": resource.get("url"),
            "size_bytes": resource.get("size"),
            "last_modified": resource.get("last_modified"),
            "created": resource.get("created"),
            "package_license_title": package.get("license_title"),
            "package_license_id": package.get("license_id"),
            "state": resource.get("state"),
            "download_status": "inventory_only",
            "local_path": "",
            "sha256": "",
        }
        if resource_id in selected:
            if fmt != "CSV":
                raise ValueError(f"Selected resource {resource_id} is not CSV (format={fmt})")
            url = resource.get("url")
            if not url:
                raise ValueError(f"Selected resource {resource_id} has no download URL")
            response = requests.get(
                url,
                headers={"User-Agent": "VAYIZ-data-pipeline/0.1 (research use)"},
                stream=True,
                timeout=120,
            )
            response.raise_for_status()
            filename = safe_name(Path(str(resource.get("name") or resource_id)).stem)
            destination = outdir / f"{filename}_{resource_id}.csv"
            digest = hashlib.sha256()
            with destination.open("wb") as handle:
                for chunk in response.iter_content(chunk_size=1024 * 1024):
                    if chunk:
                        handle.write(chunk)
                        digest.update(chunk)
            row["download_status"] = "downloaded"
            row["local_path"] = str(destination)
            row["sha256"] = digest.hexdigest()
            print(f"Downloaded {resource_id}: {destination} ({destination.stat().st_size} bytes)")
        rows.append(row)

    with inventory_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)

    unknown = selected - {str(r.get("id", "")) for r in resources}
    if unknown:
        raise ValueError(f"Unknown resource IDs: {sorted(unknown)}")
    raw_path = outdir / "package_metadata.json"
    raw_path.write_text(json.dumps(package, indent=2), encoding="utf-8")
    print(f"Found {len(resources)} resources; inventory: {inventory_path}")
    print("No resources were downloaded unless their IDs were explicitly selected.")


if __name__ == "__main__":
    main()
