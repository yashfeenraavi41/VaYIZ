"""Discover OpenAQ v3 locations and sensors in a supplied WGS84 bbox."""
from __future__ import annotations

import argparse

from vayiz.openaq import OpenAQClient, discover_locations, flatten_location_sensors


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bbox", required=True,
                        help="WGS84 min_lon,min_lat,max_lon,max_lat discovery envelope")
    parser.add_argument("--output", default="data/metadata/openaq_sensor_inventory.csv")
    args = parser.parse_args()
    values = tuple(float(value) for value in args.bbox.split(","))
    if len(values) != 4:
        parser.error("--bbox must contain exactly four numbers")
    client = OpenAQClient()
    locations = discover_locations(client, values)  # raw response retained
    inventory = flatten_location_sensors(locations)
    inventory.to_csv(args.output, index=False)
    print(f"Discovered {len(locations)} locations and {len(inventory)} sensors.")
    print(f"Sensor inventory written to {args.output}")
    print("Discovery only: spatially verify against the official MMR polygon and review licences.")


if __name__ == "__main__":
    main()
