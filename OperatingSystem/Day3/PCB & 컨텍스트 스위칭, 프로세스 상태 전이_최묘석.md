# 📑 PCB & 컨텍스트 스위칭, 프로세스 상태 전이 정리

> **발표자**: 최묘석  
> **날짜**: 2026-12-14  
> **카테고리**: Operating System  
> **참고 링크**: [gyoogle 기술인터뷰 - PCB & Context Switching](https://github.com/gyoogle/tech-interview-for-developer/blob/master/Computer%20Science/Operating%20System/PCB%20%26%20Context%20Switcing.md)

---

## 1. 개요 및 정의

> 이 기술/개념이 무엇이고 왜 등장했는지 간략히 서술합니다.

### 프로세스 관리(Process Management)란?

운영체제는 여러 프로그램을 동시에 실행하기 위해 각 프로세스의 상태를 관리하고 CPU를 적절하게 할당한다.

하지만 CPU가 하나의 프로세스를 실행하다가 다른 프로세스로 전환하려면, 이전 프로세스가 어디까지 실행되었는지 기억해야 한다.

이를 위해 사용하는 것이 **PCB(Process Control Block, 프로세스 제어 블록)**이며, 실행 대상을 변경하는 과정을 **컨텍스트 스위칭(Context Switching, 문맥 교환)**이라고 한다.

| 용어 | 의미 |
| :--- | :--- |
| 프로세스(Process) | 실행 중인 프로그램 |
| CPU 스케줄링(CPU Scheduling) | CPU를 사용할 작업과 실행 순서를 결정하는 과정 |
| PCB(Process Control Block) | 프로세스의 상태와 관리 정보를 저장하는 자료구조 |
| 컨텍스트(Context) | 작업의 실행을 이어가는 데 필요한 상태 정보 |
| 컨텍스트 스위칭(Context Switching) | 실행 중인 작업을 다른 작업으로 전환하는 과정 |

### 왜 필요한가?

CPU 코어 하나는 일반적으로 한 시점에 하나의 스레드 실행 흐름을 처리한다.

따라서 여러 프로그램을 실행하려면 CPU가 작업을 번갈아 수행해야 한다.

예를 들어 음악을 들으면서 웹 브라우저와 VS Code를 사용하는 경우, 운영체제는 각 작업의 실행 상태를 관리하면서 CPU를 할당한다.

---

## 2. 핵심 동작 원리 및 특징

> 개념의 핵심 로직, 구조, 동작 흐름을 시각 자료나 표, 불릿 포인트로 정리합니다.

### 2-1. PCB(Process Control Block)

PCB는 운영체제가 프로세스를 관리하기 위해 사용하는 자료구조이다.

프로세스가 생성되면 운영체제는 해당 프로세스의 관리 정보를 구성하고, 종료 시에는 관련 정보를 정리한다.

#### PCB에 저장되는 정보

| 정보 | 설명 |
| :--- | :--- |
| PID(Process ID) | 프로세스를 구분하는 식별 번호 |
| Process State | 현재 실행 상태 |
| Program Counter(PC) | 다음에 실행할 명령어의 위치 |
| CPU Registers | CPU 레지스터의 실행 상태 |
| Priority | CPU 스케줄링에 사용하는 우선순위 |
| Memory Information | 메모리 관리 정보 |
| I/O Information | 열린 파일 및 입출력 관련 정보 |

```mermaid
flowchart TD
    A["프로그램 실행"]
    B["프로세스 생성"]
    C["PCB 구성"]
    D["CPU 스케줄링"]
    E["프로세스 실행"]

    A --> B --> C --> D --> E

    C -.-> P["PCB<br/>PID<br/>실행 상태<br/>PC / 레지스터<br/>우선순위<br/>메모리 정보"]

    style P fill:#dbeafe,stroke:#2563eb,color:#1e3a8a
```

PCB는 운영체제의 커널 영역에서 관리된다.

#### PCB와 프로세스의 메모리 영역은 같은 것인가?

서로 다른 개념이다.

프로세스의 Code, Data, Heap, Stack은 프로그램 실행에 필요한 코드와 데이터를 저장하는 영역이다.

반면 PCB는 운영체제가 해당 프로세스를 관리하기 위한 정보를 저장하는 자료구조이다.

#### PCB는 연결 리스트(Linked List)로 관리하는가?

첨부 자료에서는 PCB를 연결 리스트로 관리하는 방식을 소개했다.

다만 실제 운영체제에서는 연결 리스트뿐 아니라 해시 테이블, 트리, 실행 큐 등 다양한 자료구조를 함께 활용한다.

따라서 모든 운영체제가 PCB를 하나의 연결 리스트로만 관리하는 것은 아니다.

### 2-2. 컨텍스트 스위칭(Context Switching)

컨텍스트 스위칭은 현재 실행 중인 작업의 상태를 저장하고, 다음 작업의 상태를 복원하여 CPU의 실행 대상을 변경하는 과정이다.

```mermaid
sequenceDiagram
    participant A as 프로세스 A
    participant OS as 운영체제
    participant B as 프로세스 B

    Note over A: CPU 실행 중
    A->>OS: CPU 사용 시간 만료
    Note over OS: A의 실행 상태 저장
    Note over OS: 다음 작업 선택
    Note over OS: B의 실행 상태 복원
    OS->>B: CPU 할당
    Note over B: 이전 실행 위치부터 재개
```

#### 컨텍스트 스위칭 과정

1. 프로세스 A가 CPU를 사용하던 중 전환이 필요한 상황 발생
2. 운영체제가 A의 PC와 레지스터 등 실행 상태 저장
3. 스케줄러가 다음 실행 대상인 프로세스 B 선택
4. B의 저장된 실행 상태 복원
5. CPU가 프로세스 B의 실행 재개

저장된 상태 정보는 이후 A가 다시 CPU를 할당받았을 때 실행을 이어가는 데 사용된다.

#### 언제 발생하는가?

- CPU 사용 시간(Time Quantum)이 만료되었을 때
- 실행 중인 작업이 입출력 완료를 기다려야 할 때
- 우선순위가 높은 작업이 실행 가능해졌을 때
- 실행 중인 작업이 종료되었을 때

**궁금증: 인터럽트가 발생하면 무조건 컨텍스트 스위칭이 일어나는가?**

그렇지 않다.

인터럽트 처리 후 기존 작업으로 복귀할 수도 있다. 실제로 다른 프로세스나 스레드로 실행 대상을 변경할 때 컨텍스트 스위칭이 발생한다.

### 2-3. 컨텍스트 스위칭의 오버헤드

컨텍스트 스위칭에는 실행 상태를 저장하고 복원하는 작업이 필요하다.

이러한 추가적인 처리 비용을 **오버헤드(Overhead)**라고 한다.

| 장점 | 단점 |
| :--- | :--- |
| 여러 프로그램의 동시 실행 지원 | 상태 저장 및 복원 비용 발생 |
| CPU 유휴 시간 감소 | CPU 캐시 및 주소 변환 캐시의 효율 저하 가능 |
| 사용자 요청에 대한 응답성 향상 | 지나치게 빈번한 전환은 성능 저하 유발 |

**궁금증: 오버헤드가 발생하는데 왜 컨텍스트 스위칭을 사용하는가?**

하나의 프로세스가 입출력을 기다리는 동안 CPU까지 쉬게 하는 것보다, 다른 프로세스를 실행하는 것이 전체적인 자원 활용에 유리하기 때문이다.

단, 컨텍스트 스위칭이 많을수록 무조건 좋은 것은 아니며 적절한 스케줄링이 필요하다.

### 2-4. 프로세스 상태(Process State)

운영체제는 프로세스가 현재 어떤 상황인지 구분하여 관리한다.

| 상태 | 의미 |
| :--- | :--- |
| New(생성) | 프로세스가 생성되는 상태 |
| Ready(준비) | CPU 할당을 기다리는 상태 |
| Running(실행) | CPU에서 실행 중인 상태 |
| Waiting(대기) | 입출력이나 특정 사건의 완료를 기다리는 상태 |
| Terminated(종료) | 실행이 종료된 상태 |

```mermaid
stateDiagram-v2
    [*] --> New
    New --> Ready: 생성 완료
    Ready --> Running: CPU 할당
    Running --> Ready: 선점 / 시간 만료
    Running --> Waiting: I/O 요청
    Waiting --> Ready: I/O 완료
    Running --> Terminated: 실행 종료
    Terminated --> [*]
```

#### 프로세스 상태 전이(State Transition)

프로세스는 실행 과정에서 상태가 변경된다.

| 상태 전이 | 발생 상황 |
| :--- | :--- |
| New → Ready | 프로세스 생성 완료 |
| Ready → Running | 스케줄러가 CPU 할당 |
| Running → Ready | CPU 사용 시간 만료 또는 선점 |
| Running → Waiting | 입출력 등의 작업 완료 대기 |
| Waiting → Ready | 기다리던 작업 완료 |
| Running → Terminated | 프로세스 종료 |

#### Ready와 Waiting의 차이는 무엇인가?

두 상태 모두 CPU를 사용하지 않는다는 공통점이 있다.

하지만 Ready는 CPU만 할당받으면 실행할 수 있는 상태이고, Waiting은 입출력 등의 작업이 완료되어야 다시 실행할 수 있는 상태이다.

**궁금증: 입출력이 완료되면 바로 Running 상태가 되는가?**

일반적으로 Waiting에서 Ready로 변경된다.

이후 CPU 스케줄러에 의해 선택되면 Running 상태로 전환된다.

### 2-5. 실제 동작 예시: 파일 읽기

프로세스 A가 파일을 읽는 상황을 가정한다.

```mermaid
flowchart TD
    A["프로세스 A 실행<br/>Running"]
    B["파일 읽기 요청"]
    C["I/O 완료 대기<br/>Waiting"]
    D["다른 프로세스 B 실행"]
    E["파일 읽기 완료"]
    F["프로세스 A<br/>Ready"]
    G["CPU 재할당"]
    H["프로세스 A<br/>Running"]

    A --> B --> C
    C --> D
    D --> E --> F --> G --> H

    style C fill:#fef3c7,stroke:#d97706,color:#78350f
    style F fill:#dbeafe,stroke:#2563eb,color:#1e3a8a
```

이 과정에서 운영체제는 PCB를 통해 작업의 상태를 관리하고, 스케줄링과 컨텍스트 스위칭을 통해 CPU를 효율적으로 사용한다.

※ 실제로는 캐시에 데이터가 있거나 비동기 입출력을 사용하는 경우 Waiting 상태로 전환되지 않을 수도 있다.

**보충 참고**
- [gyoogle - CPU Scheduling](https://github.com/gyoogle/tech-interview-for-developer/blob/master/Computer%20Science/Operating%20System/CPU%20Scheduling.md)
- [Linux Kernel - Processes](https://linux-kernel-labs.github.io/refs/heads/master/lectures/processes.html)

---

## 3. 실무 / 면접 핵심 포인트

> 면접관이 자주 묻는 질문과 이에 대한 답변을 정리합니다.

### Q1. PCB란 무엇이며 왜 필요한가?

- **A**: PCB는 운영체제가 프로세스를 관리하기 위해 사용하는 자료구조입니다. 프로세스의 PID, 실행 상태, 레지스터 정보, 스케줄링 정보 등을 저장합니다. 이를 통해 운영체제는 여러 프로세스의 상태를 관리하고 실행을 중단한 작업을 나중에 다시 이어갈 수 있습니다.

### Q2. 컨텍스트 스위칭이란 무엇이며 어떤 비용이 발생하는가?

- **A**: 컨텍스트 스위칭은 현재 실행 중인 작업의 상태를 저장하고 다른 작업의 상태를 복원하여 CPU 실행 대상을 변경하는 과정입니다. 이 과정에서 레지스터 상태의 저장과 복원, 캐시 효율 저하 등의 오버헤드가 발생할 수 있습니다.

### Q3. Ready와 Waiting 상태의 차이와 전이 과정을 설명하시오.

- **A**: Ready는 CPU를 할당받으면 실행할 수 있는 상태이고, Waiting은 입출력 등의 작업이 완료되기를 기다리는 상태입니다. Waiting 상태의 프로세스는 작업이 완료되면 Ready 상태로 전환되며, 이후 스케줄러가 CPU를 할당하면 Running 상태가 됩니다.

### 학습하며 느낀 점

PCB와 컨텍스트 스위칭의 관계를 중심으로 운영체제가 여러 프로세스를 관리하는 과정을 정리했다.

특히 컨텍스트 스위칭은 단순히 CPU를 다른 작업에 할당하는 것이 아니라 기존 작업의 실행 상태를 보존하고 다음 작업의 상태를 복원하는 과정이라는 점을 이해했다.

또한 Ready와 Waiting의 차이를 확인하면서 프로세스가 CPU를 사용하지 않는 이유에 따라 운영체제의 관리 방식이 달라진다는 점을 알게 되었다.

---

## 4. 오프라인 모임 Q&A 기록 (발표 후 작성)

> 스터디원들과 나눈 질문이나 토론 내용을 발표 후 작성.

- **Q (스터디원 A)**:
- **A (발표자)**:
- **느낀 점 / 보충할 점**:
