import geopandas as gpd
import folium

def create_asset_map():
    """
    Generates interactive web map displaying pipeline infrastructure
    and automated safety buffer zones for stakeholder communication.
    """
    db_path = "database/centralized_assets.gpkg"
    
    print("Loading spatial layers...")
    pipelines = gpd.read_file(db_path, layer='pipelines')
    buffers = gpd.read_file(db_path, layer='safety_buffers')
    
    # Calculate map center
    center_lat = pipelines.geometry.centroid.y.mean()
    center_lon = pipelines.geometry.centroid.x.mean()
    
    print(f"Initializing map centered on: ({center_lat:.4f}, {center_lon:.4f})")
    m = folium.Map(
        location=[center_lat, center_lon],
        zoom_start=12,
        tiles='CartoDB positron'  # FIX: Reliable tile server
    )
    
    # Add 50-foot safety zones (red polygons)
    print("Rendering safety buffer zones...")
    folium.GeoJson(
        buffers,
        name='50-Foot Safety Buffers',
        style_function=lambda x: {
            'fillColor': '#ff4444',
            'color': '#cc0000',
            'weight': 1,
            'fillOpacity': 0.3
        },
        tooltip="Automated 50-ft Maintenance Zone"
    ).add_to(m)
    
    # Add pipeline centerlines (blue lines)
    print("Rendering pipeline centerlines...")
    folium.GeoJson(
        pipelines,
        name='Pipeline Network',
        style_function=lambda x: {
            'color': '#0066cc',
            'weight': 3,
            'opacity': 0.8
        },
        tooltip="Pipeline Centerline"
    ).add_to(m)
    
    # Add layer control
    folium.LayerControl().add_to(m)
    
    # Save map
    output_path = "maps/pipeline_safety_zones.html"
    m.save(output_path)
    
    print(f"\n✅ Interactive map generated: {output_path}")
    print("   Open this file in your browser to view the asset visualization.")