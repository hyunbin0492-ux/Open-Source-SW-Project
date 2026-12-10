# 분산 및 표준편차 계산 프로그램
from pathlib import Path
import pandas as pd
import math


def calculate_variance_std(data, column=None, mode="sample"):
    """
    DataFrame, CSV 파일, 숫자 리스트의 분산과 표준편차를 반환한다.

    Args:
        data: pandas DataFrame, CSV 파일 경로, 숫자 리스트 또는 튜플
        column: DataFrame 또는 CSV에서 계산할 열 이름
        mode: "population"(모집단) 또는 "sample"(표본)

    Returns:
        tuple: (분산, 표준편차)
    """

    if isinstance(data, (str, Path)):
        data = pd.read_csv(data)

    if isinstance(data, pd.DataFrame):
        if column is None:
            raise ValueError("DataFrame은 column을 지정해야 합니다.")

        if column not in data.columns:
            raise ValueError(f"'{column}' 열이 존재하지 않습니다.")

        series = pd.to_numeric(data[column])

    else:
        series = pd.Series(data, dtype=float)


    series = series.dropna()

    n = len(series)

    if n == 0:
        raise ValueError("데이터가 비어 있습니다.")


    if mode == "population":
        ddof = 0

    elif mode == "sample":
        ddof = 1

        if n < 2:
            raise ValueError("표본분산은 데이터가 2개 이상 필요합니다.")

    else:
        raise ValueError("mode는 'population' 또는 'sample'이어야 합니다.")

    # 분산 계산
    variance = series.var(ddof=ddof)

    # 표준편차 계산
    std = math.sqrt(variance)

    return float(variance), float(std)


if __name__ == "__main__":

    sample_data = pd.DataFrame({
        "score": [72, 75, 78, 74, 79, 81,77, 76, 80, 73, 15, 145]
    })

    variance, std = calculate_variance_std(
        sample_data, "score"
    )

    print(f"[DataFrame] score 분산: {variance:.2f}")
    print(f"[DataFrame] score 표준편차: {std:.2f}")

    list_variance, list_std = calculate_variance_std(
        [10, 20, 30, 40]
    )

    print(f"[숫자 리스트] 분산: {list_variance:.2f}")
    print(f"[숫자 리스트] 표준편차: {list_std:.2f}")




