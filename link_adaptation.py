# link_adaptation.py

import numpy as np


class LinkAdaptation:

    def __init__(
        self,
        rank_thresholds,
        mcs_thresholds_db,
        spectral_efficiencies,
        min_rank=1
    ):

        self.rank_thresholds = rank_thresholds

        self.mcs_thresholds_db = (
            mcs_thresholds_db
        )

        self.spectral_efficiencies = (
            spectral_efficiencies
        )

        self.min_rank = min_rank

    def select_rank(
    self,
    snr_db,
    singular_values
    ):

        snr_linear = 10 ** (
            snr_db / 10
        )

        quality = (
            snr_linear *
            singular_values ** 2
        )

        rank = 0

        max_rank = min(
            len(quality),
            len(self.rank_thresholds)
        )

        for i in range(max_rank):

            if quality[i] > self.rank_thresholds[i]:

                rank += 1

            else:

                break

        rank = max(
            self.min_rank,
            rank
        )

        rank = min(
            rank,
            len(singular_values)
        )

        return rank

    def select_mcs(
        self,
        effective_snr_db
    ):

        mcs_index = 0

        for i, threshold in enumerate(
            self.mcs_thresholds_db
        ):

            if effective_snr_db >= threshold:
                mcs_index = i

        mcs_index = min(
            mcs_index,
            len(self.spectral_efficiencies) - 1
        )

        return mcs_index

    def get_spectral_efficiency(
        self,
        mcs_index
    ):

        return self.spectral_efficiencies[
            mcs_index
        ]