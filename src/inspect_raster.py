import rasterio

raster_file = "data/processed/sentinel2/sentinel2_six_band_stack.tif"

with rasterio.open(raster_file) as src:

    print("=" * 50)
    print("SENTINEL-2 GEOGRAPHICAL RASTER INFORMATION")
    print("=" * 50)

    print("Width:", src.width)
    print("Height:", src.height)
    print("Number of bands:", src.count)
    print("CRS:", src.crs)
    print("Bounds:", src.bounds)
    print("Transform:", src.transform)
    print("Pixel resolution:", src.res)
    print("NoData value:", src.nodata)

    print("\nRaster information verified!")
