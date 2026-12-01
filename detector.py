# detector.py

class CUSUMDetector:

    def __init__(
        self,
        baseline_confidence=0.90,
        drift=0.02,
        threshold=0.25
    ):

        self.baseline_confidence = (
            baseline_confidence
        )

        self.drift = drift

        self.threshold = threshold

        self.reset()

    def reset(self):

        self.cusum = 0.0

        self.alarm = False

        self.alarm_count = 0

    def update(
        self,
        confidence
    ):

        degradation = (
            self.baseline_confidence -
            confidence
        )

        self.cusum = max(
            0.0,
            self.cusum +
            degradation -
            self.drift
        )

        self.alarm = (
            self.cusum >
            self.threshold
        )

        if self.alarm:
            self.alarm_count += 1

        return {
            "degradation": degradation,
            "cusum": self.cusum,
            "alarm": self.alarm,
            "alarm_count": self.alarm_count
        }