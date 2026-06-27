import pandas as pd
import plotly.graph_objects as go
import streamlit as st


BLUE = "#2563eb"
LIGHT_BLUE = "rgba(37, 99, 235, 0.16)"
GRID = "#dbe4f0"


def readiness_gauge(score: int) -> go.Figure:
    fig = go.Figure(
        go.Indicator(
            mode="gauge+number",
            value=score,
            number={"suffix": " / 100", "font": {"size": 42, "color": "#0f172a"}},
            gauge={
                "axis": {"range": [0, 100], "tickwidth": 1, "tickcolor": "#94a3b8"},
                "bar": {"color": BLUE},
                "bgcolor": "#ffffff",
                "borderwidth": 1,
                "bordercolor": GRID,
                "steps": [
                    {"range": [0, 50], "color": "#fee2e2"},
                    {"range": [50, 70], "color": "#fef3c7"},
                    {"range": [70, 85], "color": "#dbeafe"},
                    {"range": [85, 100], "color": "#dcfce7"},
                ],
            },
        )
    )
    fig.update_layout(height=270, margin=dict(l=24, r=24, t=24, b=24), paper_bgcolor="white")
    return fig


def radar_chart(scores: dict[str, int], title: str = "Framework Dimension Radar") -> go.Figure:
    categories = list(scores.keys())
    values = list(scores.values())
    fig = go.Figure()
    fig.add_trace(
        go.Scatterpolar(
            r=values + [values[0]],
            theta=categories + [categories[0]],
            fill="toself",
            fillcolor=LIGHT_BLUE,
            line=dict(color=BLUE, width=3),
            name=title,
        )
    )
    fig.update_layout(
        polar=dict(radialaxis=dict(visible=True, range=[0, 100], gridcolor=GRID)),
        showlegend=False,
        height=420,
        margin=dict(l=40, r=40, t=40, b=40),
        paper_bgcolor="white",
    )
    return fig


def bar_chart(scores: dict[str, int], title: str = "Dimension Scores") -> go.Figure:
    df = pd.DataFrame({"dimension": list(scores.keys()), "score": list(scores.values())})
    fig = go.Figure(
        go.Bar(
            x=df["score"],
            y=df["dimension"],
            orientation="h",
            marker_color=BLUE,
            text=df["score"],
            textposition="outside",
            hovertemplate="%{y}: %{x}<extra></extra>",
        )
    )
    fig.update_xaxes(range=[0, 105], gridcolor=GRID, title=None)
    fig.update_yaxes(title=None, autorange="reversed")
    fig.update_layout(
        title=title,
        height=360,
        margin=dict(l=20, r=45, t=48, b=20),
        paper_bgcolor="white",
        plot_bgcolor="white",
    )
    return fig


def brand_radar(df: pd.DataFrame, dimensions: list[str]) -> go.Figure:
    fig = go.Figure()
    palette = ["#2563eb", "#0f766e", "#9333ea", "#ea580c", "#dc2626"]
    for idx, row in df.iterrows():
        values = [row[dimension] for dimension in dimensions]
        color = palette[idx % len(palette)]
        fig.add_trace(
            go.Scatterpolar(
                r=values + [values[0]],
                theta=dimensions + [dimensions[0]],
                mode="lines+markers",
                line=dict(color=color, width=2),
                name=row["brand"],
            )
        )
    fig.update_layout(
        polar=dict(radialaxis=dict(visible=True, range=[0, 100], gridcolor=GRID)),
        height=470,
        margin=dict(l=40, r=40, t=30, b=40),
        paper_bgcolor="white",
    )
    return fig


def brand_bar(df: pd.DataFrame, metric: str = "AI Readiness Score") -> go.Figure:
    ordered = df.sort_values(metric, ascending=True)
    fig = go.Figure(
        go.Bar(
            x=ordered[metric],
            y=ordered["brand"],
            orientation="h",
            marker_color=BLUE,
            text=ordered[metric],
            textposition="outside",
            hovertemplate="%{y}: %{x}<extra></extra>",
        )
    )
    fig.update_xaxes(range=[0, 105], gridcolor=GRID)
    fig.update_layout(
        height=360,
        margin=dict(l=20, r=45, t=30, b=20),
        paper_bgcolor="white",
        plot_bgcolor="white",
    )
    return fig


def show_plot(fig: go.Figure, key: str | None = None) -> None:
    st.plotly_chart(fig, use_container_width=True, key=key)

