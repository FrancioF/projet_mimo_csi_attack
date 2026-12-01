# protection.py


class RankProtection:

    def __init__(
        self,
        enabled=True,
        use_reference_rank=True
    ):

        self.enabled = enabled

        self.use_reference_rank = (
            use_reference_rank
        )

    def apply(
        self,
        observed_rank,
        reference_rank,
        alarm
    ):

        if not self.enabled:
            return observed_rank

        if not alarm:
            return observed_rank

        if not self.use_reference_rank:
            return observed_rank

        protected_rank = max(
            observed_rank,
            reference_rank
        )

        return protected_rank

    def get_protection_status(
        self,
        alarm
    ):

        if alarm and self.enabled:
            return "PROTECTED"

        return "NORMAL"