
    
  
import numpy as np
from config import CFG
def lower_cusum(discrepancy,delta=None):
    delta=CFG.cusum_delta if delta is None else delta
    d=np.asarray(discrepancy,dtype=float); s=np.zeros_like(d)
    for k in range(1,len(d)): s[k]=max(0,s[k-1]-d[k]-delta)
    return s
def detect(cusum,threshold): return np.asarray(cusum)>threshold
def calibrate_threshold(normal_runs,target=.01):
    maxima=np.asarray([np.max(x) for x in normal_runs])
    return float(np.quantile(maxima,1-target))

