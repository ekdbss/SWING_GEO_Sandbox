# AI-Friendly Content Framework Lab

Streamlit 기반의 교육 및 연구용 웹 프로토타입입니다. 이 프로젝트는 실제 AI 검색 알고리즘을 구현하거나 재현하지 않고, 연구팀이 제안한 **AI-Friendly Content Framework**를 체험하고 시각화하는 데 목적이 있습니다.

## 핵심 기능

- 프로젝트 소개와 연구 진행 과정 시각화
- AI-Friendly Content Framework 규칙 소개
- 콘텐츠 입력 기반 AI Readiness Score 계산
- Radar, Gauge, Bar Chart 기반 점수 시각화
- Rule Check 체크리스트와 개선 제안
- 더미 브랜드 비교
- 전문가 인터뷰 결과 반영을 위한 Placeholder UI

## 실행 방법

```bash
pip install -r requirements.txt
streamlit run app.py
```

## 프로젝트 구조

```text
app.py
pages/
components/
framework/
utils/
data/
assets/
```

## Framework 수정 위치

- 규칙과 가중치: `framework/rules.py`
- 점수 계산 로직: `framework/scoring.py`
- 개선 제안 문구: `framework/recommendations.py`
- 브랜드 비교 더미 데이터: `data/brand_benchmark.csv`

## 연구상 주의 문구

웹사이트의 모든 점수와 설명은 **우리 연구팀이 제안한 연구 목적의 평가 기준**입니다. 실제 AI 검색, 추천, 랭킹 시스템의 판단 결과를 의미하지 않습니다.

