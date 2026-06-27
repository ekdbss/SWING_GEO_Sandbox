import streamlit as st

from components.layout import apply_theme, card, page_header, research_notice


apply_theme()

page_header(
    "전문가 인터뷰 Placeholder",
    "현재는 인터뷰 이전 단계이므로 입력 구조와 반영 위치만 설계합니다. 인터뷰가 끝나면 이 페이지에 요약, 핵심 인사이트, Framework 수정 사항을 추가할 수 있습니다.",
)
research_notice()

st.markdown("### 향후 인터뷰 결과 정리 구조")
cols = st.columns(2)
with cols[0]:
    card(
        "인터뷰 요약",
        "참여자 역할, 산업군, 담당 업무, AI 검색/추천과의 접점을 간단히 기록합니다.",
    )
with cols[1]:
    card(
        "핵심 인사이트",
        "여러 인터뷰에서 반복적으로 등장한 콘텐츠 선택 단서와 우선순위를 정리합니다.",
    )

cols = st.columns(2)
with cols[0]:
    card(
        "공통 의견",
        "현직자들이 공통으로 중요하다고 말한 구조화, 신뢰성, 최신성, 사용자 질문 패턴을 모읍니다.",
    )
with cols[1]:
    card(
        "Framework 수정 사항",
        "추가/삭제/분리할 Rule, 가중치 변경 이유, 평가 로직 수정 근거를 기록합니다.",
    )

st.markdown("### 인터뷰 기록 템플릿")
with st.form("interview_placeholder_form"):
    role = st.text_input("인터뷰이 역할", placeholder="예: AI 서비스 기획자, 검색 엔지니어, 콘텐츠 전략가")
    insight = st.text_area("핵심 인사이트", placeholder="예: AI 검색에서는 출처보다 문맥 일관성이 먼저 중요하게 작동할 수 있다.")
    affected_rule = st.selectbox("영향을 받을 Framework 영역", ["Clarity", "Structure", "Credibility", "Consistency", "Freshness", "Semantic Richness"])
    change_reason = st.text_area("평가 기준 변경 이유", placeholder="인터뷰에서 확인한 근거를 바탕으로 어떤 Rule을 어떻게 바꿀지 적습니다.")
    submitted = st.form_submit_button("임시 기록 미리보기")

if submitted:
    st.markdown("### 인터뷰 반영 미리보기")
    st.write(f"**역할:** {role or '미입력'}")
    st.write(f"**핵심 인사이트:** {insight or '미입력'}")
    st.write(f"**영향 영역:** {affected_rule}")
    st.write(f"**변경 이유:** {change_reason or '미입력'}")
    st.caption("현재 폼은 Placeholder이므로 파일 저장은 하지 않습니다. 추후 CSV 또는 Google Sheets 연동으로 확장할 수 있습니다.")

st.markdown("### 인터뷰 이후 업데이트 아이디어")
st.markdown(
    """
    - 인터뷰 인사이트별로 관련 Rule을 연결하는 태그 시스템을 추가합니다.
    - Framework 버전을 `v0.1`, `v0.2`처럼 관리해 발표에서 연구 발전 과정을 보여줍니다.
    - 인터뷰 전/후 가중치 변화를 막대그래프로 비교합니다.
    - 브랜드 비교 데이터에 인터뷰 기반 코멘트를 붙여 정성 분석과 정량 점수를 함께 보여줍니다.
    """
)

