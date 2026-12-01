from dataclasses import dataclass
@dataclass
class Config:
    seed:int=42; n_slots:int=1000; blocks_per_slot:int=100
    n_tx:int=4; n_rx:int=4; baseline_sinr_db:float=18.0
    attack_start:int=300; attack_end:int=700; cqi_noise_std_db:float=0.5
    channel_noise_std_db:float=1.0; interference_noise_std_db:float=1.5
    attack_cqi_drop:int=5; cusum_delta:float=0.30
    target_false_alarm_rate:float=0.01; calibration_runs:int=60
    rank_max:int=4; rank_min:int=1; output_dir:str="results"
CFG=Config()
SCENARIOS=("normal","poor_coverage","interference","attack")