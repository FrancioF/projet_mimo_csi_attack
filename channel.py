# channel.py

import numpy as np


class MIMOChannel:

    def __init__(self, n_tx, n_rx, rng):

        self.n_tx = n_tx
        self.n_rx = n_rx
        self.rng = rng

    def generate(self):

        real = self.rng.normal(
            0,
            1,
            size=(self.n_rx, self.n_tx)
        )

        imag = self.rng.normal(
            0,
            1,
            size=(self.n_rx, self.n_tx)
        )

        H = (real + 1j * imag) / np.sqrt(2)

        return H

    def singular_values(self, H):

        singular_values = np.linalg.svd(
            H,
            compute_uv=False
        )

        return singular_values

    def rank(self, H, tolerance=None):

        if tolerance is None:
            tolerance = 1e-10

        return np.linalg.matrix_rank(
            H,
            tol=tolerance
        )