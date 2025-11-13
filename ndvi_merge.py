# coding:utf-8
# Author:Mr zhipan wang, Date:2021-6-25
# the ndvi of three years, merged into one year ndvi, remove shadown and cloud shadow effect!
from osgeo import gdal
from read_write_geoData import readimage, writeimage
import os
import numpy as np

basePath = r"C:\Users\Administrator\Desktop\数据及python代码\data"


def mergeNDVI(input_year, mdedian_year, end_year):
    """
    ndvi merge result based on max-mean-min ndvi merge method!
    input year: begion year
    end year: end year
    """
    input_year_minNDVI_path = os.path.join(
        basePath, str(input_year)+'_L7img_ndvi_min.tif')
    input_year_meanNDVI_path = os.path.join(
        basePath, str(input_year)+'_L7img_ndvi_mean.tif')
    input_year_maxNDVI_path = os.path.join(
        basePath, str(input_year)+'_L7img_ndvi_max.tif')

    mdedian_year_minNDVI_path = os.path.join(
        basePath, str(mdedian_year)+'_L7img_ndvi_min.tif')
    mdedian_year_meanNDVI_path = os.path.join(
        basePath, str(mdedian_year)+'_L7img_ndvi_mean.tif')
    mdedian_year_maxNDVI_path = os.path.join(
        basePath, str(mdedian_year)+'_L7img_ndvi_max.tif')

    end_year_minNDVI_path = os.path.join(
        basePath, str(end_year)+'_L7img_ndvi_min.tif')
    end_year_meanNDVI_path = os.path.join(
        basePath, str(end_year)+'_L7img_ndvi_mean.tif')
    end_year_maxNDVI_path = os.path.join(
        basePath, str(end_year)+'_L7img_ndvi_max.tif')

    inputYear_Min_ndvi = readimage(input_year_minNDVI_path)
    inputYear_mean_ndvi = readimage(input_year_meanNDVI_path)
    inputYear_max_ndvi = readimage(input_year_maxNDVI_path)

    medianYear_Min_ndvi = readimage(mdedian_year_minNDVI_path)
    medianYear_mean_ndvi = readimage(mdedian_year_meanNDVI_path)
    medianYear_max_ndvi = readimage(mdedian_year_maxNDVI_path)

    endYear_Min_ndvi = readimage(end_year_minNDVI_path)
    endYear_mean_ndvi = readimage(end_year_meanNDVI_path)
    endYear_max_ndvi = readimage(end_year_maxNDVI_path)

    # cat three year ndvi
    ndviMin = np.array(np.min(np.dstack(
        (inputYear_Min_ndvi, medianYear_Min_ndvi, endYear_Min_ndvi)), axis=2)).astype(np.float)/255  # norm 0-1
    ndviMean = np.array(np.mean(np.dstack(
        (inputYear_mean_ndvi, medianYear_mean_ndvi, endYear_mean_ndvi)), axis=2)).astype(np.float)/255  # norm 0-1
    ndviMax = np.array(np.max(np.dstack(
        (inputYear_max_ndvi, medianYear_max_ndvi, endYear_max_ndvi)), axis=2)).astype(np.float)/255  # norm 0-1

    # re-calcualte ndvi
    resultNDVI = ndviMean
    resultNDVI[ndviMax > 0.4] = ndviMax[ndviMax > 0.4]
    resultNDVI[ndviMin < -0.3] = ndviMin[ndviMin < -0.3]

    # save result
    # writeimage(input_year_minNDVI_path, "compositeNDVI.tif", resultNDVI)

    return resultNDVI


def multiYearNDVI_composite(beginyear, endyear, saveNDVItimeseriesPath):
    """
    generate ndvi time series
    endyear should be num year - 2
    """

    tempNDVI = mergeNDVI(beginyear, beginyear+1, beginyear+2)

    h, w = tempNDVI.shape

    numImg = endyear-beginyear+1

    saveData = np.zeros((h, w, numImg), dtype=np.float)
    saveData[:, :, 0] = tempNDVI

    for i in range(beginyear+1, endyear+1):
        tempNDVI = mergeNDVI(i, i+1, i+2)
        saveData[:, :, i-beginyear] = tempNDVI

        print('第'+str(i)+'年NDVI处理完成...')

    refPath = os.path.join(basePath, '2000_L7img_ndvi_min.tif')
    writeimage(refPath, saveNDVItimeseriesPath, saveData)

    print("save NDVI time series success...")


if __name__ == '__main__':
    # input_year = 2000
    # mdedian_year = 2001
    # end_year = 2002

    # mergeNDVI(input_year, mdedian_year, end_year)

    beginyear = 2000
    endyear = 2015
    saveNDVItimeseriesPath = "NDVI_timeseries.tif"
    multiYearNDVI_composite(beginyear, endyear, saveNDVItimeseriesPath)

    print('success...')
