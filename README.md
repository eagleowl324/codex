# DB JOIN Playground

데이터베이스 JOIN(Inner/Left/Right/Full/Cross/Self)을 시각적으로 이해하기 위한 학습 앱입니다.

## 실행 방법

### 1) 가장 쉬운 방법 (권장)
- `index.html` 파일을 브라우저로 직접 열기

### 2) 로컬 서버로 실행
```bash
python3 -m http.server 4173
```
브라우저에서 `http://localhost:4173` 접속.

## 주요 기능
- 같은 샘플 데이터에서 JOIN 종류별 결과 즉시 비교
- 매칭/미매칭 행 색상 하이라이트
- SELF JOIN 전용 직원-매니저 예시 제공
- 실행 오류 메시지 표시로 문제 원인 확인 가능
