
import requests
import re
from collections import defaultdict
from datetime import datetime, timezone

from shapely.geometry import shape, box
from shapely.ops import unary_union

from src.config import WEST, SOUTH, EAST, NORTH

URL = "https://catalogue.dataspace.copernicus.eu/odata/v1/Products"


def search_l2a():
    polygon = (
        f"{WEST} {SOUTH},"
        f"{WEST} {NORTH},"
        f"{EAST} {NORTH},"
        f"{EAST} {SOUTH},"
        f"{WEST} {SOUTH}"
    )

    area_filter = (
        "OData.CSC.Intersects("
        "area=geography'SRID=4326;"
        f"POLYGON(({polygon}))')"
    )

    date_filter = (
        "ContentDate/Start ge 2026-11-01T00:00:00.000Z "
        "and ContentDate/Start lt "
        + datetime.now(timezone.utc).strftime(
            "%Y-%m-%dT%H:%M:%S.000Z"
        )
    )

    filters = (
        "Collection/Name eq 'SENTINEL-2' "
        "and contains(Name,'MSIL2A') "
        "and " + area_filter +
        " and " + date_filter
    )

    response = requests.get(
        URL,
        params={
            "$filter": filters,
            "$orderby": "ContentDate/Start desc",
            "$top": 100
        },
        timeout=60
    )

    response.raise_for_status()
    products = response.json().get("value", [])

    if not products:
        print("No matching L2A products found.")
        return

    study_area = box(WEST, SOUTH, EAST, NORTH)
    acquisitions = defaultdict(list)

    for product in products:
        name = product.get("Name", "")
        match = re.search(r"_MSIL2A_(\d{8}T\d{6})_", name)

        if not match or not product.get("GeoFootprint"):
            continue

        footprint = shape(product["GeoFootprint"])
        acquisitions[match.group(1)].append(
            (product, footprint)
        )

    results = []

    for acquisition, items in acquisitions.items():
        combined = unary_union(
            [footprint for _, footprint in items]
        )

        coverage = (
            combined.intersection(study_area).area
            / study_area.area
        ) * 100

        results.append((coverage, acquisition, items))

    results.sort(reverse=True, key=lambda item: item[0])

    print("L2A products found:", len(products))

    for coverage, acquisition, items in results[:5]:
        print("\nAcquisition:", acquisition)
        print("Combined area coverage: {:.1f}%".format(coverage))

        for product, _ in items:
            print("Product:", product["Name"])
            print("ID:", product["Id"])


if __name__ == "__main__":
    search_l2a()
