# coding:utf-8
# use gauss model to generate cropland loss model or cropland expansion model!

import numpy as np
from numpy.linalg import cholesky
import matplotlib.pyplot as plt


def get_Gauss_expansion_model(meanValue=0.6, stdValue=0.05):
    """
    generate big ndvi value
    """
    sampleNo = 1
    mu = meanValue
    sigma = stdValue
    # np.random.seed(0)

    s = np.random.normal(mu, sigma, sampleNo)
    return s


def get_Gauss_loss_model(meanValue=0.15, stdValue=0.05):
    """
    generate small ndvi value
    """
    sampleNo = 1
    mu = meanValue
    sigma = stdValue
    # np.random.seed(0)

    s = np.random.normal(mu, sigma, sampleNo)
    return s


def get_Gauss_vegetation_model(meanValue=0.6, stdValue=0.05):
    """
    generate vegetation ndvi model
    """
    sampleNo = 1
    mu = meanValue
    sigma = stdValue
    # np.random.seed(0)

    s = np.random.normal(mu, sigma, sampleNo)
    return s


def get_Gauss_water_model(meanValue=-0.45, stdValue=0.05):
    """
    generate water ndvi model
    """
    sampleNo = 1
    mu = meanValue
    sigma = stdValue
    # np.random.seed(0)

    s = np.random.normal(mu, sigma, sampleNo)
    return s


def create_Gauss_Array(numYear):
    """
    create crop loss or expansion model base on the num of year!
    """
    gaussData_expansion_model = np.zeros([numYear+2, numYear])  # 最后两列表示永久植被和水体
    gaussData_loss_model = np.zeros([numYear+2, numYear])

    for i in range(0, numYear):  # create crop  expansion model
        for j in range(0, numYear):
            if j > i:
                gaussData_expansion_model[i, j] = get_Gauss_expansion_model(
                    meanValue=0.6, stdValue=0.05)
            else:
                gaussData_expansion_model[i, j] = get_Gauss_loss_model(
                    meanValue=0.15, stdValue=0.05)

    for i in range(0, numYear):  # create crop loss model
        for j in range(0, numYear):
            if j < i:
                gaussData_loss_model[i, j] = get_Gauss_expansion_model(
                    meanValue=0.6, stdValue=0.05)
            else:
                gaussData_loss_model[i, j] = get_Gauss_loss_model(
                    meanValue=0.15, stdValue=0.05)

    for i in range(0, numYear):
        gaussData_loss_model[numYear, i] = get_Gauss_vegetation_model(
            meanValue=0.6, stdValue=0.05)  # allways vegetation model
        gaussData_loss_model[numYear+1, i] = get_Gauss_water_model(
            meanValue=-0.45, stdValue=0.05)  # allways water model

        gaussData_expansion_model[numYear, i] = get_Gauss_vegetation_model(
            meanValue=0.6, stdValue=0.05)  # allways vegetation model
        gaussData_expansion_model[numYear+1, i] = get_Gauss_water_model(
            meanValue=-0.45, stdValue=0.05)  # allways water model

    return gaussData_expansion_model, gaussData_loss_model


if __name__ == '__main__':
    numYear = 16  # 2000-2015 year
    gaussData_expansion_model, gaussData_loss_model = create_Gauss_Array(
        numYear)
    print(gaussData_expansion_model)
    print("success!")
