# analysis.py

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from pathlib import Path


RESULTS_DIR = Path("results")


def load_results():

    file_path = (
        RESULTS_DIR /
        "all_results.csv"
    )

    if not file_path.exists():

        raise FileNotFoundError(
            "Run experiments.py before analysis.py"
        )

    return pd.read_csv(
        file_path
    )


# =====================================
# 1. Summary statistics
# =====================================

def generate_summary(
    results
):

    metrics = [
        "Observed_Rank",
        "Final_Rank",
        "CSI_Confidence",
        "Capacity_bps_hz",
        "Throughput_Mbps",
        "BLER",
        "Effective_SNR_dB"
    ]

    summary = (
        results
        .groupby("Scenario")[metrics]
        .mean()
        .reset_index()
    )

    summary_file = (
        RESULTS_DIR /
        "summary.csv"
    )

    summary.to_csv(
        summary_file,
        index=False
    )

    print("\nSummary statistics:")

    print(summary)

    return summary


# =====================================
# 2. Group by SNR
# =====================================

def generate_snr_summary(
    results
):

    metrics = [
        "Observed_Rank",
        "Final_Rank",
        "CSI_Confidence",
        "Capacity_bps_hz",
        "Throughput_Mbps",
        "BLER"
    ]

    summary = (
        results
        .groupby(
            [
                "Scenario",
                "SNR_dB"
            ]
        )[metrics]
        .mean()
        .reset_index()
    )

    summary.to_csv(
        RESULTS_DIR /
        "snr_summary.csv",
        index=False
    )

    return summary


# =====================================
# 3. Plot rank versus SNR
# =====================================

def plot_rank(
    results
):

    summary = (
        results
        .groupby(
            [
                "Scenario",
                "SNR_dB"
            ]
        )["Final_Rank"]
        .mean()
        .reset_index()
    )

    plt.figure(
        figsize=(9, 6)
    )

    for scenario in (
        summary["Scenario"].unique()
    ):

        data = (
            summary[
                summary["Scenario"] ==
                scenario
            ]
        )

        plt.plot(
            data["SNR_dB"],
            data["Final_Rank"],
            marker="o",
            label=scenario
        )

    plt.xlabel(
        "SNR (dB)"
    )

    plt.ylabel(
        "Average MIMO rank"
    )

    plt.title(
        "MIMO Rank versus SNR"
    )

    plt.grid(
        True
    )

    plt.legend()

    plt.tight_layout()

    plt.savefig(
        RESULTS_DIR /
        "rank_vs_snr.png",
        dpi=300
    )

    plt.close()


# =====================================
# 4. Plot capacity
# =====================================

def plot_capacity(
    results
):

    summary = (
        results
        .groupby(
            [
                "Scenario",
                "SNR_dB"
            ]
        )["Capacity_bps_hz"]
        .mean()
        .reset_index()
    )

    plt.figure(
        figsize=(9, 6)
    )

    for scenario in (
        summary["Scenario"].unique()
    ):

        data = (
            summary[
                summary["Scenario"] ==
                scenario
            ]
        )

        plt.plot(
            data["SNR_dB"],
            data["Capacity_bps_hz"],
            marker="o",
            label=scenario
        )

    plt.xlabel(
        "SNR (dB)"
    )

    plt.ylabel(
        "Capacity (bit/s/Hz)"
    )

    plt.title(
        "MIMO Capacity versus SNR"
    )

    plt.grid(
        True
    )

    plt.legend()

    plt.tight_layout()

    plt.savefig(
        RESULTS_DIR /
        "capacity_vs_snr.png",
        dpi=300
    )

    plt.close()


# =====================================
# 5. Plot throughput
# =====================================

def plot_throughput(
    results
):

    summary = (
        results
        .groupby(
            [
                "Scenario",
                "SNR_dB"
            ]
        )["Throughput_Mbps"]
        .mean()
        .reset_index()
    )

    plt.figure(
        figsize=(9, 6)
    )

    for scenario in (
        summary["Scenario"].unique()
    ):

        data = (
            summary[
                summary["Scenario"] ==
                scenario
            ]
        )

        plt.plot(
            data["SNR_dB"],
            data["Throughput_Mbps"],
            marker="o",
            label=scenario
        )

    plt.xlabel(
        "SNR (dB)"
    )

    plt.ylabel(
        "Throughput (Mbps)"
    )

    plt.title(
        "Throughput versus SNR"
    )

    plt.grid(
        True
    )

    plt.legend()

    plt.tight_layout()

    plt.savefig(
        RESULTS_DIR /
        "throughput_vs_snr.png",
        dpi=300
    )

    plt.close()


# =====================================
# 6. Plot BLER
# =====================================

def plot_bler(
    results
):

    summary = (
        results
        .groupby(
            [
                "Scenario",
                "SNR_dB"
            ]
        )["BLER"]
        .mean()
        .reset_index()
    )

    plt.figure(
        figsize=(9, 6)
    )

    for scenario in (
        summary["Scenario"].unique()
    ):

        data = (
            summary[
                summary["Scenario"] ==
                scenario
            ]
        )

        plt.plot(
            data["SNR_dB"],
            data["BLER"],
            marker="o",
            label=scenario
        )

    plt.xlabel(
        "SNR (dB)"
    )

    plt.ylabel(
        "Average BLER"
    )

    plt.title(
        "BLER versus SNR"
    )

    plt.grid(
        True
    )

    plt.legend()

    plt.tight_layout()

    plt.savefig(
        RESULTS_DIR /
        "bler_vs_snr.png",
        dpi=300
    )

    plt.close()


