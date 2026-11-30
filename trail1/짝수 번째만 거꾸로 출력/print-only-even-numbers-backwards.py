arr = input()
result = []

for i in range(1, len(arr), 2):
    result.append(arr[i])

for i in result[::-1]:
    print(i, end='')
