
    
  
import numpy as np
from config import CFG
def sinr_to_cqi(sinr_db):
    return np.clip(np.round((np.asarray(sinr_db)+6)/2),0,15).astype(int)
def generate_cqi(sinr_db,rng=None):
    rng=rng or np.random.default_rng(CFG.seed)
    ref=sinr_to_cqi(sinr_db+rng.normal(0,CFG.cqi_noise_std_db,len(sinr_db)))
    report=sinr_to_cqi(sinr_db+rng.normal(0,CFG.cqi_noise_std_db,len(sinr_db)))
    return ref,report
def cqi_from_bler(bler,mcs,threshold_db):
    p=np.clip(np.asarray(bler,dtype=float),.005,.49)
    margin=1.5*np.log(np.maximum(.5/p-1,1e-8))
    est_sinr=np.asarray(threshold_db)+margin
    return sinr_to_cqi(est_sinr)

