import streamlit as st

from components.charts import bar_chart, radar_chart, readiness_gauge, show_plot
from components.layout import apply_theme, page_header, research_notice, rule_status_label
from framework.recommendations import recommendations_for_dimensions, recommendations_for_rule
from framework.scoring import evaluate_content


SAMPLE_TITLE = "2026년 기준, 대학생 팀 프로젝트를 위한 AI 노트 정리 도구"
SAMPLE_BODY = """# 문제
대학생 팀 프로젝트에서는 회의록, 자료 조사, 발표 준비 내용이 여러 문서에 흩어져 정리 시간이 길어집니다.

# 해결 방식
- 회의 음성을 텍스트로 변환하고 핵심 결정 사항을 자동 요약합니다.
- 역할별 할 일과 마감일을 표로 정리합니다.
- 팀원이 자주 묻는 질문을 FAQ 형태로 저장합니다.

# 근거
2026년 6월 기준 내부 사용자 테스트 30건에서 회의록 정리 시간이 평균 35% 줄었다는 조사 결과를 확인했습니다.
출처: 팀 자체 사용성 테스트 기록

# FAQ
Q: 발표 준비에도 사용할 수 있나요?
A: 회의 요약, 근거 정리, 발표 목차 초안 작성에 활용할 수 있습니다.
"""


apply_theme()

page_header(
    "콘텐츠 평가",
    "사용자가 입력한 콘텐츠를 우리 연구팀의 AI-Friendly Content Framework 기준으로 분석합니다. 점수보다 중요한 것은 왜 그런 결과가 나왔는지 이해하는 것입니다.",
)
research_notice()

if "content_title" not in st.session_state:
    st.session_state["content_title"] = SAMPLE_TITLE
if "content_body" not in st.session_state:
    st.session_state["content_body"] = SAMPLE_BODY

with st.sidebar:
    st.markdown("### 평가 설정")
    threshold = st.slider("Rule Check 보완 기준", min_value=50, max_value=85, value=70, step=5)
    st.caption("기준값은 발표 시연용으로 조정할 수 있습니다.")

input_col, guide_col = st.columns([1.35, 0.65])
with input_col:
    title = st.text_input("콘텐츠 제목", key="content_title")
    body = st.text_area("콘텐츠 본문", key="content_body", height=360)
    analyze_clicked = st.button("Framework 기준으로 분석하기", type="primary", use_container_width=True)

with guide_col:
    st.markdown("### 입력 예시")
    st.markdown(
        """
        - 제목, 소제목, 본문을 함께 넣으면 구조 점수가 더 잘 계산됩니다.
        - 출처, 수치, 기준 날짜, FAQ가 있으면 Rule Check에서 확인됩니다.
        - 현재 평가는 임시 규칙 기반이며 실제 AI 검색 판단이 아닙니다.
        """
    )
    if st.button("예시 콘텐츠 다시 불러오기", use_container_width=True):
        st.session_state["content_title"] = SAMPLE_TITLE
        st.session_state["content_body"] = SAMPLE_BODY
        st.rerun()

if analyze_clicked or body.strip():
    result = evaluate_content(title, body)

    st.markdown("### AI Readiness Score")
    score_col, radar_col = st.columns([0.8, 1.2])
    with score_col:
        show_plot(readiness_gauge(result.overall_score), key="gauge")
        st.success(result.summary)
    with radar_col:
        show_plot(radar_chart(result.dimension_scores), key="radar")

    st.markdown("### 차원별 점수")
    show_plot(bar_chart(result.dimension_scores), key="bar")

    st.markdown("### Rule Check")
    for rule_result in result.rule_results:
        label, css_class = rule_status_label(rule_result.status)
        if rule_result.score < threshold and rule_result.status == "pass":
            label, css_class = "⚠️ 보완", "status-warn"
        st.markdown(
            f"""
            <div class="rule-row">
                <div class="rule-id">{rule_result.rule_id}</div>
                <div>
                    <strong>{rule_result.title}</strong><br>
                    <span style="color:#64748b">{rule_result.evidence}</span><br>
                    <span style="color:#2563eb;font-size:13px;">제안: {rule_result.recommendation}</span>
                </div>
                <div class="{css_class}">{label}<br><span style="color:#64748b">{rule_result.score}/100</span></div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown("### 개선 제안")
    weak_rules = [item for item in result.rule_results if item.score < threshold]
    if not weak_rules:
        st.info("현재 기준에서는 큰 미충족 Rule이 없습니다. 인터뷰 결과가 반영되면 더 세밀하게 재평가할 수 있습니다.")
    else:
        for item in weak_rules:
            with st.expander(f"{item.rule_id}. {item.title}"):
                for recommendation in recommendations_for_rule(item.rule_id):
                    st.write(f"- {recommendation}")

    st.markdown("### 차원별 보완 방향")
    for recommendation in recommendations_for_dimensions(result.dimension_scores, threshold=threshold):
        st.write(f"- {recommendation}")

    st.markdown("### 평가 과정에서 감지한 단서")
    feature_cols = st.columns(4)
    feature_cols[0].metric("소제목", result.features["heading_count"])
    feature_cols[1].metric("목록 항목", result.features["bullet_count"])
    feature_cols[2].metric("출처/링크", result.features["url_count"])
    feature_cols[3].metric("날짜 단서", result.features["date_count"])

    st.markdown("#### 반복적으로 등장한 주요 용어")
    if result.features["top_terms"]:
        st.write(", ".join([f"{term}({count})" for term, count in result.features["top_terms"]]))
    else:
        st.write("주요 용어가 충분히 감지되지 않았습니다.")
