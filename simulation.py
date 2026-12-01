# simulation.py

import numpy as np

from channel import MIMOChannel
from csi import CSIProcessor
from link_adaptation import LinkAdaptation
from transmission import TransmissionModel
from attack import CSIAttack
from detector import CUSUMDetector
from protection import RankProtection


class MIMOSimulation:

    def __init__(self, config):

        self.config = config

        self.rng = np.random.default_rng(
            config.seed
        )

        self.channel = MIMOChannel(
            n_tx=config.n_tx,
            n_rx=config.n_rx,
            rng=self.rng
        )

        self.csi_processor = CSIProcessor(
            estimation_noise_std=(
                config.csi_estimation_noise_std
            )
        )

        self.link_adaptation = LinkAdaptation(
            rank_thresholds=(
                config.rank_thresholds
            ),
            mcs_thresholds_db=(
                config.mcs_thresholds_db
            ),
            spectral_efficiencies=(
                config.spectral_efficiencies
            ),
            min_rank=config.min_rank
        )

        self.transmission = TransmissionModel(
            bandwidth_hz=config.bandwidth_hz
        )

        self.attack = CSIAttack(
            attenuation=(
                config.singular_value_attenuation
            ),
            confidence_bias=(
                config.csi_confidence_attack_bias
            )
        )

        self.detector = CUSUMDetector(
            baseline_confidence=(
                config.normal_csi_confidence_mean
            ),
            drift=config.cusum_drift,
            threshold=config.cusum_threshold
        )

        self.protection = RankProtection(
            enabled=(
                config.protected_rank_enabled
            ),
            use_reference_rank=(
                config.use_reference_rank
            )
        )

    def reset_detector(self):

        self.detector.reset()

    def simulate_transmission(
        self,
        snr_db,
        scenario
    ):

        scenario = scenario.upper()

        if scenario not in [
            "NORMAL",
            "ATTACK",
            "PROTECTED"
        ]:

            raise ValueError(
                "Scenario must be NORMAL, ATTACK or PROTECTED"
            )

        # ----------------------------------
        # 1. Generate MIMO channel
        # ----------------------------------

        H = self.channel.generate()

        true_singular_values = (
            self.channel.singular_values(H)
        )

        true_rank = self.channel.rank(H)

        # ----------------------------------
        # 2. Estimate CSI
        # ----------------------------------

        estimated_values = (
            self.csi_processor
            .estimate_singular_values(
                true_singular_values,
                self.rng
            )
        )

        normal_confidence = (
            self.csi_processor
            .generate_confidence(
                mean=(
                    self.config
                    .normal_csi_confidence_mean
                ),
                std=(
                    self.config
                    .normal_csi_confidence_std
                ),
                rng=self.rng
            )
        )

        # ----------------------------------
        # 3. Reference rank
        # ----------------------------------

        reference_rank = (
            self.link_adaptation.select_rank(
                snr_db,
                true_singular_values
            )
        )

        # ----------------------------------
        # 4. Scenario
        # ----------------------------------

        attacked = (
            scenario in [
                "ATTACK",
                "PROTECTED"
            ]
            and self.config.attack_enabled
        )

        if attacked:

            used_values, used_confidence = (
                self.attack.apply(
                    estimated_values,
                    normal_confidence
                )
            )

        else:

            used_values = estimated_values

            used_confidence = (
                normal_confidence
            )

        # ----------------------------------
        # 5. Select rank from CSI
        # ----------------------------------

        observed_rank = (
            self.link_adaptation.select_rank(
                snr_db,
                used_values
            )
        )

        # ----------------------------------
        # 6. CUSUM detector
        # ----------------------------------

        detection = (
            self.detector.update(
                used_confidence
            )
        )

        alarm = detection["alarm"]

        # ----------------------------------
        # 7. Protection
        # ----------------------------------

        if scenario == "PROTECTED":

            final_rank = (
                self.protection.apply(
                    observed_rank=(
                        observed_rank
                    ),
                    reference_rank=(
                        reference_rank
                    ),
                    alarm=alarm
                )
            )

        else:

            final_rank = observed_rank

        # ----------------------------------
        # 8. Effective SNR
        # ----------------------------------

        effective_snr_db = (
            self.csi_processor
            .calculate_effective_snr_db(
                snr_db,
                true_singular_values,
                final_rank
            )
        )

        # ----------------------------------
        # 9. Select MCS
        # ----------------------------------

        mcs_index = (
            self.link_adaptation
            .select_mcs(
                effective_snr_db
            )
        )

        spectral_efficiency = (
            self.link_adaptation
            .get_spectral_efficiency(
                mcs_index
            )
        )

        mcs_threshold_db = (
            self.config
            .mcs_thresholds_db[
                mcs_index
            ]
        )

        # ----------------------------------
        # 10. Capacity
        # ----------------------------------

        capacity = (
            self.transmission
            .calculate_capacity(
                snr_db,
                true_singular_values,
                final_rank
            )
        )

        # ----------------------------------
        # 11. BLER
        # ----------------------------------

        bler = (
            self.transmission
            .calculate_bler(
                effective_snr_db,
                mcs_threshold_db
            )
        )

        # ----------------------------------
        # 12. Throughput
        # ----------------------------------

        throughput_bps = (
            self.transmission
            .calculate_throughput(
                spectral_efficiency=(
                    spectral_efficiency
                ),
                rank=final_rank,
                bler=bler
            )
        )

        throughput_mbps = (
            self.transmission
            .calculate_throughput_mbps(
                throughput_bps
            )
        )

        # ----------------------------------
        # 13. Protection status
        # ----------------------------------

        protection_status = (
            self.protection
            .get_protection_status(
                alarm
            )
            if scenario == "PROTECTED"
            else "NOT_APPLIED"
        )

        # ----------------------------------
        # 14. Return result
        # ----------------------------------

        return {

            "Scenario": scenario,

            "SNR_dB": snr_db,

            "True_Rank": true_rank,

            "Reference_Rank": (
                reference_rank
            ),

            "Observed_Rank": (
                observed_rank
            ),

            "Final_Rank": (
                final_rank
            ),

            "CSI_Confidence": (
                used_confidence
            ),

            "CUSUM": (
                detection["cusum"]
            ),

            "Alarm": (
                alarm
            ),

            "MCS": (
                mcs_index
            ),

            "Spectral_Efficiency": (
                spectral_efficiency
            ),

            "Effective_SNR_dB": (
                effective_snr_db
            ),

            "Capacity_bps_hz": (
                capacity
            ),

            "BLER": (
                bler
            ),

            "Throughput_Mbps": (
                throughput_mbps
            ),

            "Protection_Status": (
                protection_status
            )
        }