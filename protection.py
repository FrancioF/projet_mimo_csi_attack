import numpy as np
def protected_cqi(report,alarms,reference=None):
    c=np.asarray(report).copy(); a=np.asarray(alarms,dtype=bool)
    if reference is not None: c[a]=np.asarray(reference)[a]
    else: c[a]=np.minimum(15,c[a]+2)
    return c

