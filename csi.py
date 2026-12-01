# csi.py

import numpy as np


class CSIProcessor:

    def __init__(self, estimation_noise_std=0.08):

        self.estimation_noise_std = estimation_noise_std

    @staticmethod
    def snr_db_to_linear(snr_db):

        return 10 ** (snr_db / 10)

    @staticmethod
    def snr_linear_to_db(snr_linear):

        snr_linear = max(snr_linear, 1e-12)

        return 10 * np.log10(snr_linear)

    def estimate_singular_values(
        self,
        singular_values,
        rng
    ):

        noise = rng.normal(
            loc=0.0,
            scale=self.estimation_noise_std,
            size=len(singular_values)
        )

        estimated_values = singular_values * (1 + noise)

        estimated_values = np.maximum(
            estimated_values,
            1e-8
        )

        return estimated_values

    def calculate_effective_snr(
        self,
        snr_db,
        singular_values,
        rank
    ):

        snr_linear = self.snr_db_to_linear(snr_db)

        if rank <= 0:
            return 0.0

        selected_values = singular_values[:rank]

        channel_gain = np.mean(
            selected_values ** 2
        )

        effective_snr = (
            snr_linear * channel_gain
        )

        return effective_snr

    def calculate_effective_snr_db(
        self,
        snr_db,
        singular_values,
        rank
    ):

        effective_snr = self.calculate_effective_snr(
            snr_db,
            singular_values,
            rank
        )

        return self.snr_linear_to_db(
            effective_snr
        )

    @staticmethod
    def generate_confidence(
        mean,
        std,
        rng
    ):

        confidence = rng.normal(
            loc=mean,
            scale=std
        )

        return float(
            np.clip(confidence, 0.0, 1.0)
        )

    @staticmethod
    def calculate_csi_error(
        true_values,
        estimated_values
    ):

        true_values = np.asarray(true_values)

        estimated_values = np.asarray(
            estimated_values
        )

        denominator = np.linalg.norm(
            true_values
        )

        if denominator == 0:
            return 0.0

        error = (
            np.linalg.norm(
                true_values - estimated_values
            ) / denominator
        )

        return float(error)