import pandas as pd
import streamlit as st

from components.layout import apply_theme, page_header, research_notice
from framework.rules import DEFAULT_RULES, DIMENSION_WEIGHTS, rules_as_records


apply_theme()

page_header(
    "AI-Friendly Content Framework",
    "현재 화면의 규칙은 인터뷰 이전 단계의 예시 규칙입니다. 향후 현직자 인터뷰 결과에 따라 규칙, 설명, 가중치가 바뀔 수 있도록 별도 모듈로 관리합니다.",
)
research_notice()

st.markdown("### Framework Rules")
for rule in DEFAULT_RULES:
    st.markdown(
        f"""
        <div class="rule-row">
            <div class="rule-id">{rule.id}</div>
            <div>
                <strong>{rule.title}</strong><br>
                <span style="color:#64748b">{rule.description}</span><br>
                <span style="color:#2563eb;font-size:13px;">Interview hook: {rule.interview_note}</span>
            </div>
            <div><strong>{rule.dimension}</strong><br><span style="color:#64748b">weight {rule.weight:.2f}</span></div>
        </div>
        """,
        unsafe_allow_html=True,
    )

st.markdown("### 평가 차원과 가중치")
weights_df = pd.DataFrame(
    [{"Dimension": key, "Weight": value, "Percent": f"{value * 100:.0f}%"} for key, value in DIMENSION_WEIGHTS.items()]
)
st.dataframe(weights_df, use_container_width=True, hide_index=True)

st.markdown("### 규칙 데이터 구조")
rules_df = pd.DataFrame(rules_as_records())
st.dataframe(rules_df, use_container_width=True, hide_index=True)

st.markdown("### 인터뷰 결과 반영 포인트")
st.markdown(
    """
    - 현직자가 강조한 항목은 `framework/rules.py`에서 규칙 설명과 가중치로 반영합니다.
    - 평가 로직을 더 정교하게 만들 때는 `framework/scoring.py`에서 각 Rule의 신호를 수정합니다.
    - 개선 제안 문구는 `framework/recommendations.py`에서 관리합니다.
    - 산업별 기준이 필요해지면 `DEFAULT_RULES`를 복제해 분야별 Framework로 확장할 수 있습니다.
    """
)

