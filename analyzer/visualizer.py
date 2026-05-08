"""Visualization functions for disruption readiness assessment."""

from typing import Dict
import plotly.graph_objects as go
from analyzer.framework import DIMENSIONS


# ──────────────────────────────────────
# COLOR PALETTE
# ──────────────────────────────────────
ACCENT_1 = "#06d6a0"
ACCENT_2 = "#118ab2"
ACCENT_3 = "#7b2ff7"
ACCENT_4 = "#f72585"
BG_DARK = "#0a0e1a"
BG_CARD = "#111827"
TEXT_PRIMARY = "#e2e8f0"
TEXT_SECONDARY = "#94a3b8"
GRID_COLOR = "rgba(255,255,255,0.06)"
BORDER_COLOR = "rgba(255,255,255,0.08)"


def _score_color(score: int) -> str:
    """Return a gradient-mapped color for a score value."""
    palette = {
        1: "#ef4444",
        2: "#f97316",
        3: "#f59e0b",
        4: "#06d6a0",
        5: "#06d6a0",
    }
    return palette.get(score, ACCENT_1)


def radar_chart(scores: Dict[str, int], company_name: str) -> go.Figure:
    """Create radar chart showing all 8 dimension scores.
    
    Args:
        scores: Dictionary mapping dimension id to score
        company_name: Name of the company being analyzed
        
    Returns:
        Plotly figure object
    """
    # Get dimension names in order
    dimension_names = [d["name"] for d in DIMENSIONS]
    dimension_ids = [d["id"] for d in DIMENSIONS]
    
    # Get scores in same order
    score_values = [scores.get(dim_id, 3) for dim_id in dimension_ids]
    
    fig = go.Figure()

    # Outer limit ring for context
    fig.add_trace(go.Scatterpolar(
        r=[5] * len(dimension_names),
        theta=dimension_names,
        fill='toself',
        fillcolor='rgba(6, 214, 160, 0.02)',
        line=dict(color='rgba(6, 214, 160, 0.08)', width=1, dash='dot'),
        name='Max',
        showlegend=False,
        hoverinfo='skip'
    ))

    # Main data trace
    fig.add_trace(go.Scatterpolar(
        r=score_values,
        theta=dimension_names,
        fill='toself',
        fillcolor='rgba(6, 214, 160, 0.12)',
        line=dict(color=ACCENT_1, width=2.5),
        name=company_name,
        marker=dict(
            size=9,
            color=ACCENT_1,
            line=dict(color=BG_DARK, width=2),
            symbol='circle'
        ),
        hovertemplate='<b>%{theta}</b><br>Score: %{r}/5<extra></extra>'
    ))
    
    fig.update_layout(
        polar=dict(
            radialaxis=dict(
                visible=True,
                range=[0, 5],
                tickmode='linear',
                tick0=0,
                dtick=1,
                gridcolor=GRID_COLOR,
                linecolor=BORDER_COLOR,
                tickfont=dict(color=TEXT_SECONDARY, size=10),
                tickcolor='rgba(255,255,255,0.05)'
            ),
            angularaxis=dict(
                gridcolor=GRID_COLOR,
                linecolor=BORDER_COLOR,
                tickfont=dict(color=TEXT_PRIMARY, size=11, family='Inter')
            ),
            bgcolor='rgba(0,0,0,0)'
        ),
        showlegend=False,
        title=dict(
            text=f"<b>{company_name}</b> — Readiness Profile",
            x=0.5,
            xanchor='center',
            font=dict(size=16, color=TEXT_PRIMARY, family='Space Grotesk, Inter')
        ),
        height=480,
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        font=dict(family='Inter', size=12, color=TEXT_SECONDARY),
        margin=dict(l=60, r=60, t=60, b=40)
    )
    
    return fig


def bar_chart(scores: Dict[str, int], company_name: str) -> go.Figure:
    """Create horizontal bar chart of dimension scores.
    
    Args:
        scores: Dictionary mapping dimension id to score
        company_name: Name of the company being analyzed
        
    Returns:
        Plotly figure object
    """
    # Get dimension names and scores
    dimension_names = [d["name"] for d in DIMENSIONS]
    dimension_ids = [d["id"] for d in DIMENSIONS]
    score_values = [scores.get(dim_id, 3) for dim_id in dimension_ids]
    
    # Color bars based on score
    colors = [_score_color(s) for s in score_values]
    
    # Create marker colors with transparency for bar body
    bar_colors = [f"rgba({int(c[1:3],16)},{int(c[3:5],16)},{int(c[5:7],16)},0.7)" for c in colors]
    border_colors = colors

    fig = go.Figure()
    
    # Background track bars (max value reference)
    fig.add_trace(go.Bar(
        y=dimension_names,
        x=[5] * len(dimension_names),
        orientation='h',
        marker=dict(
            color='rgba(255,255,255,0.03)',
            line=dict(color='rgba(255,255,255,0.05)', width=1)
        ),
        showlegend=False,
        hoverinfo='skip'
    ))

    # Score bars
    fig.add_trace(go.Bar(
        y=dimension_names,
        x=score_values,
        orientation='h',
        marker=dict(
            color=bar_colors,
            line=dict(color=border_colors, width=1.5),
            cornerradius=6
        ),
        text=[f"  {score}/5" for score in score_values],
        textposition='outside',
        textfont=dict(color=TEXT_PRIMARY, size=12, family='Space Grotesk', weight='bold'),
        hovertemplate='<b>%{y}</b><br>Score: %{x}/5<extra></extra>'
    ))
    
    fig.update_layout(
        barmode='overlay',
        title=dict(
            text=f"<b>{company_name}</b> — Dimension Scores",
            x=0.5,
            xanchor='center',
            font=dict(size=16, color=TEXT_PRIMARY, family='Space Grotesk, Inter')
        ),
        xaxis=dict(
            title="",
            range=[0, 6],
            tickmode='linear',
            tick0=0,
            dtick=1,
            gridcolor=GRID_COLOR,
            linecolor=BORDER_COLOR,
            tickfont=dict(color=TEXT_SECONDARY, size=11),
            zeroline=False
        ),
        yaxis=dict(
            title="",
            tickfont=dict(size=11, color=TEXT_PRIMARY, family='Inter'),
            gridcolor='rgba(0,0,0,0)'
        ),
        height=480,
        showlegend=False,
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        font=dict(family='Inter', size=12, color=TEXT_SECONDARY),
        margin=dict(l=20, r=40, t=60, b=40),
        bargap=0.35
    )
    
    return fig
