import os
import rasterio
import numpy as np
import matplotlib.pyplot as plt

folder = "data/processed/sentinel2/indices"
output_folder = "outputs/maps"
os.makedirs(output_folder, exist_ok=True)

for name in ["ndvi", "ndmi", "ndbi"]:
    path = os.path.join(folder, name + ".tif")

    with rasterio.open(path) as src:
        data = src.read(1).astype("float32")
        if src.nodata is not None:
            data[data == src.nodata] = np.nan

    plt.figure(figsize=(10, 8))
    plt.imshow(data, cmap="RdYlGn" if name == "ndvi" else "RdYlBu")
    plt.colorbar(label=name.upper())
    plt.title(name.upper() + " Satellite Index Map")
    plt.axis("off")
    plt.tight_layout()

    output = os.path.join(output_folder, name + "_map.png")
    plt.savefig(output, dpi=150)
    plt.close()

    print(name.upper(), "map created:", output)

print("ALL INDEX MAPS CREATED SUCCESSFULLY!")
