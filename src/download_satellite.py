
import requests
from pathlib import Path


def download_satellite_product(download_url, output_file):
    """
    Download a satellite product from a direct download URL.
    """
    output_path = Path(output_file)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    print("Starting satellite data download...")

    try:
        with requests.get(
            download_url,
            stream=True,
            timeout=60
        ) as response:

            response.raise_for_status()

            with open(output_path, "wb") as file:
                for chunk in response.iter_content(chunk_size=1024 * 1024):
                    if chunk:
                        file.write(chunk)

        print("Download completed:", output_path)
        return output_path

    except requests.RequestException as error:
        print("Download failed:", error)
        return None
