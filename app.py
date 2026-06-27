import streamlit as st

from components.layout import apply_theme, card, flow_diagram, metric_card, page_header, research_notice


apply_theme()

page_header(
    "AI-Friendly Content Framework Lab",
    "Agentic AI 환경에서 콘텐츠가 어떻게 이해되고 선택될 수 있는지, 우리 연구팀의 임시 Framework로 분석하고 시각화하는 발표용 웹 프로토타입입니다.",
)
research_notice()

metric_cols = st.columns(4)
with metric_cols[0]:
    metric_card("Framework Rules", "7")
with metric_cols[1]:
    metric_card("Evaluation Dimensions", "6")
with metric_cols[2]:
    metric_card("Dummy Brands", "5")
with metric_cols[3]:
    metric_card("Prototype Scope", "Research")

st.markdown("### 연구 스토리")
flow_diagram(
    [
        ("문헌 조사", "AI 검색과 추천 환경에서 언급되는 콘텐츠 선택 단서를 조사합니다."),
        ("현직자 인터뷰", "IT 업계 실무자가 실제로 중요하게 보는 요소를 수집합니다."),
        ("Framework 정의", "문헌과 인터뷰를 종합해 연구팀만의 평가 규칙을 만듭니다."),
        ("브랜드 분석", "브랜드 콘텐츠를 동일한 기준으로 비교합니다."),
        ("AI Readiness Score", "교육용 점수로 강점과 보완점을 설명합니다."),
        ("웹 프로토타입", "발표와 수업에서 Framework를 직접 체험합니다."),
    ]
)

st.markdown("### 발표 시연 흐름")
col1, col2, col3 = st.columns(3)
with col1:
    card(
        "1. 문제 제기",
        "기존 SEO가 키워드와 노출 중심이었다면, Agentic AI 환경에서는 구조화된 의미, 근거, 질문 대응력이 더 중요해질 수 있다는 연구 질문을 제시합니다.",
    )
with col2:
    card(
        "2. Framework 체험",
        "사용자가 콘텐츠를 입력하면 Clarity, Structure, Credibility, Consistency, Freshness, Semantic Richness 관점에서 임시 점수를 보여줍니다.",
    )
with col3:
    card(
        "3. 개선 방향",
        "Rule Check와 개선 제안을 통해 어떤 콘텐츠가 연구팀 기준에서 더 AI-Friendly하게 보이는지 설명합니다.",
    )

st.markdown("### 프로토타입 설계 원칙")
principle_cols = st.columns(2)
with principle_cols[0]:
    st.markdown(
        """
        - 실제 AI 검색 알고리즘을 재현하지 않습니다.
        - 점수는 연구 목적의 임시 평가 기준입니다.
        - 사용자가 왜 그런 결과가 나왔는지 이해할 수 있도록 근거를 함께 보여줍니다.
        """
    )
with principle_cols[1]:
    st.markdown(
        """
        - 규칙과 가중치는 `framework/rules.py`에서 관리합니다.
        - 점수 계산은 `framework/scoring.py`에 분리했습니다.
        - 인터뷰 결과가 나오면 Framework 정의만 교체하기 쉽도록 구성했습니다.
        """
    )

st.markdown('<div class="thin-rule"></div>', unsafe_allow_html=True)
st.caption("왼쪽 사이드바에서 프로젝트 소개, Framework, 콘텐츠 평가, 브랜드 비교, 전문가 인터뷰 Placeholder를 확인할 수 있습니다.")

