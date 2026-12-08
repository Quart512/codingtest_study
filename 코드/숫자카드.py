import sys

input = sys.stdin.readline

n = int(input())
cards = set(map(int, input().split()))

m = int(input())
targets = list(map(int, input().split()))

result = ["1" if x in cards else "0" for x in targets]
print(" ".join(result))


# 백준은 표준 입력을 읽는 스크립트라 아래 예제를 파일로 저장해 넣어 확인한다
#   python3 코드/숫자카드.py < 예제.txt
#
# 예제 입력
# 5
# 6 3 2 10 -10
# 8
# 10 9 -5 2 3 4 5 -10
# 출력: 1 0 0 1 1 0 0 1
