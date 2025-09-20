#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon Feb 28 19:21:35 2022

@author: yifansong
"""

import pandas as pd
import numpy as np
from scipy import interpolate



class DMY_cal:
    def __init__(self,data,name):
        self.name = name
        self.data = data
        self.data_in = pd.DataFrame()


    def my_per_hour(self):
        self.data[self.name+'_r'] = self.data[self.name]
        self.data['mi_r'] = self.data['mi']
        self.data[self.name+'_mi'] = self.data[self.name]/self.data['mi']
        self.data[self.name+'_mi_ratio'] = self.data[self.name+'_mi']/self.data[self.name+'_mi'].shift()
        
    def incomplete_mk(self,j):
        self.data = self.data.copy()
        b = self.data[self.name+'_r'].iloc[j-1]
        c = self.data['mi_r'].iloc[j-1]
        self.data[self.name+'_r'].iloc[j]=self.data[self.name].iloc[j]+b
        self.data[self.name+'_r'].iloc[j-1] = np.nan
        self.data['mi_r'].iloc[j]=self.data['mi_r'].iloc[j]+c
        self.data[self.name+'_mi'].iloc[j]=self.data[self.name+'_r'].iloc[j]/self.data['mi_r'].iloc[j]
        self.data[self.name+'_mi_ratio'].iloc[j+1] = self.data[self.name+'_mi'].iloc[j+1]/self.data[self.name+'_mi'].iloc[j]
   
    
    
    
    def eliminate_imk(self):
        self.my_per_hour()
        for j in range(len(self.data)):
            try:
                a = self.data[self.name+'_mi_ratio'].iloc[j]
                if a >2:
                    self.data = self.data.copy()
                    self.incomplete_mk(j)
                    j = j+1
                else:
                    continue
            except:
                continue

    def DMY_interpolation(self):
        self.eliminate_imk()
        d1=self.data[[self.name+'_r','dim']].dropna()   
        # d2 = self.data[[self.name,'dim']].dropna()
        b = int(max(self.data['dim']))
        a = int(min(self.data['dim']))
        xnew = np.arange(a+1, b+1,1)
        df = pd.DataFrame(xnew)
        df = df.rename(columns = {0:'dim'})
        df['lactation_id'] = self.data['lactation_id'].iloc[0]
        fr = interpolate.interp1d(d1['dim'],np.cumsum(d1[self.name+'_r']),kind ='linear')
        ynew1 = fr(xnew)
        ynew1 = pd.DataFrame(ynew1)
        temp1 = pd.DataFrame([0]).T
        dg = pd.concat([temp1,ynew1],axis=0,ignore_index=True)
        dg[self.name+'_r'] = dg[0].shift(-1)-dg[0]
        dg.dropna(inplace = True)
        df[self.name+'_r']= dg[self.name+'_r']        
        self.data_in = df
        
        
        
        
        
        
        
        
        