N,K=map(int, input().split())
c=list()
answer=0
for n in range(N):
    c.append(int(input()))

for n in reversed(c):
    if K>=n:
        answer+=K//n
        K-=n*(K//n)

print(answer)


# 백준은 표준 입력을 읽는 스크립트라 아래 예제를 파일로 저장해 넣어 확인한다
#   python3 코드/동전0.py < 예제.txt
#
# 예제 1 입력          예제 2 입력
# 10 4200              10 4790
# 1                    1
# 5                    5
# 10                   10
# 50                   50
# 100                  100
# 500                  500
# 1000                 1000
# 5000                 5000
# 10000                10000
# 50000                50000
# 출력: 6              출력: 12
#
# 최악 입력 "1 100000000" / "1" (1원짜리 하나로 1억 원) -> 100000000
