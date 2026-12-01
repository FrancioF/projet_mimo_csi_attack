# experiments.py

import pandas as pd

from simulation import MIMOSimulation
from config import CONFIG


def run_scenario(
    config,
    scenario
):

    # Separate simulator for each scenario.
    # Same seed enables reproducible comparisons.

    simulator = MIMOSimulation(
        config
    )

    results = []

    for snr_db in config.snr_db_values:

        for trial in range(
            config.n_trials_per_snr
        ):

            result = (
                simulator.simulate_transmission(
                    snr_db=snr_db,
                    scenario=scenario
                )
            )

            result["Trial"] = trial

            results.append(result)

    return pd.DataFrame(results)


def run_all_experiments(
    config=CONFIG
):

    config.output_dir.mkdir(
        parents=True,
        exist_ok=True
    )

    scenarios = [
        "NORMAL",
        "ATTACK",
        "PROTECTED"
    ]

    all_results = []

    for scenario in scenarios:

        print(
            f"Running scenario: {scenario}"
        )

        scenario_results = (
            run_scenario(
                config,
                scenario
            )
        )

        all_results.append(
            scenario_results
        )

        filename = (
            config.output_dir /
            f"{scenario.lower()}_results.csv"
        )

        scenario_results.to_csv(
            filename,
            index=False
        )

        print(
            f"Saved: {filename}"
        )

    combined_results = (
        pd.concat(
            all_results,
            ignore_index=True
        )
    )

    combined_file = (
        config.output_dir /
        "all_results.csv"
    )

    combined_results.to_csv(
        combined_file,
        index=False
    )

    print(
        f"\nAll results saved to: {combined_file}"
    )

    return combined_results


if __name__ == "__main__":

    results = run_all_experiments(
        CONFIG
    )

    print("\nSimulation completed.")

    print(
        results.head()
    )