import numpy as np, pandas as pd
from config import CFG
from channel import generate_channel
from csi import generate_cqi,cqi_from_bler
from link_adaptation import cqi_to_mcs,mcs_to_threshold,select_rank
from transmission import block_error_probability,measure_bler,performance
from attack import apply_cqi_downgrade
from detector import lower_cusum,detect
from protection import protected_cqi
def simulate(scenario,seed=None,threshold=8,protection=False):
    rng=np.random.default_rng(CFG.seed if seed is None else seed)
    sinr,sv=generate_channel(CFG.n_slots,scenario,rng)
    ref,raw=generate_cqi(sinr,rng); report=apply_cqi_downgrade(raw,scenario)
    mcs=cqi_to_mcs(report); mth=mcs_to_threshold(mcs)
    p=block_error_probability(sinr,mth); bler=measure_bler(p,rng)
    expected=cqi_from_bler(bler,mcs,mth); d=report-expected
    cs=lower_cusum(d); alarm=detect(cs,threshold)
    policy_cqi=protected_cqi(report,alarm,ref) if protection else report
    rank=select_rank(policy_cqi,sv); thr,cap=performance(sinr,mcs,rank,bler)
    return pd.DataFrame({"Scenario":scenario,"Slot":np.arange(len(sinr)),"SINR_dB":sinr,
        "CQI_reference":ref,"CQI_reported_raw":raw,"CQI_reported":report,
        "CQI_expected_from_BLER":expected,"Discrepancy_d":d,"MCS":mcs,
        "MCS_threshold_dB":mth,"BLER":bler,"CUSUM":cs,"Alarm":alarm,
        "Rank":rank,"Throughput_proxy":thr,"Capacity_proxy_bpsHz":cap,"Protected":protection})

