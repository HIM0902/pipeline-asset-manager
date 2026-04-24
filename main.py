import os
import geopandas as gpd

def main():
    shapefile_path = "data/pipeline001/pipe001l.shp"
    
    # --- NEW: Automatically build project directories if they are missing ---
    os.makedirs("database", exist_ok=True)
    os.makedirs("maps", exist_ok=True)
    
    print("1. Extracting raw pipeline data from shapefile...")
    gdf = gpd.read_file(shapefile_path)

    print("2. Standardizing Coordinate Reference System to WGS84 (EPSG:4326)...")
    gdf_standardized = gdf.to_crs(epsg=4326)

    db_path = "database/centralized_assets.gpkg"
    
    print(f"3. Loading standardized data into spatial database: {db_path}...")
    gdf_standardized.to_file(db_path, layer='pipelines', driver="GPKG")
    
    print("\n✅ ETL Process Complete: Database updated and ready for geometric calculations.")

    """
    Automated geometric buffer calculation replacing manual CAD workflows.
    Generates 50-foot maintenance zones around pipeline centerlines.
    """
    
    db_path = "database/centralized_assets.gpkg"
    
    print("\n4. Loading pipeline centerlines from database...")
    pipelines = gpd.read_file(db_path, layer='pipelines')
    
    print("5. Reprojecting to Texas State Plane North Central (EPSG:2276) for accurate measurements...")
    pipelines_projected = pipelines.to_crs(epsg=2276)  # Now in US Survey Feet
    
    print("6. Calculating 50-foot automated safety buffers...")
    pipelines_projected['geometry'] = pipelines_projected.geometry.buffer(50)
    
    print("7. Converting back to WGS84 for web mapping compatibility...")
    buffers_standardized = pipelines_projected.to_crs(epsg=4326)
    
    print(f"8. Saving calculated buffer zones to database layer 'safety_buffers'...")
    buffers_standardized.to_file(db_path, layer='safety_buffers', driver="GPKG")
    
    print("\n✅ Geometric Calculations Complete: 50-foot maintenance zones generated.")

if __name__ == "__main__":
    main()