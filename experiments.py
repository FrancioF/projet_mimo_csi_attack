
    
  
import os,json,numpy as np,pandas as pd
from config import CFG,SCENARIOS
from simulation import simulate
from detector import calibrate_threshold,lower_cusum
from channel import generate_channel
from csi import generate_cqi,cqi_from_bler
from link_adaptation import cqi_to_mcs,mcs_to_threshold
from transmission import block_error_probability,measure_bler
def run_experiments():
    os.makedirs(CFG.output_dir,exist_ok=True); runs=[]
    for i in range(CFG.calibration_runs):
        rng=np.random.default_rng(CFG.seed+1000+i)
        sinr,_=generate_channel(CFG.n_slots,"normal",rng); _,cqi=generate_cqi(sinr,rng)
        mcs=cqi_to_mcs(cqi); th=mcs_to_threshold(mcs); p=block_error_probability(sinr,th)
        bler=measure_bler(p,rng); exp=cqi_from_bler(bler,mcs,th)
        runs.append(lower_cusum(cqi-exp))
    h=calibrate_threshold(runs)
    with open(os.path.join(CFG.output_dir,"detector_threshold.json"),"w") as f:
        json.dump({"threshold":h,"target_false_alarm_rate":.01,"calibration_runs":CFG.calibration_runs},f,indent=2)
    datasets=[]
    for i,s in enumerate(SCENARIOS):
        d=simulate(s,CFG.seed+i,h,False); d.to_csv(f"{CFG.output_dir}/{s}_results.csv",index=False); datasets.append(d)
        if s=="attack":
            dp=simulate(s,CFG.seed+i,h,True); dp.to_csv(f"{CFG.output_dir}/attack_protected_results.csv",index=False); datasets.append(dp)
    all_df=pd.concat(datasets,ignore_index=True); all_df.to_csv(f"{CFG.output_dir}/all_results.csv",index=False)
    summary=all_df.groupby(["Scenario","Protected"]).agg(CQI_mean=("CQI_reported","mean"),CQI_expected_mean=("CQI_expected_from_BLER","mean"),BLER_mean=("BLER","mean"),Alarm_rate=("Alarm","mean"),Rank_mean=("Rank","mean"),Throughput_proxy_mean=("Throughput_proxy","mean"),Capacity_proxy_mean=("Capacity_proxy_bpsHz","mean")).reset_index()
    summary.to_csv(f"{CFG.output_dir}/summary.csv",index=False)
    print(f"Threshold h={h:.3f}\n",summary.to_string(index=False))
    return all_df,summary,h
if __name__=="__main__": run_experiments()

