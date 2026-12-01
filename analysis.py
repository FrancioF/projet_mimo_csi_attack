
    
  
import os,json,pandas as pd,matplotlib.pyplot as plt
from config import CFG,SCENARIOS
def analyze():
    out=CFG.output_dir; df=pd.read_csv(f"{out}/all_results.csv"); summary=pd.read_csv(f"{out}/summary.csv")
    fig,axs=plt.subplots(4,1,figsize=(12,10),sharex=True)
    for ax,s in zip(axs,SCENARIOS):
        d=df[(df.Scenario==s)&(~df.Protected)]
        ax.plot(d.Slot,d.CQI_reported,label="CQI rapporté"); ax.plot(d.Slot,d.CQI_expected_from_BLER,label="CQI estimé via BLER",alpha=.8)
        ax.set_title(s); ax.set_ylabel("CQI"); ax.grid(); ax.legend()
    axs[-1].set_xlabel("Slots"); fig.tight_layout(); fig.savefig(f"{out}/cqi_traces.png",dpi=220); plt.close(fig)
    fig,ax=plt.subplots(figsize=(11,5))
    for s in SCENARIOS:
        d=df[(df.Scenario==s)&(~df.Protected)]; ax.plot(d.Slot,d.BLER,label=s)
    ax.set(title="BLER observé par slot",xlabel="Slot",ylabel="BLER"); ax.grid(); ax.legend(); fig.tight_layout(); fig.savefig(f"{out}/bler_traces.png",dpi=220); plt.close(fig)
    h=json.load(open(f"{out}/detector_threshold.json"))["threshold"]
    fig,axs=plt.subplots(2,2,figsize=(12,8))
    for ax,s in zip(axs.flat,SCENARIOS):
        d=df[(df.Scenario==s)&(~df.Protected)]; ax.plot(d.Slot,d.CUSUM,label="CUSUM"); ax.axhline(h,ls="--",label=f"Seuil h={h:.2f}")
        ax.axvspan(CFG.attack_start,CFG.attack_end,alpha=.12); ax.set(title=s,xlabel="Slot",ylabel="S[k]"); ax.grid(); ax.legend()
    fig.tight_layout(); fig.savefig(f"{out}/cusum_traces.png",dpi=220); plt.close(fig)
    a=df[(df.Scenario=="attack")&(~df.Protected)]; y=((a.Slot>=CFG.attack_start)&(a.Slot<CFG.attack_end)).astype(int); p=a.Alarm.astype(int)
    tp=int(((y==1)&(p==1)).sum()); fp=int(((y==0)&(p==1)).sum()); fn=int(((y==1)&(p==0)).sum()); tn=int(((y==0)&(p==0)).sum())
    metrics={"TP":tp,"FP":fp,"FN":fn,"TN":tn,"precision":tp/(tp+fp) if tp+fp else 0,"recall":tp/(tp+fn) if tp+fn else 0,"false_alarm_rate":fp/(fp+tn) if fp+tn else 0,"accuracy":(tp+tn)/(tp+tn+fp+fn)}
    pd.DataFrame([metrics]).to_csv(f"{out}/detection_metrics.csv",index=False)
    for metric,name in [("BLER_mean","bler"),("Rank_mean","rank"),("Throughput_proxy_mean","throughput")]:
        s=summary.copy(); s["scenario_label"]=s.Scenario+s.Protected.map(lambda x:" (protection)" if x else "")
        fig,ax=plt.subplots(figsize=(9,4.5)); ax.bar(s.scenario_label,s[metric]); ax.set_ylabel(metric); ax.tick_params(axis="x",rotation=25); ax.grid(axis="y",alpha=.25); fig.tight_layout(); fig.savefig(f"{out}/summary_{name}.png",dpi=220); plt.close(fig)
    print("Detection metrics:",metrics); print(summary.to_string(index=False)); return metrics
if __name__=="__main__": analyze()

