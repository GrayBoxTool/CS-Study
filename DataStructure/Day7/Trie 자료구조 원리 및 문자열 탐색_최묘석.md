
# 📑 Trie (트라이) 자료구조 원리 및 문자열 탐색 정리

> **발표자**: 최묘석  
> **날짜**: 2026-12-01  
> **카테고리**: Data Structure  
> **참고 링크**: [gyoogle 기술인터뷰 - Trie](https://github.com/gyoogle/tech-interview-for-developer)

---

## 1. 개요 및 정의

> 이 기술/개념이 무엇이고 왜 등장했는지 간략히 서술합니다.

### Trie(트라이)란?

**Trie(트라이)**는 문자열을 효율적으로 저장하고 탐색하기 위한 트리 형태의 자료구조이다.

문자열을 한 글자씩 나누어 저장하며, 공통 접두사를 가진 문자열은 동일한 경로를 공유한다.

이러한 특징 때문에 **접두사 트리(Prefix Tree)**라고도 불린다.

### 트라이가 등장한 이유

균형 이진 탐색 트리(BST)에서 정수를 탐색하는 시간 복잡도는 O(log N)이다.

하지만 문자열은 값을 비교할 때 여러 문자를 확인해야 하므로, 문자열의 최대 길이가 M이라면 최악의 경우 O(M × log N)의 시간 복잡도가 발생한다.

트라이는 문자 단위로 경로를 따라 이동하므로 문자열의 길이에 비례하는 시간 복잡도로 탐색할 수 있다.

| 탐색 방식 | 시간 복잡도 |
| :--- | :--- |
| 균형 BST - 정수 탐색 | O(log N) |
| 균형 BST - 문자열 탐색 | O(M × log N) |
| Trie - 문자열 탐색 | O(M) |

- **N**: 저장된 데이터의 개수
- **M**: 문자열의 길이 또는 최대 길이
- 자식 노드 접근 비용이 O(1)인 경우를 기준으로 함

트라이는 검색어 자동완성, 사전 검색, 접두사 일치 여부 확인 등에 활용된다.

---

## 2. 핵심 동작 원리 및 특징

> 개념의 핵심 로직, 구조, 동작 흐름을 시각 자료나 표, 불릿 포인트로 정리합니다.

### 2-1. 트라이의 기본 구조

| 용어 | 의미 |
| :--- | :--- |
| 접두사(Prefix) | 문자열의 앞부분부터 연속되는 문자 |
| 접미사(Suffix) | 문자열의 뒷부분에서 끝나는 연속된 문자 |
| 루트 노드(Root Node) | 탐색을 시작하는 최상위 노드 |
| 자식 노드(Child Node) | 현재 노드에서 다음 문자로 이어지는 노드 |
| 종료 표시(End of Word) | 현재 위치에서 완전한 문자열이 끝남을 나타내는 정보 |

다음 8개의 문자열을 트라이에 저장한다고 가정한다.

`app`, `apple`, `apply`, `ant`, `bat`, `ball`, `cat`, `car`

```mermaid
flowchart TD
    R(("ROOT"))
    R --> A((a))
    R --> B((b))
    R --> C((c))

    A --> AP((p))
    AP --> APP["p ★"]
    APP --> APPL((l))
    APPL --> APPLE["e ★"]
    APPL --> APPLY["y ★"]

    A --> AN((n))
    AN --> ANT["t ★"]

    B --> BA((a))
    BA --> BAT["t ★"]
    BA --> BAL((l))
    BAL --> BALL["l ★"]

    C --> CA((a))
    CA --> CAT["t ★"]
    CA --> CAR["r ★"]

    classDef endNode fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:2px
    classDef rootNode fill:#dbeafe,stroke:#2563eb,color:#1e3a8a

    class APP,APPLE,APPLY,ANT,BAT,BALL,CAT,CAR endNode
    class R rootNode
```

> 초록색 사각형과 ★ 표시는 문자열이 끝나는 위치를 의미한다.

- `app`, `apple`, `apply`는 공통 접두사인 `app`의 경로를 공유한다.
- 저장된 문자열이 8개이므로 종료 표시도 총 8개이다.
- `app`처럼 문자열이 끝나는 노드도 자식 노드를 가질 수 있다.
- 이진 트리와 달리 자식 노드의 개수가 2개로 제한되지 않는다.

영어 소문자만 저장한다면 최대 26개, 숫자만 저장한다면 최대 10개의 자식 노드를 가질 수 있다.

### 2-2. 문자열 삽입(Insert)

문자열을 삽입하는 과정은 다음과 같다.

1. 루트 노드에서 시작하여 문자열을 한 글자씩 확인한다.
2. 해당 문자의 자식 노드가 존재하면 기존 노드로 이동한다.
3. 존재하지 않으면 새로운 노드를 생성한다.
4. 마지막 노드에 종료 표시를 설정한다.

#### `app`이 저장된 트라이에 `apple` 삽입

```mermaid
flowchart LR
    R(("ROOT")) --> A((a))
    A --> P1((p))
    P1 --> P2["p ★"]
    P2 --> L((l))
    L --> E["e ★"]

    classDef existing fill:#f3f4f6,stroke:#6b7280,color:#374151
    classDef newNode fill:#dbeafe,stroke:#2563eb,color:#1e3a8a
    classDef endNode fill:#dcfce7,stroke:#16a34a,color:#14532d

    class A,P1 existing
    class L,E newNode
    class P2 endNode
```

> 회색은 기존 노드, 파란색은 새롭게 생성된 노드이다.

기존 `app`의 경로를 재사용하고 `l`, `e` 노드만 추가한다.

이때 `app`의 종료 표시는 그대로 유지한다.

### 2-3. 문자열 탐색과 접두사 탐색

**문자열 탐색(Search)**은 입력한 문자열이 정확히 저장되어 있는지 확인하는 연산이다.

반면 **접두사 탐색(Prefix Search)**은 입력한 문자열로 시작하는 단어가 존재하는지 확인하는 연산이다.

```mermaid
flowchart TD
    R(("ROOT")) --> A((a))
    A --> P1((p))
    P1 --> P2["p ★"]
    P2 --> L((l))
    L --> E["e ★"]
    L --> Y["y ★"]

    classDef path fill:#dbeafe,stroke:#2563eb,color:#1e3a8a
    classDef endNode fill:#dcfce7,stroke:#16a34a,color:#14532d

    class R,A,P1,L path
    class P2,E,Y endNode
```

위 트라이에서 `appl`을 탐색하면 해당 경로는 존재하지만 마지막 노드에 종료 표시가 없다.

따라서 문자열 탐색은 실패하지만 접두사 탐색에는 성공한다.

| 입력 | 문자열 탐색 | 접두사 탐색 |
| :--- | :---: | :---: |
| app | True | True |
| apple | True | True |
| appl | False | True |
| ap | False | True |
| apt | False | False |

두 연산의 차이는 **마지막 노드의 종료 표시를 확인하는지 여부**이다.

### 2-4. Python을 활용한 트라이 구현

각 노드는 다음 두 가지 정보를 저장한다.

| 변수 | 역할 |
| :--- | :--- |
| children | 문자와 연결된 자식 노드를 저장 |
| end | 현재 노드에서 문자열이 끝나는지 확인 |

Python에서는 딕셔너리(Dictionary)를 이용하여 실제로 존재하는 자식 노드만 저장할 수 있다.

```python
class TrieNode:
    def __init__(self):
        self.children = {}
        self.end = False


class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word):
        node = self.root

        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()

            node = node.children[char]

        node.end = True

    def search(self, word):
        node = self.root

        for char in word:
            if char not in node.children:
                return False

            node = node.children[char]

        return node.end

    def starts_with(self, prefix):
        node = self.root

        for char in prefix:
            if char not in node.children:
                return False

            node = node.children[char]

        return True
```

#### 메서드별 핵심 동작

- `insert()` : 자식 노드가 없으면 생성하고 마지막 노드의 `end`를 True로 설정
- `search()` : 모든 문자의 경로와 마지막 노드의 `end`를 확인
- `starts_with()` : 모든 문자의 경로가 존재하는지만 확인

#### 실행 예시

```python
trie = Trie()

for word in ["app", "apple", "apply"]:
    trie.insert(word)

print(trie.search("apple"))
print(trie.search("appl"))
print(trie.starts_with("appl"))
print(trie.starts_with("banana"))
```

예상 실행 결과:

```text
True
False
True
False
```

### 2-5. 시간 복잡도 및 공간 복잡도

#### 시간 복잡도

| 연산 | 시간 복잡도 |
| :--- | :---: |
| 문자열 삽입 | O(M) |
| 문자열 탐색 | O(M) |
| 접두사 탐색 | O(M) |
| 문자열 삭제 | O(M) |

M은 해당 연산에서 사용하는 문자열의 길이이며, 자식 노드 접근 비용이 O(1)인 경우를 기준으로 한다.

Python 딕셔너리의 자식 노드 접근 비용은 평균적으로 O(1)이다.

#### 공간 복잡도

문자열의 개수를 N, 최대 길이를 M, 문자 집합의 크기를 K라고 가정한다.

| 자식 노드 저장 방식 | 공간 복잡도 (최악) |
| :--- | :---: |
| 고정 크기 배열 | O(N × M × K) |
| 딕셔너리 | O(N × M) |

고정 크기 배열은 존재하지 않는 자식 노드의 공간까지 확보하지만, 딕셔너리는 실제로 존재하는 자식 노드만 관리한다.

트라이는 공통 접두사를 공유할 수 있지만, 각 노드를 관리하기 위한 추가적인 메모리가 필요하다는 단점이 있다.

**보충 참고**: [GitHub - Tree 및 Trie 자료구조 정리](https://github.com/kim-svadoz/TIL/blob/master/Algorithm/Tree.md)

### 2-6. 알고리즘 문제 활용 - 백준 5052번 전화번호 목록

[백준 5052번 - 전화번호 목록](https://www.acmicpc.net/problem/5052)

하나의 전화번호가 다른 전화번호의 접두사가 되는지 확인하는 문제이다.

예를 들어 `911`과 `91125426`이 존재한다면, `911`이 다른 전화번호의 접두사이므로 일관성이 없는 목록이다.

```mermaid
flowchart LR
    R(("ROOT")) --> A((9))
    A --> B((1))
    B --> C["1 ★"]
    C --> D((2))
    D --> E((5))
    E --> F((4))
    F --> G((2))
    G --> H["6 ★"]

    classDef conflict fill:#fee2e2,stroke:#dc2626,color:#7f1d1d,stroke-width:3px
    classDef endNode fill:#dcfce7,stroke:#16a34a,color:#14532d

    class C conflict
    class H endNode
```

접두사 충돌은 다음 두 가지 경우에 발생한다.

| 삽입 순서 | 충돌 확인 방법 |
| :--- | :--- |
| 짧은 번호 → 긴 번호 | 삽입 도중 기존 번호의 종료 표시 발견 |
| 긴 번호 → 짧은 번호 | 삽입 완료 위치에 자식 노드가 존재 |

#### Java와 Python의 변수 비교

| Java | Python | 역할 |
| :--- | :--- | :--- |
| end | node.end | 문자열 종료 여부 |
| pass | bool(node.children) | 이후 경로 존재 여부 |
| child | node.children | 자식 노드 저장 |

Python에서는 딕셔너리가 비어 있는지 확인할 수 있으므로 별도의 `pass` 변수가 필요하지 않다.

#### Python 풀이

```python
import sys

input = sys.stdin.readline


class TrieNode:
    def __init__(self):
        self.children = {}
        self.end = False


class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, number):
        node = self.root

        for char in number:
            if node.end:
                return False

            if char not in node.children:
                node.children[char] = TrieNode()

            node = node.children[char]

        if node.children or node.end:
            return False

        node.end = True
        return True


T = int(input())

for _ in range(T):
    N = int(input())
    numbers = [input().strip() for _ in range(N)]

    trie = Trie()
    result = True

    for number in numbers:
        if not trie.insert(number):
            result = False
            break

    print("YES" if result else "NO")
```

#### 핵심 코드

- `if node.end` : 기존 전화번호가 새로운 전화번호의 접두사인 경우
- `if node.children` : 새로운 전화번호가 기존 전화번호의 접두사인 경우

전화번호의 개수가 N개이고 최대 길이가 M이라면 전체 시간 복잡도는 O(N × M)이다.

---

## 3. 실무 / 면접 핵심 포인트

> 면접관이 자주 묻는 꼬리 질문과 이에 대한 명쾌한 답변을 정리합니다.

### Q1. 트라이 자료구조의 특징과 시간 복잡도를 설명하시오.

- **A**: 트라이는 문자열을 문자 단위로 저장하고 공통 접두사를 가진 문자열이 동일한 경로를 공유하는 트리 자료구조입니다.

  자식 노드에 O(1)로 접근할 수 있다면 저장된 문자열의 개수와 관계없이 탐색할 문자열의 길이 M에 비례하는 O(M)의 시간 복잡도로 탐색할 수 있습니다.

  다만 각 노드와 자식 노드를 관리하기 위한 추가적인 메모리가 필요합니다.

### Q2. 문자열 탐색과 접두사 탐색의 차이를 설명하시오.

- **A**: 문자열 탐색은 입력한 문자열이 정확히 저장되어 있는지 확인하는 연산이고, 접두사 탐색은 해당 문자열로 시작하는 단어가 존재하는지 확인하는 연산입니다.

  문자열 탐색은 마지막 노드의 종료 표시까지 확인해야 하지만, 접두사 탐색은 경로의 존재 여부만 확인하면 됩니다.

### Q3. 해시 테이블 대신 트라이를 사용하면 유리한 상황을 설명하시오.

- **A**: 해시 테이블은 특정 문자열의 정확한 일치 여부를 확인하는 데 효율적이지만, 접두사를 기준으로 문자열을 분류하지는 않습니다.

  트라이는 공통 접두사를 가진 문자열이 동일한 경로를 공유하므로 검색어 자동완성이나 접두사 기반 검색에서 유리합니다.

### 트라이의 실제 활용 사례

#### 검색어 자동완성(Autocomplete)

사용자가 입력한 접두사에 해당하는 노드까지 이동한 뒤, 하위 노드를 DFS 또는 BFS로 탐색하여 자동완성 후보를 찾는 방식이다.

```mermaid
flowchart LR
    A["입력: app"] --> B["app 노드"]
    B --> C["apple"]
    B --> D["application"]
    B --> E["apply"]
    B --> F["appointment"]
```

접두사 존재 여부를 확인하는 것은 O(M)이지만, 모든 자동완성 후보를 반환하려면 추가적인 탐색이 필요하다.

#### 네트워크 IP 라우팅(IP Routing)

IP 주소를 이진수로 표현하고, 각 비트가 0인지 1인지에 따라 분기하는 이진 트라이(Binary Trie)를 활용할 수 있다.

목적지 IP 주소와 일치하는 경로 중 가장 긴 접두사를 가진 경로를 선택하는 방식을 **최장 접두사 일치(Longest Prefix Match, LPM)**라고 한다.

**보충 참고**: [트라이의 원리, 구현 및 활용](https://cv.cm/ko/learn/code/trie/)

### 트라이의 장단점

| 장점 | 단점 |
| :--- | :--- |
| 문자열의 길이에 비례하는 탐색 속도 | 노드 관리에 추가적인 메모리 필요 |
| 공통 접두사의 경로 공유 | 문자 집합이 클수록 메모리 부담 증가 |
| 접두사 기반 검색에 효율적 | 단순 문자열 검색에는 해시 테이블이 더 적합할 수 있음 |

### 학습하며 느낀 점

기존에 학습했던 이진 탐색 트리는 값의 크기를 비교하면서 탐색하지만, 트라이는 문자열을 한 글자씩 확인하면서 경로를 따라 이동한다는 차이가 있었다.

특히 전화번호 목록 문제를 통해 경로의 존재 여부뿐만 아니라 문자열이 끝나는 위치를 관리하는 것이 중요하다는 점을 이해했다.

검색어 자동완성과 IP 라우팅의 활용 사례를 조사하면서 서로 다른 분야에서도 공통 접두사를 기준으로 탐색한다는 공통점이 있다는 것을 알게 되었다.

---

## 4. 오프라인 모임 Q&A 기록 (발표 후 작성)

> 스터디원들과 나눈 질문이나 토론 내용을 발표 후 작성.

- **Q (스터디원 A)**:
- **A (발표자)**:
- **느낀 점 / 보충할 점**:
