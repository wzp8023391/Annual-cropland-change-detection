# coding:utf-8
# get change year index
from gaussModel import create_Gauss_Array
from read_write_geoData import readimage, writeimage
import numpy as np
from numba import jit
import os

basePath = r"C:\Users\Administrator\Desktop\数据及python代码\data"

@jit(nopython=True)
def getMinDistance(ndvi_array, refDataArray):
    """
    计算欧式距离
    """
    d1 = np.sqrt(np.sum(np.square(ndvi_array-refDataArray)))
    return d1


def getCropLandLoss_year(ndviTimeSeries, gaussData_loss_model):
    """
    找到耕地流失年份
    """
    h, w, band = ndviTimeSeries.shape

    changeYearIndex = np.zeros((h, w))

    for i in range(0, h):
        for j in range(0, w):
            ndvi_array = ndviTimeSeries[i, j, :]

            if max(ndvi_array) == min(ndvi_array):
                continue  # 背景像素直接跳过

            else:
                dis = np.zeros((band+2))
                for year in range(0, band+2):
                    refData = gaussData_loss_model[year, :]
                    dis[year] = getMinDistance(ndvi_array, refData)

                minDistance = np.min(dis)
                index = dis == minDistance

                changeYearIndex[i, j] = yearIndex[index]

    refPath = os.path.join(basePath, '2000_L7img_ndvi_min.tif')
    writeimage(refPath, 'CropLossYear.tif', changeYearIndex)


def getCropLandExpansion_year(ndviTimeSeries, gaussData_expansion_model):
    """
    找到耕地扩张年份
    """
    h, w, band = ndviTimeSeries.shape

    changeYearIndex = np.zeros((h, w))

    for i in range(0, h):
        for j in range(0, w):
            ndvi_array = ndviTimeSeries[i, j, :]

            if max(ndvi_array) == min(ndvi_array):
                continue  # 背景像素直接跳过

            else:
                dis = np.zeros((band+2))
                for year in range(0, band+2):
                    refData = gaussData_expansion_model[year, :]
                    dis[year] = getMinDistance(ndvi_array, refData)

                minDistance = np.min(dis)
                index = dis == minDistance

                changeYearIndex[i, j] = yearIndex[index]

    refPath = os.path.join(basePath, '2000_L7img_ndvi_min.tif')
    writeimage(refPath, 'CropExpansionYear.tif', changeYearIndex)


if __name__ == '__main__':
    import time
    b = time.time()
    
    beginYear = 2000
    endYear = 2015+2  # 2016,2017 is vegetion or water

    yearIndex = np.zeros((endYear-beginYear+1))
    for i in range(beginYear, endYear+1):
        yearIndex[i-beginYear] = i

    ndviT_path = "NDVI_timeseries.tif"

    ndviTimeSeries = readimage(ndviT_path)

    numYear = 16  # 2000-2015 year
    gaussData_expansion_model, gaussData_loss_model = create_Gauss_Array(
        numYear)

    # get expansion year
    # getCropLandExpansion_year(ndviTimeSeries, gaussData_expansion_model)
    
    # get loss year
    getCropLandLoss_year(ndviTimeSeries, gaussData_loss_model)


    print('success...')
    
    e = time.time()
    
    print("耗时："+str(e-b))
