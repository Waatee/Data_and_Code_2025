# -*- coding: utf-8 -*-

import pandas as pd
import numpy as np
from sklearn import metrics
import os
from permetrics.regression import RegressionMetric

def NSE(obs, sim):
    return ( 1- (np.sum((obs-sim)**2)/np.sum((obs-np.mean(obs))**2)) )

def RMSE(obs, sim):
    return ( metrics.mean_squared_error(obs, sim)**0.5 )

def CC(obs, sim):
    evaluator = RegressionMetric(obs, sim)
    return( evaluator.pearson_correlation_coefficient() )

def KGE(obs, sim):
    evaluator = RegressionMetric(obs, sim)
    return( evaluator.kling_gupta_efficiency() )

IO = r"C:\Users\user\Desktop\Runoff.xlsx"
data = pd.read_excel(IO, sheet_name="Sheet1", header= 0)

Robs = data.loc[:,"Robs"].values
Rsim = data.loc[:,"Rsim"].values
   
result = np.zeros([1, 4])  
result[0,0] = NSE(Robs, Rsim) 
result[0,1] = KGE(Robs, Rsim)
result[0,2] = CC(Robs, Rsim)
result[0,3] = RMSE(Robs, Rsim)

