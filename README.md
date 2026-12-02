Simulation MIMO/CSI — CQI Downgrade (academic abstraction)
Install: pip install -r requirements.txt
python3 -m venv .venv
source .venv/bin/activate
Run: python experiments.py then python analysis.py.
The model is an abstract simulation, not a 3GPP-compliant PHY or real radio attack.
Modules: config, channel, csi, link_adaptation, transmission, attack, detector, protection, simulation, experiments, analysis.
The CQI mapping, MCS thresholds, BLER curve, rank policy, throughput are illustrative. The attack only subtracts a configured amount from a numeric CQI vector. Protection is oracle-assisted by the simulated reference CQI, therefore idealized and not directly deployable.
