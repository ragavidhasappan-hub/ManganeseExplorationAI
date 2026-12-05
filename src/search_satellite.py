
import requests
from datetime import datetime, timezone

from src.config import WEST, SOUTH, EAST, NORTH

CATALOGUE_URL = (
    "https://catalogue.dataspace.copernicus.eu/odata/v1/Products"
)


def search_satellite_products():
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
        "ContentDate/Start ge 2025-01-01T00:00:00.000Z "
        "and ContentDate/Start lt "
        + datetime.now(timezone.utc).strftime(
            "%Y-%m-%dT%H:%M:%S.000Z"
        )
    )

    filters = (
        "Collection/Name eq 'SENTINEL-2' "
        "and " + area_filter +
        " and " + date_filter
    )

    params = {
        "$filter": filters,
        "$orderby": "ContentDate/Start desc",
        "$top": 20
    }

    print("Searching Sentinel-2 catalogue...")

    response = requests.get(
        CATALOGUE_URL,
        params=params,
        timeout=60
    )

    response.raise_for_status()

    products = response.json().get("value", [])

    if not products:
        print("No matching products found.")
        return

    print("\nMatching products:", len(products))

    for number, product in enumerate(products, start=1):
        print(f"\n{number}. {product.get('Name')}")
        print("Product ID:", product.get("Id"))
        print("Acquisition:", product.get("ContentDate", {}).get("Start"))

    print("\nCatalogue search completed.")
    print("Note: Intersection does not guarantee full-area coverage.")


if __name__ == "__main__":
    search_satellite_products()
