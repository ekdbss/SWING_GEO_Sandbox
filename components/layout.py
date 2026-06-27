import streamlit as st


def apply_theme() -> None:
    st.set_page_config(
        page_title="AI-Friendly Content Framework",
        page_icon="🔎",
        layout="wide",
        initial_sidebar_state="expanded",
    )
    st.markdown(
        """
        <style>
        :root {
            --accent: #2563eb;
            --accent-soft: #eff6ff;
            --text: #0f172a;
            --muted: #64748b;
            --line: #dbe4f0;
            --surface: #ffffff;
        }
        .stApp {
            background: linear-gradient(180deg, #ffffff 0%, #f8fbff 42%, #ffffff 100%);
            color: var(--text);
        }
        section[data-testid="stSidebar"] {
            background: #f8fafc;
            border-right: 1px solid #e2e8f0;
        }
        .block-container {
            padding-top: 2rem;
            padding-bottom: 4rem;
            max-width: 1180px;
        }
        h1, h2, h3 {
            letter-spacing: 0;
            color: var(--text);
        }
        .research-badge {
            display: inline-flex;
            align-items: center;
            gap: 8px;
            padding: 6px 10px;
            border-radius: 999px;
            background: var(--accent-soft);
            color: #1d4ed8;
            border: 1px solid #bfdbfe;
            font-size: 13px;
            font-weight: 700;
            margin-bottom: 12px;
        }
        .page-subtitle {
            color: var(--muted);
            font-size: 18px;
            line-height: 1.65;
            max-width: 880px;
            margin-bottom: 22px;
        }
        .card {
            background: var(--surface);
            border: 1px solid #e2e8f0;
            border-radius: 8px;
            padding: 20px;
            box-shadow: 0 8px 24px rgba(15, 23, 42, 0.04);
            height: 100%;
        }
        .card h3 {
            font-size: 18px;
            margin: 0 0 8px 0;
        }
        .card p {
            color: var(--muted);
            margin: 0;
            line-height: 1.62;
        }
        .notice {
            background: #eff6ff;
            border: 1px solid #bfdbfe;
            border-radius: 8px;
            padding: 15px 16px;
            color: #1e3a8a;
            line-height: 1.65;
            margin: 16px 0 24px;
        }
        .thin-rule {
            border-top: 1px solid var(--line);
            margin: 20px 0;
        }
        .metric-card {
            background: #ffffff;
            border: 1px solid #dbeafe;
            border-radius: 8px;
            padding: 18px;
            box-shadow: 0 8px 22px rgba(37, 99, 235, 0.05);
        }
        .metric-card .label {
            color: var(--muted);
            font-size: 13px;
            font-weight: 700;
            margin-bottom: 6px;
        }
        .metric-card .value {
            color: #1d4ed8;
            font-size: 30px;
            font-weight: 850;
            line-height: 1.05;
        }
        .flow {
            display: grid;
            grid-template-columns: repeat(6, minmax(120px, 1fr));
            gap: 10px;
            margin: 18px 0 28px;
        }
        .flow-step {
            background: #ffffff;
            border: 1px solid #dbeafe;
            border-radius: 8px;
            padding: 14px;
            min-height: 110px;
        }
        .flow-step .num {
            color: #2563eb;
            font-weight: 850;
            font-size: 13px;
            margin-bottom: 8px;
        }
        .flow-step .title {
            color: #0f172a;
            font-weight: 800;
            line-height: 1.35;
            margin-bottom: 6px;
        }
        .flow-step .desc {
            color: #64748b;
            font-size: 13px;
            line-height: 1.45;
        }
        .rule-row {
            display: grid;
            grid-template-columns: 76px 1fr 128px;
            gap: 12px;
            align-items: start;
            border: 1px solid #e2e8f0;
            border-radius: 8px;
            padding: 14px;
            background: #ffffff;
            margin-bottom: 10px;
        }
        .rule-id {
            color: #2563eb;
            background: #eff6ff;
            border-radius: 6px;
            padding: 6px 8px;
            font-weight: 850;
            text-align: center;
        }
        .status-pass { color: #047857; font-weight: 850; }
        .status-warn { color: #b45309; font-weight: 850; }
        .status-fail { color: #b91c1c; font-weight: 850; }
        @media (max-width: 900px) {
            .flow {
                grid-template-columns: repeat(2, minmax(120px, 1fr));
            }
            .rule-row {
                grid-template-columns: 1fr;
            }
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def page_header(title: str, subtitle: str, badge: str = "교육 및 연구용 프로토타입") -> None:
    st.markdown(f'<div class="research-badge">{badge}</div>', unsafe_allow_html=True)
    st.title(title)
    st.markdown(f'<div class="page-subtitle">{subtitle}</div>', unsafe_allow_html=True)


def research_notice() -> None:
    st.markdown(
        """
        <div class="notice">
        이 웹 프로토타입은 실제 AI 검색 알고리즘을 구현하거나 재현하지 않습니다.
        화면의 점수와 설명은 우리 연구팀이 제안한 AI-Friendly Content Framework를
        교육 및 실험 목적으로 체험하기 위한 임시 평가 기준입니다.
        </div>
        """,
        unsafe_allow_html=True,
    )


def card(title: str, body: str) -> None:
    st.markdown(
        f"""
        <div class="card">
            <h3>{title}</h3>
            <p>{body}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def metric_card(label: str, value: str) -> None:
    st.markdown(
        f"""
        <div class="metric-card">
            <div class="label">{label}</div>
            <div class="value">{value}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def flow_diagram(steps: list[tuple[str, str]]) -> None:
    for row_start in range(0, len(steps), 3):
        row = steps[row_start : row_start + 3]
        columns = st.columns(len(row))
        for offset, (title, desc) in enumerate(row):
            step_number = row_start + offset + 1
            with columns[offset]:
                with st.container(border=True):
                    st.caption(f"STEP {step_number}")
                    st.markdown(f"**{title}**")
                    st.write(desc)


def rule_status_label(status: str) -> tuple[str, str]:
    if status == "pass":
        return "✅ 충족", "status-pass"
    if status == "warn":
        return "⚠️ 보완", "status-warn"
    return "❌ 미충족", "status-fail"
