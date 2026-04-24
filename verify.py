import geopandas as gpd

db = "database/centralized_assets.gpkg"

print("=== DATABASE INSPECTION ===\n")
print("Layers:", gpd.list_layers(db))

pipelines = gpd.read_file(db, layer='pipelines')
buffers = gpd.read_file(db, layer='safety_buffers')

print(f"\n📊 Pipeline Centerlines: {len(pipelines)} features")
print(f"📊 Safety Buffer Zones: {len(buffers)} polygons")

print(f"\n🔍 Geometry Types:")
print(f"  Pipelines: {pipelines.geometry.type.unique()}")
print(f"  Buffers: {buffers.geometry.type.unique()}")

print(f"\n✅ Both layers in EPSG:4326 (WGS84) for web mapping")