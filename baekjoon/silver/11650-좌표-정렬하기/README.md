# 11650. 좌표 정렬하기

- 링크: https://www.acmicpc.net/problem/11650
- 난이도: Silver V
- 분류: 정렬
- 푼 날짜: 2026-12-07
- 소요 시간:
- 결과: 성공

## 접근 방법

- 점을 `(x, y)` 튜플로 리스트에 저장
- `arr.sort()`: 튜플은 첫 번째 값 → 같으면 두 번째 값 순으로 비교 → x 오름차순, 같으면 y 오름차순
- 한 줄에 하나씩 `print(x, y)`

## 막혔던 부분

## 다른 풀이에서 배운 점

- 정석 풀이와 같은 방식 (튜플 기본 정렬)
- 시간이 1984 ms로 오래 걸린 이유는 정렬이 아니라 **입출력**
  - N이 10만이면 `input()` 10만 번 + `print()` 10만 번
  - `input = sys.stdin.readline` 한 줄이면 입력이 빨라짐 (같은 날 푼 나이순 정렬: 178 ms)
  - 출력도 많으면 `'\n'.join(...)`으로 한 번에

```python
# X: 입력 10만 줄을 input()으로
a = int(input())

# O: 입력이 많으면 맨 위에 한 줄
import sys
input = sys.stdin.readline
```
