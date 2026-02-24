#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Tue Jul 29 15:14:49 2025

@author: ahager
"""

import pandas as pd
import numpy as np

f = '/Users/ahager/Desktop/UummannaqDisko/HadleyEN4.2.2/Hadley_CTD_Locations.csv'
st = 1990
nd = 2016

df = pd.read_csv(f)

yvec = np.arange(st,nd,1)

pre07 = 0
post07 = 0
for i in np.arange(len(yvec)):
    condensed_df = df[df['Year'] == yvec[i]]
    if condensed_df.shape[0] != 0:
        fname = f"year_{yvec[i]}.csv"
        condensed_df.to_csv(fname,index=False)
        if yvec[i] < 2007:
            pre07 = pre07 + condensed_df.shape[0]
        else :
            post07 = post07 + condensed_df.shape[0]
    
    
    