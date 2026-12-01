# transmission.py

import numpy as np


class TransmissionModel:

    def __init__(self, bandwidth_hz):

        self.bandwidth_hz = bandwidth_hz

    def calculate_capacity(
        self,
        snr_db,
        singular_values,
        rank
    ):

        if rank <= 0:
            return 0.0

        snr_linear = 10 ** (
            snr_db / 10
        )

        selected_values = (
            singular_values[:rank]
        )

        capacity = np.sum(
            np.log2(
                1 +
                (
                    snr_linear / rank
                ) *
                selected_values ** 2
            )
        )

        return float(capacity)

    def calculate_bler(
    self,
    effective_snr_db,
    mcs_threshold_db
    ):

    # A 3 dB margin above the MCS threshold,
    # the BLER is approximately 12%.

        margin = (
            effective_snr_db -
            mcs_threshold_db -
            3.0
        )

        bler = 1 / (
            1 + np.exp(
                margin / 1.5
            )
        )

        return float(
            np.clip(
                bler,
                0.0,
                1.0
            )
        )

    def calculate_throughput(
        self,
        spectral_efficiency,
        rank,
        bler
    ):

        throughput = (
            self.bandwidth_hz *
            spectral_efficiency *
            rank *
            (1 - bler)
        )

        return float(
            throughput
        )

    def calculate_throughput_mbps(
        self,
        throughput_bps
    ):

        return throughput_bps / 1e6