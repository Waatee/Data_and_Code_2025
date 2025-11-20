from osgeo import gdal
import os

in_file_path = r"D:\Data\ET\TIF"
out_file_path = r"D:\Data\ET\Resampled"

tif_list = os.listdir(in_file_path)

for file in tif_list:
    tif_in = os.path.join(in_file_path, file)
    tif_out = os.path.join(out_file_path, file)
    # resampleAlg= 1 : bilinear
    gdal.Warp(tif_out, tif_in, resampleAlg= 1, xRes=0.05, yRes=0.05)
    print(file + " is done!")
    
