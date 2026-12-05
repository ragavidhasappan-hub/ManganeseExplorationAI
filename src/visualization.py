import matplotlib.pyplot as plt
import folium
from pathlib import Path


def display_satellite_image(image, title="Satellite Image"):
    plt.figure(figsize=(9, 6))
    plt.imshow(image, cmap="gray")
    plt.title(title)
    plt.colorbar(label="Pixel Value")
    plt.axis("off")
    plt.show()


def display_potential_map(data, title="Potential Zone Map"):
    plt.figure(figsize=(9, 6))
    plt.imshow(data, cmap="YlOrRd")
    plt.title(title)
    plt.colorbar(label="Potential Score")
    plt.axis("off")
    plt.show()


def create_location_map(latitude, longitude, output_file="outputs/study_area.html"):
    output_path = Path(output_file)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    map_view = folium.Map(
        location=[latitude, longitude],
        zoom_start=9
    )

    folium.Marker(
        [latitude, longitude],
        popup="Study Area: Keonjhar, Odisha"
    ).add_to(map_view)

    map_view.save(str(output_path))

    print("Location map saved:", output_path)