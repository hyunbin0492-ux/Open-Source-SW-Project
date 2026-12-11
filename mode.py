def find_mode(data):
  if not data:
    return None
  frequency = {}
  for num in data:
    if num in frequency:
      frequency[num] += 1
    else:
      frequency[num] = 1
  max_count = max (frequency.values())
  modes = []
  for num, count in frequency.items():
    if count == max_count:
      modes.append(num)
  return modes
if __name__ == "__main__":
  data = [1, 2, 2, 3, 3, 3, 4, 5]
  print("입력 데이터:", data)
  print("최빈값:", find_mode(data))
