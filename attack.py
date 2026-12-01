
    
  
import numpy as np
from config import CFG
def apply_cqi_downgrade(report,scenario):
    x=np.asarray(report).copy()
    if scenario=="attack":
        x[CFG.attack_start:CFG.attack_end]=np.maximum(0,x[CFG.attack_start:CFG.attack_end]-CFG.attack_cqi_drop)
    return x

