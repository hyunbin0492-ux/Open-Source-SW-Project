def median(numbers):
    """정렬된 숫자 목록의 중앙값을 구합니다."""
    count = len(numbers)
    middle = count // 2

    if count % 2 == 1:
        return numbers[middle]

    return (numbers[middle - 1] + numbers[middle]) / 2


def quartiles(numbers):
    """숫자 목록에서 Q1, Q2, Q3를 구합니다."""
    ordered = sorted(numbers)
    count = len(ordered)
    middle = count // 2

    lower = ordered[:middle]
    upper = ordered[middle + count % 2:]

    q1 = median(lower)
    q2 = median(ordered)
    q3 = median(upper)

    return q1, q2, q3

if __name__ == "__main__":
        raw_input = input("숫자를 공백으로 구분해서 입력하세요: ")

        try:
            numbers = [float(value) for value in raw_input.split()]
        except ValueError:
            print("숫자만 입력해 주세요. 예: 7 1 5 3 9")
        else:
            if len(numbers) < 2:
                print("숫자를 2개 이상 입력해 주세요.")
            else:
                q1, q2, q3 = quartiles(numbers)

                print(f"제1사분위수(Q1): {q1:g}")
                print(f"제2사분위수(Q2): {q2:g}")
                print(f"제3사분위수(Q3): {q3:g}")