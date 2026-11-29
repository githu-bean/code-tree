arr = input()
n = int(input())

for i in range(-1, -n-1, -1):
    if i < -len(arr):
        break
    print(arr[i], end='')