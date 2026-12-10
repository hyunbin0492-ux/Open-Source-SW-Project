"""평균(산술평균) 계산 모듈 - 이상점 모듈과 같은 (df, column) 형식"""
from pathlib import Path

import pandas as pd


def calculate_mean(data, column=None):
    """DataFrame, CSV 파일, 숫자 리스트의 평균을 반환한다.

    Args:
        data: pandas DataFrame, CSV 파일 경로(str, Path), 또는 숫자 리스트/튜플
        column: DataFrame/CSV일 때 평균을 구할 열 이름
    Returns:
        float: 평균값 (빈 칸은 제외하고 계산)
    """
    if isinstance(data, (str, Path)):
        data = pd.read_csv(data)

    if isinstance(data, pd.DataFrame):
        if column is None:
            raise ValueError("DataFrame/CSV는 column을 지정해야 합니다.")
        series = pd.to_numeric(data[column])
    else:
        series = pd.Series(data, dtype=float)

    series = series.dropna()
    if series.empty:
        raise ValueError("데이터가 비어 있습니다.")
    return float(series.mean())


if __name__ == "__main__":
    sample_data = pd.DataFrame({
        "score": [72, 75, 78, 74, 79, 81, 77, 76, 80, 73, 15, 145]
    })

    df_mean = calculate_mean(sample_data, "score")
    print(f"[DataFrame] score 평균: {df_mean:.2f}")

    list_mean = calculate_mean([10, 20, 30, 40])
    print(f"[숫자 리스트] 평균: {list_mean:.2f}")
