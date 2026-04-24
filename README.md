# Pipeline Integrity & Spatial Asset Manager

**Automated GIS pipeline for infrastructure asset management and safety compliance**

## Project Overview

Python-based spatial data processing system that automates pipeline safety buffer calculations for construction planning and regulatory compliance. Replaces manual CAD workflows with geometric automation.

## Technical Stack

- **Language**: Python 3.x
- **Core Libraries**: GeoPandas, Shapely, Folium
- **Database**: GeoPackage (OGC standard)
- **Coordinate Systems**: EPSG:4326 (WGS84), EPSG:2276 (Texas State Plane)

## Features

✅ **Automated ETL Pipeline** - Extracts Texas RRC shapefile data and standardizes to WGS84  
✅ **Geometric Calculations** - Generates 50-foot safety buffers using precision coordinate transformations  
✅ **Centralized Spatial Database** - Version-controlled GeoPackage with separate geometry layers  
✅ **Interactive Visualization** - Web-based maps for stakeholder communication

## Data Source

- **Provider**: Texas Railroad Commission (Public Domain)
- **Dataset**: Dallas County Pipeline Network (1,593 segments)
- **Format**: ESRI Shapefile

## Usage

### 1. Run ETL & Buffer Calculations
```bash
python main.py
```

### 2. Generate Interactive Map
```bash
python visualize.py
```

### 3. Validate Output
```bash
python verify.py
```

## Project Structure
pipeline-manager/
├── main.py                          # ETL pipeline + geometric automation
├── visualize.py                     # Interactive map generator
├── verify.py                        # Quality assurance
├── database/
│   └── centralized_assets.gpkg     # Spatial database (pipelines + buffers)
├── maps/
│   └── pipeline_safety_zones.html  # Interactive visualization
└── data/
└── pipeline001/                # Raw RRC shapefiles

## Key Technical Achievements

**Coordinate Reference System Handling**  
Implemented dynamic CRS transformations to ensure measurement accuracy:
- Input data reprojected from EPSG:4326 (degrees) to EPSG:2276 (US Survey Feet)
- Buffer calculations performed in projected coordinate system
- Output standardized back to WGS84 for web mapping compatibility

**Automated Geometric Processing**  
Replaced manual CAD digitization with programmatic buffer generation:
- 1,593 pipeline segments processed
- 50-foot maintenance zones auto-calculated per regulatory requirements
- MultiLineString to MultiPolygon conversions handled automatically

## Real-World Application

This system models workflows used in:
- Virtual Design & Construction (VDC)
- Construction Technology (ConTech)
- Pipeline integrity management
- Excavation permit review

## Future Enhancements

- Batch processing for multi-county datasets
- Attribute-based buffer distances (diameter-dependent setbacks)
- KML export for Google Earth integration
- REST API for web application integration

## Author

Developed as a portfolio project demonstrating GIS automation and spatial database design for infrastructure management roles.

---

**License**: Educational/Portfolio Use  
**Data**: Public domain (Texas RRC)