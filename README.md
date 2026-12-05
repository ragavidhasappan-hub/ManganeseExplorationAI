# AI-Based Manganese Exploration Using AI/ML and Space Technology



## 1. Project Overview



This project explores the use of Artificial Intelligence (AI), Machine Learning (ML), and Sentinel-2 satellite imagery to identify potential manganese exploration zones.



The system processes multispectral satellite data, extracts spectral information, applies machine learning algorithms, detects unusual spectral patterns, and visualizes preliminary exploration-priority locations on geographical maps.



The main aim is to support mineral exploration through satellite-based data analysis and machine learning techniques.



## 2. Problem Statement



Traditional mineral exploration can require considerable time, resources, and field investigation. This project investigates how satellite imagery and machine learning can assist in identifying areas with spectral characteristics that may deserve further geological investigation.



## 3. Objectives



\- Process Sentinel-2 satellite imagery.

\- Extract and analyze multispectral bands.

\- Calculate spectral indices.

\- Prepare and normalize satellite sample data.

\- Apply Principal Component Analysis (PCA).

\- Group spectral samples using K-Means clustering.

\- Detect unusual spectral patterns using Isolation Forest.

\- Generate preliminary manganese prospectivity categories.

\- Visualize geographical priority locations.

\- Evaluate clustering and anomaly-analysis results.



## 4. Technologies Used



\- Python

\- NumPy

\- Pandas

\- Rasterio

\- GeoPandas

\- Matplotlib

\- Seaborn

\- Scikit-learn

\- PyProj

\- Shapely

\- Sentinel-2 satellite imagery

\- PowerShell



## 5. Satellite Dataset



The project uses Sentinel-2 multispectral satellite data.



The processed raster stack contains six bands:



\- B02 â€“ Blue

\- B03 â€“ Green

\- B04 â€“ Red

\- B08 â€“ Near Infrared

\- B11 â€“ Short-Wave Infrared 1

\- B12 â€“ Short-Wave Infrared 2



Raster information:



\- Width: 10,980 pixels

\- Height: 10,980 pixels

\- Spatial resolution: 10 metres

\- Coordinate Reference System: EPSG:32645

\- Number of bands: 6



Raster stack location:



`data/processed/sentinel2/sentinel2\_six\_band\_stack.tif`



## 6. Project Methodology



### 6.1 Satellite Data Processing



Sentinel-2 satellite bands are processed and aligned to create a multispectral raster dataset.



### 6.2 Spectral Index Calculation



The project calculates:



\- NDVI â€“ Normalized Difference Vegetation Index

\- NDMI â€“ Normalized Difference Moisture Index

\- NDBI â€“ Normalized Difference Built-up Index



### 6.3 Dataset Preparation



A sample dataset containing 40,000 pixel observations is prepared from the satellite raster.



Nine features are used:



B02, B03, B04, B08, B11, B12, NDVI, NDMI and NDBI.



### 6.4 Feature Normalization



Feature normalization brings different spectral measurements onto comparable scales before machine learning analysis.



### 6.5


