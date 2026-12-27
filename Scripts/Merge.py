import pandas as pd
import geopandas as gp

df = pd.read_csv('A.csv')
gdf = gp.read_file('Export.gpkg')

gdf = pd.merge(gdf, df, on='CD')
fileName = input('Ouput Tag: ')
fileName = fileName + '.gpkg'
gdf.to_file(fileName, use_arrow=True, driver='GPKG')
print('Done')
