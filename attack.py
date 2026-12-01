# attack.py

import numpy as np


class CSIAttack:

    def __init__(
        self,
        attenuation=0.70,
        confidence_bias=0.30
    ):

        self.attenuation = attenuation

        self.confidence_bias = (
            confidence_bias
        )

    def perturb_singular_values(
        self,
        estimated_values
    ):

        attacked_values = (
            estimated_values *
            self.attenuation
        )

        return attacked_values

    def perturb_confidence(
        self,
        confidence
    ):

        attacked_confidence = (
            confidence -
            self.confidence_bias
        )

        return float(
            np.clip(
                attacked_confidence,
                0.0,
                1.0
            )
        )

    def apply(
        self,
        estimated_values,
        confidence
    ):

        attacked_values = (
            self.perturb_singular_values(
                estimated_values
            )
        )

        attacked_confidence = (
            self.perturb_confidence(
                confidence
            )
        )

        return (
            attacked_values,
            attacked_confidence
        )