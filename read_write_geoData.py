# coding:utf-8
# read and write geoimage
from osgeo import gdal
import numpy as np


def readimage(path):
    """
    读取栅格数据及背景值,返回数组形式 
    """
    dataset = gdal.Open(path)
    bandnum = dataset.RasterCount
    nXSize = dataset.RasterXSize  # 列数
    nYSize = dataset.RasterYSize  # 行数

    data = np.array(dataset.ReadAsArray(0, 0, nXSize, nYSize))
    if bandnum > 1:
        data = data.transpose(1, 2, 0)  # 将通道数据放在最后

    band1 = dataset.GetRasterBand(1)
    nodataValue = band1.GetNoDataValue()

    if nodataValue == None:
        nodataValue = 0

    dataset = None
    return data


def writeimage(filename, dst_filename, data):
    """
    filename用于获取坐标信息
    dst_filename目标文件格式为ENVI格式
    data为要写出的数据,数据格式为[height, width, channel]
    """
    dataset = gdal.Open(filename)
    projinfo = dataset.GetProjection()
    geotransform = dataset.GetGeoTransform()
    # bandnum = dataset.RasterCount
    
    global bandnum
    try:
        _, _, bandnum = data.shape
    except:
        bandnum = 1

    # 确定栅格数据类型,以第一个时相为基准
    # datatype = dataset.ReadAsArray(0, 0, 1, 1).dtype.name
    # if "int8" in datatype:
    #     datatype = gdal.GDT_Byte
    # elif "int16" in datatype:
    #     datatype = gdal.GDT_UInt16
    # else:
        # datatype = gdal.GDT_Float32
    datatype = gdal.GDT_Float32

    format = "GTiff"  # 指定数据类型
    driver = gdal.GetDriverByName(format)

    if bandnum > 1:
        print("输出波段为" + str(bandnum) + "...")
        dst_ds = driver.Create(dst_filename, dataset.RasterXSize, dataset.RasterYSize,
                               bandnum, datatype)
        dst_ds.SetGeoTransform(geotransform)
        dst_ds.SetProjection(projinfo)

        for i in range(0, bandnum):
            dst_ds.GetRasterBand(i + 1).WriteArray(data[:, :, i])
    elif bandnum == 1:
        print("输出波段为1...")
        dst_ds = driver.Create(dst_filename, dataset.RasterXSize, dataset.RasterYSize,
                               1, datatype)
        dst_ds.SetGeoTransform(geotransform)
        dst_ds.SetProjection(projinfo)
        dst_ds.GetRasterBand(1).WriteArray(data)

    else:
        print("波段数目异常, 请检查数据格式...")

    dataset = None
