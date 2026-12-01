import numpy as np
from config import CFG
def cqi_to_mcs(cqi): return np.clip(np.asarray(cqi,dtype=int),0,15)
def mcs_to_threshold(mcs): return -7+2*np.asarray(mcs,dtype=float)
def select_rank(cqi,sv):
    cr=np.where(cqi<5,1,np.where(cqi<9,2,np.where(cqi<12,3,4)))
    spatial=np.sum(sv>.22,axis=1)
    return np.clip(np.minimum(cr,spatial),CFG.rank_min,CFG.rank_max).astype(int)

