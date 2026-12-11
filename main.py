from math import isfinite

import pandas as pd

from mean_calculator import calculate_mean
from mode import find_mode
from outlier_detector import detect_outliers_iqr, detect_outliers_zscore
from quartiles import quartiles
from variance_calculator import calculate_variance_std


def main():
    raw = input("숫자를 공백으로 구분해서 입력하세요: ")

    try:
        numbers = [float(value) for value in raw.split()]
    except ValueError:
        print("숫자만 입력해 주세요. 예: 1 2 2 3 100")
        return

    if len(numbers) < 2:
        print("숫자를 2개 이상 입력해 주세요.")
        return

    if not all(isfinite(number) for number in numbers):
        print("nan이나 inf 대신 일반 숫자를 입력해 주세요.")
        return

    average = calculate_mean(numbers)
    modes = find_mode(numbers)
    variance, std = calculate_variance_std(numbers, mode="sample")
    q1, q2, q3 = quartiles(numbers)

    # 이상점 함수에 넘길 '값' 열을 만든다.
    data = pd.DataFrame({"값": numbers})
    iqr_outliers, lower, upper = detect_outliers_iqr(data, "값")
    z_outliers = detect_outliers_zscore(data, "값")

    print(f"평균: {average:g}")
    print("최빈값:", ", ".join(f"{value:g}" for value in modes))
    print(f"표본분산: {variance:g}")
    print(f"표본표준편차: {std:g}")
    print(f"사분위수: Q1 = {q1:g}, Q2 = {q2:g}, Q3 = {q3:g}")
    print(f"IQR 정상 범위: {lower:g} ~ {upper:g}")
    print("IQR 이상점:", ", ".join(f"{value:g}" for value in iqr_outliers["값"]) or "없음")
    print("Z점수 이상점:", ", ".join(f"{value:g}" for value in z_outliers["값"]) or "없음")


if __name__ == "__main__":
    main()