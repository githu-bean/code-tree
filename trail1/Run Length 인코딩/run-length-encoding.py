A = input()

result = []

while len(A) != 0:
    word = A[0]

    cnt = 0

    for i in A:
        if word == i:
            cnt += 1
        else:
            break

    result.append(f"{word}{cnt}")



    A = A[cnt:]

cnt2 = 0

for i in result:
    cnt2 += len(i)

print(cnt2)

for i in result:
    print(i, end='')