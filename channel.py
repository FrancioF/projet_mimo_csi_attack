
    
  
import numpy as np
from config import CFG
def generate_channel(n_slots=None,scenario="normal",rng=None):
    rng=rng or np.random.default_rng(CFG.seed); n=n_slots or CFG.n_slots
    sinr=np.full(n,CFG.baseline_sinr_db,dtype=float)
    if scenario=="poor_coverage":
        sinr[CFG.attack_start:CFG.attack_end]=3
        sinr+=rng.normal(0,CFG.channel_noise_std_db,n)
    elif scenario=="interference":
        sinr[CFG.attack_start:CFG.attack_end]=5
        sinr+=rng.normal(0,CFG.interference_noise_std_db,n)
    elif scenario in ("normal","attack"):
        sinr+=rng.normal(0,CFG.channel_noise_std_db,n)
    else: raise ValueError("Unknown scenario: "+scenario)
    h=(rng.normal(size=(n,CFG.n_rx,CFG.n_tx))+1j*rng.normal(size=(n,CFG.n_rx,CFG.n_tx)))/np.sqrt(2)
    sv=np.linalg.svd(h,compute_uv=False); sv=sv/np.maximum(sv[:,:1],1e-12)
    return sinr,sv

