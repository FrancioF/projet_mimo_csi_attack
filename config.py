# config.py

from dataclasses import dataclass, field
from pathlib import Path


@dataclass
class SimulationConfig:

    # -----------------------------
    # Reproducibility
    # -----------------------------
    seed: int = 42

    # -----------------------------
    # MIMO configuration
    # -----------------------------
    n_tx: int = 4
    n_rx: int = 4

    # -----------------------------
    # SNR configuration
    # -----------------------------
    snr_db_values: list = field(
        default_factory=lambda: list(range(-5, 26, 5))
    )

    # -----------------------------
    # Monte Carlo simulation
    # -----------------------------
    n_trials_per_snr: int = 300

    # -----------------------------
    # CSI estimation
    # -----------------------------
    csi_estimation_noise_std: float = 0.08

    # CSI confidence
    normal_csi_confidence_mean: float = 0.90
    normal_csi_confidence_std: float = 0.05

    attacked_csi_confidence_mean: float = 0.60
    attacked_csi_confidence_std: float = 0.05

    # -----------------------------
    # Attack parameters
    # -----------------------------
    attack_enabled: bool = True

    # Attenuation applied to reported singular values
    singular_value_attenuation: float = 0.70

    # Confidence degradation
    csi_confidence_attack_bias: float = 0.30

    # -----------------------------
    # Link adaptation
    # -----------------------------
    min_rank: int = 1

    # Thresholds for rank selection
    rank_thresholds: list = field(
        default_factory=lambda: [1.0, 2.0, 4.0, 8.0]
    )

    # -----------------------------
    # MCS configuration
    # -----------------------------
    mcs_thresholds_db: list = field(
        default_factory=lambda: [
            -5.0,
            0.0,
            5.0,
            10.0,
            15.0,
            20.0,
            25.0
        ]
    )

    spectral_efficiencies: list = field(
        default_factory=lambda: [
            0.5,
            1.0,
            2.0,
            3.0,
            4.0,
            5.0,
            6.0
        ]
    )

    # -----------------------------
    # Transmission
    # -----------------------------
    bandwidth_hz: float = 20e6

    # -----------------------------
    # CUSUM detector
    # -----------------------------
    cusum_drift: float = 0.02
    cusum_threshold: float = 0.25

    # -----------------------------
    # Protection
    # -----------------------------
    protected_rank_enabled: bool = True

    # Ideal reference-rank recovery:
    # This is an upper-bound simulation assumption.
    use_reference_rank: bool = True

    # -----------------------------
    # Output
    # -----------------------------
    output_dir: Path = Path("results")


CONFIG = SimulationConfig()