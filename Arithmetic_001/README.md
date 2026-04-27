# Arithmetic_001

콘솔 기반 사칙연산기. UI/DB 없이 순수 로직으로 구성되어 있고, 도메인 → 서비스 → CLI의 3계층으로 SRP를 분리했다.

## 디렉터리

```
Arithmetic_001/
├── src/arithmetic/
│   ├── domain/      # 연산 규칙
│   ├── services/    # 파서, 계산기 오케스트레이션
│   └── cli/         # 입출력
└── tests/           # pytest 단위 테스트
```

## 사용

```bash
# REPL
python -m arithmetic

# 일회성
python -m arithmetic "1 + 2"
```

종료: `exit`, `quit`, `q`.

## 테스트

```bash
pytest Arithmetic_001/tests
```
