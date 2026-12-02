N=int(input())
m=[]
answer=0
for _ in range(N):
    m.append(tuple(map(int, input().split())))

m.sort(key=lambda x: (x[1],x[0]))
now=0
for i in m:
    if now<=i[0]:
        answer+=1
        now=i[1]

print(answer)


# 백준은 표준 입력을 읽는 스크립트라 아래 예제를 파일로 저장해 넣어 확인한다
#   python3 코드/회의실배정.py < 예제.txt
#
# 예제 입력        끝 시간이 같은 회의       시작하자마자 끝나는 회의
# 11               2                         3
# 1 4              4 4                       1 1
# 3 5              3 4                       1 1
# 0 6              출력: 2                   1 2
# 5 7                                        출력: 3
# 3 8
# 5 9
# 6 10
# 8 11
# 8 12
# 2 13
# 12 14
# 출력: 4
