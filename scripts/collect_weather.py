"""Collect Open-Meteo Archive weather for configured areas."""
from __future__ import annotations

import argparse

from vayiz.areas import load_areas
from vayiz.weather import collect_weather


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--areas", default="config/areas.json")
    parser.add_argument("--start", required=True, help="YYYY-MM-DD")
    parser.add_argument("--end", required=True, help="YYYY-MM-DD")
    parser.add_argument("--area-id", help="Collect only this area_id")
    args = parser.parse_args()
    areas = load_areas(args.areas)
    if args.area_id:
        areas = [area for area in areas if area["area_id"] == args.area_id]
        if not areas:
            parser.error(f"Unknown area_id: {args.area_id}")
    for area in areas:
        path = collect_weather(area, args.start, args.end)
        print(f"Saved {area['area_id']}: {path}")


if __name__ == "__main__":
    main()