# =====================================
# 7. Detector metrics
# =====================================

def calculate_detection_metrics(
    results
):

    normal = (
        results[
            results["Scenario"] ==
            "NORMAL"
        ]
    )

    attacked = (
        results[
            results["Scenario"] ==
            "ATTACK"
        ]
    )

    # Ground truth

    y_true = np.concatenate([
        np.zeros(len(normal)),
        np.ones(len(attacked))
    ])

    # Detector prediction

    y_pred = np.concatenate([
        normal["Alarm"].astype(int),
        attacked["Alarm"].astype(int)
    ])

    # Confusion matrix

    TN = np.sum(
        (y_true == 0) &
        (y_pred == 0)
    )

    FP = np.sum(
        (y_true == 0) &
        (y_pred == 1)
    )

    FN = np.sum(
        (y_true == 1) &
        (y_pred == 0)
    )

    TP = np.sum(
        (y_true == 1) &
        (y_pred == 1)
    )

    # Metrics

    accuracy = (
        (TP + TN) /
        max(
            TP + TN + FP + FN,
            1
        )
    )

    precision = (
        TP /
        max(
            TP + FP,
            1
        )
    )

    recall = (
        TP /
        max(
            TP + FN,
            1
        )
    )

    f1 = (
        2 * precision * recall /
        max(
            precision + recall,
            1e-12
        )
    )

    false_alarm_rate = (
        FP /
        max(
            FP + TN,
            1
        )
    )

    metrics = {

        "TN": int(TN),

        "FP": int(FP),

        "FN": int(FN),

        "TP": int(TP),

        "Accuracy": float(
            accuracy
        ),

        "Precision": float(
            precision
        ),

        "Recall": float(
            recall
        ),

        "F1": float(
            f1
        ),

        "False_Alarm_Rate": float(
            false_alarm_rate
        )
    }

    metrics_df = pd.DataFrame(
        [metrics]
    )

    metrics_df.to_csv(
        RESULTS_DIR /
        "detection_metrics.csv",
        index=False
    )

    print("\nDetection metrics:")

    print(metrics_df)

    return metrics


# =====================================
# 8. Confusion matrix
# =====================================

def plot_confusion_matrix(
    metrics
):

    matrix = np.array([
        [
            metrics["TN"],
            metrics["FP"]
        ],
        [
            metrics["FN"],
            metrics["TP"]
        ]
    ])

    plt.figure(
        figsize=(6, 5)
    )

    plt.imshow(
        matrix
    )

    plt.colorbar()

    plt.xticks(
        [0, 1],
        ["Normal", "Attack"]
    )

    plt.yticks(
        [0, 1],
        ["Normal", "Attack"]
    )

    plt.xlabel(
        "Predicted"
    )

    plt.ylabel(
        "Actual"
    )

    plt.title(
        "Confusion Matrix"
    )

    for i in range(2):

        for j in range(2):

            plt.text(
                j,
                i,
                str(matrix[i, j]),
                ha="center",
                va="center"
            )

    plt.tight_layout()

    plt.savefig(
        RESULTS_DIR /
        "confusion_matrix.png",
        dpi=300
    )

    plt.close()


# =====================================
# 9. Protection analysis
# =====================================

def analyze_protection(
    results
):

    attack = (
        results[
            results["Scenario"] ==
            "ATTACK"
        ]
    )

    protected = (
        results[
            results["Scenario"] ==
            "PROTECTED"
        ]
    )

    comparison = pd.DataFrame({

        "Metric": [
            "Rank",
            "Capacity",
            "Throughput",
            "BLER"
        ],

        "Attack": [
            attack["Final_Rank"].mean(),
            attack["Capacity_bps_hz"].mean(),
            attack["Throughput_Mbps"].mean(),
            attack["BLER"].mean()
        ],

        "Protected": [
            protected["Final_Rank"].mean(),
            protected["Capacity_bps_hz"].mean(),
            protected["Throughput_Mbps"].mean(),
            protected["BLER"].mean()
        ]
    })

    comparison.to_csv(
        RESULTS_DIR /
        "protection_comparison.csv",
        index=False
    )

    print(
        "\nProtection comparison:"
    )

    print(
        comparison
    )

    return comparison


# =====================================
# 10. Main analysis
# =====================================

def run_analysis():

    RESULTS_DIR.mkdir(
        exist_ok=True
    )

    results = load_results()

    print(
        "\nLoaded simulation results:"
    )

    print(
        results.shape
    )

    print(
        results.head()
    )

    # Statistics

    summary = generate_summary(
        results
    )

    snr_summary = (
        generate_snr_summary(
            results
        )
    )

    # Plots

    plot_rank(
        results
    )

    plot_capacity(
        results
    )

    plot_throughput(
        results
    )

    plot_bler(
        results
    )

    # Detector

    metrics = (
        calculate_detection_metrics(
            results
        )
    )

    plot_confusion_matrix(
        metrics
    )

    # Protection

    protection_comparison = (
        analyze_protection(
            results
        )
    )

    print(
        "\nAnalysis completed."
    )

    print(
        "All figures and tables are saved in results/"
    )


if __name__ == "__main__":

    run_analysis()