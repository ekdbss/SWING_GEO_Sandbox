import pandas as pd
import streamlit as st

from components.charts import brand_bar, brand_radar, show_plot
from components.layout import apply_theme, page_header, research_notice


DATA_PATH = "data/brand_benchmark.csv"
DIMENSIONS = ["Structure", "Credibility", "Semantic Richness", "Consistency", "Clarity", "Freshness"]


@st.cache_data
def load_brand_data() -> pd.DataFrame:
    return pd.read_csv(DATA_PATH)


apply_theme()

page_header(
    "브랜드 비교",
    "더미 데이터를 사용해 여러 브랜드의 콘텐츠를 동일한 Framework 기준으로 비교합니다. 실제 브랜드 성과나 실제 AI 검색 결과를 의미하지 않습니다.",
)
research_notice()

df = load_brand_data()
selected = st.multiselect("비교할 브랜드", options=df["brand"].tolist(), default=df["brand"].tolist())

if not selected:
    st.warning("비교할 브랜드를 하나 이상 선택해주세요.")
    st.stop()

filtered = df[df["brand"].isin(selected)].reset_index(drop=True)

st.markdown("### AI Readiness Score 비교")
show_plot(brand_bar(filtered), key="brand_score_bar")

st.markdown("### Framework 차원별 레이더 비교")
show_plot(brand_radar(filtered, DIMENSIONS), key="brand_radar")

st.markdown("### 비교 데이터")
st.dataframe(filtered, use_container_width=True, hide_index=True)

st.markdown("### 발표에서 사용할 해석 예시")
best = filtered.sort_values("AI Readiness Score", ascending=False).iloc[0]
weak_dimension = min(DIMENSIONS, key=lambda dimension: filtered[dimension].mean())
st.info(
    f"현재 더미 데이터에서는 {best['brand']}가 가장 높은 AI Readiness Score를 보입니다. "
    f"선택한 브랜드들의 평균 기준으로는 {weak_dimension} 항목이 상대적으로 낮아, "
    "인터뷰 이후 해당 차원을 더 세밀하게 정의해볼 수 있습니다."
)

