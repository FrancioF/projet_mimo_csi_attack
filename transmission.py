
    
  
import numpy as np
from config import CFG
def block_error_probability(sinr,threshold):
    margin=np.asarray(sinr)-np.asarray(threshold)
    return np.clip(.5/(1+np.exp(np.clip(margin/1.5,-30,30))),0,.5)
def measure_bler(p,rng=None):
    rng=rng or np.random.default_rng(CFG.seed)
    return rng.binomial(CFG.blocks_per_slot,np.asarray(p))/CFG.blocks_per_slot
def performance(sinr,mcs,rank,bler):
    eff=np.maximum(.1,(np.asarray(mcs)+1)/2)
    throughput=eff*np.asarray(rank)*(1-np.asarray(bler))
    capacity=np.asarray(rank)*np.log2(1+10**(np.asarray(sinr)/10)/np.asarray(rank))
    return throughput,capacity

