import pandas as pd
import streamlit as st

from components.layout import apply_theme, card, flow_diagram, page_header, research_notice


apply_theme()

page_header(
    "프로젝트 소개",
    "이 연구는 AI가 콘텐츠를 선택하는 실제 알고리즘을 재현하는 것이 아니라, 문헌 조사와 인터뷰를 바탕으로 교육용 평가 Framework를 설계하는 데 목적이 있습니다.",
)
research_notice()

st.markdown("### Agentic AI란 무엇인가")
col1, col2 = st.columns(2)
with col1:
    card(
        "Agentic AI",
        "사용자의 목표를 이해하고, 정보를 찾고, 비교하고, 다음 행동을 제안하는 방향으로 작동하는 AI 활용 환경을 가리킵니다.",
    )
with col2:
    card(
        "콘텐츠 관점의 변화",
        "콘텐츠는 사람에게만 매력적으로 보이는 것을 넘어, 구조와 근거가 분명해 AI가 의미를 파악하기 쉬운 형태로 정리될 필요가 있습니다.",
    )

st.markdown("### 기존 SEO와 AI 검색 환경의 차이")
comparison = pd.DataFrame(
    [
        {
            "구분": "목표",
            "기존 SEO": "검색 결과 상위 노출과 클릭 유도",
            "AI 검색 환경": "질문 맥락에 맞는 정보 이해, 선택, 요약 가능성",
        },
        {
            "구분": "중요 단서",
            "기존 SEO": "키워드, 링크, 메타 태그, 페이지 권위",
            "AI 검색 환경": "명확한 주제, 구조화, 근거, 최신성, 질문 대응력",
        },
        {
            "구분": "콘텐츠 작성 방식",
            "기존 SEO": "검색어 중심의 최적화",
            "AI 검색 환경": "문맥과 의미 단위를 명확히 드러내는 설명",
        },
        {
            "구분": "평가 관점",
            "기존 SEO": "랭킹과 트래픽 성과",
            "AI 검색 환경": "연구팀 Framework 기준의 AI Readiness 설명",
        },
    ]
)
st.dataframe(comparison, use_container_width=True, hide_index=True)

st.markdown("### 왜 AI-Friendly Content Framework가 필요한가")
need_cols = st.columns(3)
with need_cols[0]:
    card("공통 언어", "문헌 조사, 인터뷰, 콘텐츠 분석 결과를 하나의 기준으로 연결합니다.")
with need_cols[1]:
    card("교육적 체험", "추상적인 AI 검색 환경 변화를 사용자가 직접 점수와 Rule Check로 이해하게 합니다.")
with need_cols[2]:
    card("수정 가능성", "인터뷰 결과에 따라 규칙, 가중치, 설명 문구를 계속 업데이트할 수 있습니다.")

st.markdown("### 연구 진행 과정")
flow_diagram(
    [
        ("문헌 조사", "AI 검색 및 추천 시스템 관련 사례와 논의를 정리"),
        ("현직자 인터뷰", "실무 관점에서 중요한 콘텐츠 요소 수집"),
        ("Framework 정의", "AI-Friendly Content Framework 규칙과 차원 설계"),
        ("브랜드 콘텐츠 분석", "브랜드별 콘텐츠를 동일한 기준으로 비교"),
        ("AI Readiness Score 계산", "교육용 점수와 근거 설명 생성"),
        ("교육용 웹 프로토타입", "발표와 수업에서 Framework 체험"),
    ]
)

st.markdown("### 발표에서 강조할 메시지")
st.info(
    "이 프로토타입은 정답을 말하는 시스템이 아니라, 우리 연구팀이 세운 가설과 평가 기준을 관찰 가능한 형태로 바꾸는 연구 도구입니다."
)

