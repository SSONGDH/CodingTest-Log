# 1181. 단어 정렬

- 링크: https://www.acmicpc.net/problem/1181
- 난이도: Silver V
- 분류: 정렬, 문자열
- 푼 날짜: 2026-12-07
- 소요 시간:
- 결과: 성공 (정석과 다른 풀이 → 검토 필요)

## 접근 방법

- 지금까지 나온 단어를 리스트 `check`에 모두 저장
- 새 단어가 `check.count(word) == 0`이면(처음 나온 단어면) `(len(word), word)`로 `arr`에 추가
- `arr.sort()`: 길이 → 같으면 단어 사전순
- 단어만 출력
- `from collections import deque`는 쓰이지 않음

## 막혔던 부분

## 다른 풀이에서 배운 점

### 정석 풀이

```python
import sys
input = sys.stdin.readline

n = int(input())
words = set(input().strip() for _ in range(n))   # 중복 제거

for word in sorted(words, key=lambda w: (len(w), w)):   # 길이 → 사전순
    print(word)
```

- 중복 제거는 **`set`**: 넣는 순간 중복이 사라지고, 있는지 확인도 한 번에 끝남
- 정렬 기준이 두 개면 `key=lambda w: (len(w), w)`처럼 튜플로 (제출 풀이의 `(len(word), word)` 저장과 같은 효과)
- `sys.stdin.readline`은 줄바꿈이 붙어 오므로 `.strip()` 필수

```python
# X: 리스트에서 개수 세기 → 리스트 전체를 처음부터 끝까지 훑음
if check.count(word) == 0:
    arr.append((len(word), word))
check.append(word)

# O: set에 넣으면 중복은 알아서 하나만 남음
words = set(...)
```

| | 제출 풀이 | 정석 풀이 |
|---|---|---|
| 중복 확인 | `list.count()` (매번 리스트 전체 확인) | `set` |
| 확인 한 번 비용 | O(N) | O(1) |
| 전체 시간복잡도 | O(N²) | O(N log N) (정렬) |
| 시간 | 3322 ms | 서로 다른 단어 2만 개 기준 약 0.1초 (제출 풀이는 약 2.2초) |

- N이 2만이라 통과했지만 N이 10만이면 약 50억 번 비교 → 시간 초과
- "이미 나왔는지 확인"은 `list`가 아니라 `set`/`dict` (`in`도 리스트면 O(N), set이면 O(1))
