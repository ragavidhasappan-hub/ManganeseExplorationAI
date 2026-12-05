import rasterio

path = "outputs/manganese_prospectivity_sample_points.tif"

with rasterio.open(path) as src:
    data = src.read(1)

    print("=" * 50)
    print("PROSPECTIVITY MAP VERIFICATION")
    print("=" * 50)

    print("Dimensions:", src.width, "x", src.height)
    print("CRS:", src.crs)
    print("Resolution:", src.res)
    print("NoData:", src.nodata)

    print("\nPriority pixel counts:")
    for value, name in [
        (1, "Low"),
        (2, "Medium"),
        (3, "High"),
        (255, "Unsampled")
    ]:
        print(name, ":", int((data == value).sum()))

print("\nMAP VERIFICATION COMPLETED!")
