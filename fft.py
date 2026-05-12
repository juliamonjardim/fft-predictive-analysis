import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import tkinter as tk
from tkinter import messagebox

def generate_charts():
    try:
        folder = os.path.dirname(os.path.abspath(__file__))
        file = os.path.join(folder, "Merged_Data_Simulated.xlsx")

        df = pd.read_excel(file, sheet_name="Merged Data", index_col=0)
        df.columns = pd.to_datetime(df.columns)
        df = df.sort_index(axis=1)
        scores = {}

        for bin_idx, row in df.iterrows():
            x = np.arange(len(row))
            y = row.values.astype(float)
            slope = np.polyfit(x, y, 1)[0]
            health_score = slope * np.std(y)
            scores[bin_idx] = health_score

        worsening_bins = pd.Series(scores).sort_values(ascending=False)

        top_bins = worsening_bins.head(5).index

        plt.figure(figsize=(12, 6))

        for bin_name in top_bins:
            plt.plot(
                df.columns,
                df.loc[bin_name],
                marker='o',
                linewidth=2,
                label=str(bin_name)
            )

        plt.title("Top 5 Worsening FFT Bins", fontsize=16)
        plt.xlabel("Date", fontsize=14)
        plt.ylabel("Severity", fontsize=14)

        plt.xticks(rotation=45)
        plt.legend()

        plt.tight_layout()

        plt.savefig(
            os.path.join(folder, "linechart_worsening_bins.png"),
            dpi=300
        )

        plt.close()

        threshold = 30
        risks = {}

        for bin_idx, row in df.iterrows():
            x = np.arange(len(row))
            y = row.values.astype(float)
            coef = np.polyfit(x, y, 1)
            future_x = np.arange(len(row), len(row) + 7)
            future = np.polyval(coef, future_x)
            risk_score = max(future) / threshold

            if risk_score > 0:
                risks[str(bin_idx)] = risk_score * 100

        risk_series = pd.Series(risks).sort_values(ascending=False)

        top5 = risk_series.head(5)

        plt.figure(figsize=(12, 7))

        bars = plt.bar(top5.index, top5.values)

        plt.title(
            "Top 5 FFT Bins with Highest Predicted Risk",
            fontsize=16
        )

        plt.xlabel("Bin", fontsize=14)
        plt.ylabel("Risk Score (%)", fontsize=14)

        plt.xticks(rotation=45)

        for bar in bars:

            height = bar.get_height()

            plt.text(
                bar.get_x() + bar.get_width() / 2,
                height + 1,
                f"{height:.1f}%",
                ha='center',
                fontsize=11
            )

        plt.tight_layout()

        plt.savefig(
            os.path.join(folder, "top5_failure_probability_bins.png"),
            dpi=300
        )

        plt.close()

        messagebox.showinfo(
            "Success",
            "Charts updated successfully:\n\n"
            "- linechart_worsening_bins.png\n"
            "- top5_failure_probability_bins.png"
        )

    except Exception as e:

        messagebox.showerror(
            "Error",
            f"An error occurred:\n\n{e}"
        )

root = tk.Tk()

root.title("FFT Predictive Analysis")

btn = tk.Button(
    root,
    text="Generate Charts",
    command=generate_charts,
    font=("Arial", 14),
    bg="#007e7a",
    fg="white",
    padx=20,
    pady=10
)

btn.pack(pady=80, padx=120)

root.mainloop()