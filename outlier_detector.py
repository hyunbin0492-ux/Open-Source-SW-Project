import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy import stats

def detect_outliers_iqr(df, column):
    Q1 = df[column].quantile(0.25)
    Q3 = df[column].quantile(0.75)
    IQR = Q3 - Q1
    lower_bound = Q1 - 1.5 * IQR
    upper_bound = Q3 + 1.5 * IQR
    
    outliers = df[(df[column] < lower_bound) | (df[column] > upper_bound)]
    return outliers, lower_bound, upper_bound

def detect_outliers_zscore(df, column, threshold=3.0):
    z_scores = np.abs(stats.zscore(df[column].dropna()))
    outliers = df.iloc[np.where(z_scores > threshold)]
    return outliers

def save_boxplot(df, column, save_path="outlier_boxplot.png"):
    plt.figure(figsize=(8, 4))
    plt.boxplot(df[column].dropna(), vert=False, patch_artist=True)
    plt.title(f"Outlier Detection Boxplot ({column})")
    plt.xlabel(column)
    plt.grid(True, linestyle='--', alpha=0.6)
    plt.tight_layout()
    plt.savefig(save_path)
    plt.close()
    print(f"시각화 이미지가 '{save_path}'로 저장되었습니다.")

if __name__ == "__main__":
    sample_data = pd.DataFrame({
        "score": [72, 75, 78, 74, 79, 81, 77, 76, 80, 73, 15, 145]
    })

    iqr_outliers, lower, upper = detect_outliers_iqr(sample_data, "score")
    print(f"[IQR 기준] 정상 범위: {lower:.2f} ~ {upper:.2f}")
    print(f"탐지된 이상점 개수: {len(iqr_outliers)}개")
    print(iqr_outliers, "\n")

    z_outliers = detect_outliers_zscore(sample_data, "score", threshold=2.5)
    print(f"[Z-Score 기준] 탐지된 이상점 개수: {len(z_outliers)}개")
    print(z_outliers, "\n")

    save_boxplot(sample_data, "score", "outlier_boxplot.png")