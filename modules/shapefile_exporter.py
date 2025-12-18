import os
import json
import zipfile
from osgeo import gdal, ogr, osr
import numpy as np
from datetime import datetime

class ShapefileExporter:
    """
    Export detected flood protection structures to shapefiles
    """
    def __init__(self):
        self.driver = ogr.GetDriverByName('ESRI Shapefile')
    
    def export(self, structures, reference_image_path, output_path):
        """
        Export structures to shapefile format
        
        Args:
            structures: List of detected structures with coordinates
            reference_image_path: Path to original satellite image for georeferencing
            output_path: Output path for shapefile (without extension)
        
        Returns:
            Path to created shapefile
        """
        # Create output directory if needed
        output_dir = os.path.dirname(output_path)
        if output_dir and not os.path.exists(output_dir):
            os.makedirs(output_dir)
        
        # Remove existing shapefile if present
        if os.path.exists(output_path + '.shp'):
            self.driver.DeleteDataSource(output_path + '.shp')
        
        # Create shapefile
        data_source = self.driver.CreateDataSource(output_path + '.shp')
        
        # Get spatial reference from image or use default
        srs = self._get_spatial_reference(reference_image_path)
        
        # Create layer (using polygon geometry for structures)
        layer = data_source.CreateLayer('flood_structures', srs, ogr.wkbPolygon)
        
        # Add attribute fields
        self._create_fields(layer)
        
        # Add features
        for structure in structures:
            self._add_feature(layer, structure)
        
        # Clean up
        data_source = None
        
        # Create .prj file
        self._create_prj_file(output_path, srs)
        
        return output_path + '.shp'
    
    def _get_spatial_reference(self, image_path):
        """Extract spatial reference from georeferenced image"""
        try:
            dataset = gdal.Open(image_path)
            if dataset:
                projection = dataset.GetProjection()
                if projection:
                    srs = osr.SpatialReference()
                    srs.ImportFromWkt(projection)
                    return srs
        except:
            pass
        
        # Default to WGS84 if no georeferencing found
        srs = osr.SpatialReference()
        srs.ImportFromEPSG(4326)  # WGS84
        return srs
    
    def _create_fields(self, layer):
        """Create attribute fields for shapefile"""
        # ID field
        field_id = ogr.FieldDefn('ID', ogr.OFTInteger)
        layer.CreateField(field_id)
        
        # Type field
        field_type = ogr.FieldDefn('TYPE', ogr.OFTString)
        field_type.SetWidth(50)
        layer.CreateField(field_type)
        
        # Area field
        field_area = ogr.FieldDefn('AREA', ogr.OFTReal)
        field_area.SetPrecision(2)
        layer.CreateField(field_area)
        
        # Perimeter field
        field_perimeter = ogr.FieldDefn('PERIMETER', ogr.OFTReal)
        field_perimeter.SetPrecision(2)
        layer.CreateField(field_perimeter)
        
        # Length field
        field_length = ogr.FieldDefn('LENGTH', ogr.OFTReal)
        field_length.SetPrecision(2)
        layer.CreateField(field_length)
        
        # Confidence field
        field_confidence = ogr.FieldDefn('CONFIDENCE', ogr.OFTReal)
        field_confidence.SetPrecision(3)
        layer.CreateField(field_confidence)
        
        # Centroid X
        field_cent_x = ogr.FieldDefn('CENTROID_X', ogr.OFTReal)
        field_cent_x.SetPrecision(6)
        layer.CreateField(field_cent_x)
        
        # Centroid Y
        field_cent_y = ogr.FieldDefn('CENTROID_Y', ogr.OFTReal)
        field_cent_y.SetPrecision(6)
        layer.CreateField(field_cent_y)
        
        # Detection date
        field_date = ogr.FieldDefn('DETECT_DT', ogr.OFTString)
        field_date.SetWidth(20)
        layer.CreateField(field_date)
    
    def _add_feature(self, layer, structure):
        """Add a structure as a feature to the layer"""
        # Create feature
        feature_defn = layer.GetLayerDefn()
        feature = ogr.Feature(feature_defn)
        
        # Set attributes
        feature.SetField('ID', structure['id'])
        feature.SetField('TYPE', structure['type'])
        feature.SetField('AREA', structure['area'])
        feature.SetField('PERIMETER', structure.get('perimeter', 0))
        feature.SetField('LENGTH', structure['length'])
        feature.SetField('CONFIDENCE', structure['confidence'])
        feature.SetField('CENTROID_X', structure['centroid'][0])
        feature.SetField('CENTROID_Y', structure['centroid'][1])
        feature.SetField('DETECT_DT', datetime.now().strftime('%Y-%m-%d %H:%M:%S'))
        
        # Create geometry from coordinates
        geometry = self._create_polygon_geometry(structure['coordinates'])
        feature.SetGeometry(geometry)
        
        # Add feature to layer
        layer.CreateFeature(feature)
        
        # Clean up
        feature = None
    
    def _create_polygon_geometry(self, coordinates):
        """Create polygon geometry from coordinate list"""
        ring = ogr.Geometry(ogr.wkbLinearRing)
        
        for coord in coordinates:
            ring.AddPoint(coord[0], coord[1])
        
        # Close the ring
        if len(coordinates) > 0:
            ring.AddPoint(coordinates[0][0], coordinates[0][1])
        
        # Create polygon
        polygon = ogr.Geometry(ogr.wkbPolygon)
        polygon.AddGeometry(ring)
        
        return polygon
    
    def _create_prj_file(self, output_path, srs):
        """Create .prj file with projection information"""
        prj_path = output_path + '.prj'
        with open(prj_path, 'w') as prj_file:
            prj_file.write(srs.ExportToWkt())
    
    def create_zip(self, shapefile_path):
        """
        Create a zip file containing all shapefile components
        (.shp, .shx, .dbf, .prj)
        """
        base_path = shapefile_path.replace('.shp', '')
        zip_path = base_path + '.zip'
        
        extensions = ['.shp', '.shx', '.dbf', '.prj']
        
        with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as zipf:
            for ext in extensions:
                file_path = base_path + ext
                if os.path.exists(file_path):
                    zipf.write(file_path, os.path.basename(file_path))
        
        return zip_path
    
    def export_geojson(self, structures, output_path):
        """
        Alternative export format: GeoJSON
        """
        geojson = {
            "type": "FeatureCollection",
            "features": []
        }
        
        for structure in structures:
            feature = {
                "type": "Feature",
                "geometry": {
                    "type": "Polygon",
                    "coordinates": [structure['coordinates']]
                },
                "properties": {
                    "id": structure['id'],
                    "type": structure['type'],
                    "area": structure['area'],
                    "length": structure['length'],
                    "confidence": structure['confidence'],
                    "centroid": structure['centroid'],
                    "detection_date": datetime.now().isoformat()
                }
            }
            geojson['features'].append(feature)
        
        with open(output_path, 'w') as f:
            json.dump(geojson, f, indent=2)
        
        return output_path
