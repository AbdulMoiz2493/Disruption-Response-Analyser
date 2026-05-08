"""Disruption Response Analyzer - Streamlit Application"""

import streamlit as st
import json
from typing import Dict
from analyzer.framework import DIMENSIONS
from analyzer.scorer import calculate_odrs, classify_odrs, get_weakest_dimensions
from analyzer.recommender import generate_recommendations
from analyzer.visualizer import radar_chart, bar_chart
from styles.theme import get_custom_css, get_score_badge_class


def generate_interpretation(company: str, odrs: float, classification: Dict[str, str], scores: Dict[str, int]) -> str:
    """Generate narrative interpretation of the assessment results.
    
    Args:
        company: Company name
        odrs: Overall Disruption Readiness Score
        classification: Classification dictionary with label and implication
        scores: Dictionary of dimension scores
        
    Returns:
        Interpretation paragraph as string
    """
    # Find strongest and weakest dimensions
    sorted_scores = sorted(scores.items(), key=lambda x: x[1])
    weakest_id = sorted_scores[0][0]
    strongest_id = sorted_scores[-1][0]
    
    weakest_dim = next(d for d in DIMENSIONS if d["id"] == weakest_id)
    strongest_dim = next(d for d in DIMENSIONS if d["id"] == strongest_id)
    
    interpretation = (
        f"{company} achieves an Overall Disruption Readiness Score of {odrs}, "
        f"placing it in the '{classification['label']}' category. "
        f"The organization demonstrates particular strength in {strongest_dim['name']} "
        f"(score: {scores[strongest_id]}), but faces challenges in {weakest_dim['name']} "
        f"(score: {scores[weakest_id]}). {classification['implication']}"
    )
    
    return interpretation


def load_example_data():
    """Load OpenAI example data from JSON file."""
    with open('data/openai_scores.json', 'r') as f:
        return json.load(f)


def main():
    """Main Streamlit application."""
    st.set_page_config(
        page_title="Disruption Response Analyzer",
        page_icon="DA",
        layout="wide",
        initial_sidebar_state="expanded"
    )
    
    # Apply custom CSS
    st.markdown(get_custom_css(), unsafe_allow_html=True)
    
    # ─────────────────────────────────────────
    # SIDEBAR
    # ─────────────────────────────────────────
    with st.sidebar:
        st.markdown("""
        <div style="text-align: center; padding: 2rem 0 1.5rem 0;">
            <div style="
                width: 44px; height: 44px;
                margin: 0 auto 0.6rem auto;
                background: linear-gradient(135deg, #06d6a0, #118ab2);
                border-radius: 10px;
                display: flex; align-items: center; justify-content: center;
                font-family: 'Space Grotesk', sans-serif;
                font-weight: 800;
                font-size: 1.1rem;
                color: #0a0e1a;
            ">DA</div>
            <h2 style="
                color: #06d6a0;
                font-family: 'Space Grotesk', sans-serif;
                font-size: 1.15rem;
                margin: 0;
                font-weight: 700;
                letter-spacing: 0.08em;
                text-transform: uppercase;
            ">Disruption Analyzer</h2>
            <p style="
                color: #64748b;
                font-size: 0.78rem;
                margin-top: 0.4rem;
                letter-spacing: 0.03em;
            ">Technology Management Framework</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown('<div class="sidebar-divider"></div>', unsafe_allow_html=True)
        
        st.markdown('<p class="sidebar-section-title">Quick Actions</p>', unsafe_allow_html=True)
        if st.button("Load Example: OpenAI", use_container_width=True, key="load_example_btn"):
            example_data = load_example_data()
            # Set the widget key directly so the text input persists the value
            st.session_state['company_input'] = example_data['company']
            # Pre-load all score sliders
            for dim_id, score_val in example_data['scores'].items():
                st.session_state[f'score_{dim_id}'] = score_val
            # Pre-load all evidence text areas
            for dim_id, evidence_val in example_data['evidence_notes'].items():
                st.session_state[f'evidence_{dim_id}'] = evidence_val
            st.rerun()
        
        st.markdown('<div class="sidebar-divider"></div>', unsafe_allow_html=True)
        
        st.markdown('<p class="sidebar-section-title">How to Use</p>', unsafe_allow_html=True)
        st.markdown("""
        <div style="color: #94a3b8; font-size: 0.82rem; line-height: 1.8;">
            <p style="margin-bottom: 0.6rem;">
                <span style="color: #06d6a0; font-weight: 700;">01</span>
                <span style="margin-left: 0.5rem;">Enter company name</span>
            </p>
            <p style="margin-bottom: 0.6rem;">
                <span style="color: #06d6a0; font-weight: 700;">02</span>
                <span style="margin-left: 0.5rem;">Score each dimension (1 &ndash; 5)</span>
            </p>
            <p style="margin-bottom: 0.6rem;">
                <span style="color: #06d6a0; font-weight: 700;">03</span>
                <span style="margin-left: 0.5rem;">Add supporting evidence</span>
            </p>
            <p style="margin-bottom: 0;">
                <span style="color: #06d6a0; font-weight: 700;">04</span>
                <span style="margin-left: 0.5rem;">Click Analyze</span>
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown('<div class="sidebar-divider"></div>', unsafe_allow_html=True)
        
        st.markdown('<p class="sidebar-section-title">Framework</p>', unsafe_allow_html=True)
        st.markdown("""
        <div style="color: #94a3b8; font-size: 0.82rem; line-height: 1.7;">
        <p>Based on the <span style="color: #e2e8f0; font-weight: 500;">Kodak vs. Fujifilm</span> case study analyzing organizational response to digital disruption.</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown('<div class="sidebar-divider"></div>', unsafe_allow_html=True)
        st.markdown("""
        <p style="text-align: center; color: #475569; font-size: 0.75rem; margin-top: 2rem; letter-spacing: 0.05em;">
            MG-2007 &middot; Spring 2026
        </p>
        """, unsafe_allow_html=True)
    
    # ─────────────────────────────────────────
    # MAIN HEADER — HERO
    # ─────────────────────────────────────────
    st.markdown("""
    <div class="main-header">
        <h1 class="main-title">Disruption Response Analyzer</h1>
        <p class="main-subtitle">Evaluate organizational readiness using the 8-dimension framework</p>
        <div style="margin-top: 1.2rem; display: flex; justify-content: center; gap: 0.6rem; flex-wrap: wrap;">
            <span class="stat-chip"><span class="stat-chip-value">8</span> Dimensions</span>
            <span class="stat-chip"><span class="stat-chip-value">1 &ndash; 5</span> Scale</span>
            <span class="stat-chip"><span class="stat-chip-value">ODRS</span> Score</span>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # ─────────────────────────────────────────
    # SECTION 1: Company Input
    # ─────────────────────────────────────────
    st.markdown('<div class="custom-card">', unsafe_allow_html=True)
    st.markdown('<p class="section-header">Company Information</p>', unsafe_allow_html=True)
    
    company_name = st.text_input(
        "Company Name",
        placeholder="e.g., Tesla, Microsoft, Netflix",
        help="Enter the name of the organization you want to assess",
        key="company_input"
    )
    st.markdown('</div>', unsafe_allow_html=True)
    
    if not company_name:
        st.markdown("""
        <div style="
            text-align: center;
            padding: 3rem 2rem;
            background: rgba(6, 214, 160, 0.04);
            border: 1px dashed rgba(6, 214, 160, 0.2);
            border-radius: 14px;
            margin-top: 1rem;
        ">
            <div style="
                width: 56px; height: 56px;
                margin: 0 auto 1rem auto;
                background: rgba(6, 214, 160, 0.08);
                border: 1px solid rgba(6, 214, 160, 0.15);
                border-radius: 14px;
                display: flex; align-items: center; justify-content: center;
            ">
                <svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="#06d6a0" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">
                    <path d="M3 9l9-7 9 7v11a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/>
                    <polyline points="9 22 9 12 15 12 15 22"/>
                </svg>
            </div>
            <p style="color: #94a3b8; font-size: 1rem; margin: 0;">
                Enter a company name above to begin the assessment
            </p>
            <p style="color: #64748b; font-size: 0.85rem; margin-top: 0.4rem;">
                Or load the OpenAI example from the sidebar
            </p>
        </div>
        """, unsafe_allow_html=True)
        return
    
    # ─────────────────────────────────────────
    # SECTION 2: Scoring Form
    # ─────────────────────────────────────────
    st.markdown('<p class="section-header">Dimension Assessment</p>', unsafe_allow_html=True)
    st.markdown(f"""
    <p style="color: #94a3b8; font-size: 0.95rem; margin-bottom: 1rem;">
        Rate each dimension for <span style="color: #06d6a0; font-weight: 600;">{company_name}</span> on a scale of 1 (weakest) to 5 (strongest)
    </p>
    """, unsafe_allow_html=True)
    
    scores = {}
    evidence_notes = {}
    
    # Progress indicator
    completed_scores = sum(1 for dim in DIMENSIONS if f"score_{dim['id']}" in st.session_state)
    progress = (completed_scores / len(DIMENSIONS)) * 100
    st.markdown(f"""
    <div class="progress-bar">
        <div class="progress-fill" style="width: {progress}%"></div>
    </div>
    <p style="text-align: center; color: #64748b; font-size: 0.85rem; margin-bottom: 1.5rem;">
        Assessment Progress: <span style="color: #06d6a0; font-weight: 600;">{completed_scores}/{len(DIMENSIONS)}</span> dimensions scored
    </p>
    """, unsafe_allow_html=True)
    
    for idx, dim in enumerate(DIMENSIONS, 1):
        st.markdown(f"""
        <div class="dimension-card">
            <div class="dimension-title">{idx}. {dim['name']}</div>
            <div class="dimension-desc">{dim['description']}</div>
        </div>
        """, unsafe_allow_html=True)
        
        col1, col2 = st.columns([3, 1])
        
        with col1:
            score = st.slider(
                f"Score for {dim['name']}",
                min_value=1,
                max_value=5,
                value=3,
                step=1,
                key=f"score_{dim['id']}",
                help=f"Rate {dim['name']} from 1 (weakest) to 5 (strongest)",
                label_visibility="collapsed"
            )
            scores[dim['id']] = score
        
        with col2:
            # Score badge
            badge_class = get_score_badge_class(score)
            score_labels = ["Critical", "Weak", "Moderate", "Strong", "Excellent"]
            score_text = score_labels[score - 1]
            st.markdown(f"""
            <div style="padding-top: 0.5rem; text-align: center;">
                <span class="score-badge {badge_class}">{score}/5 &middot; {score_text}</span>
            </div>
            """, unsafe_allow_html=True)
        
        # Expander for scoring guide
        with st.expander(f"Scoring Guide — {dim['name']}"):
            st.markdown(f"**Why it matters:** {dim['why_it_matters']}")
            st.markdown("---")
            st.markdown("**Scoring Criteria:**")
            for score_val, guide in dim['score_guide'].items():
                st.markdown(f"**{score_val}:** {guide}")
            st.markdown("---")
            st.markdown("**Evidence Examples:**")
            for example in dim['evidence_examples']:
                st.markdown(f"- {example}")
        
        # Evidence notes
        evidence = st.text_area(
            f"Supporting Evidence — {dim['name']}",
            value="",
            placeholder="Enter specific examples, data points, or observations that support your score...",
            key=f"evidence_{dim['id']}",
            height=90,
            help="Provide concrete evidence to justify your assessment",
            label_visibility="collapsed"
        )
        evidence_notes[dim['id']] = evidence
        
        # Visual separator between dimensions
        if idx < len(DIMENSIONS):
            st.markdown("""
            <div style="height: 1px; background: linear-gradient(90deg, transparent, rgba(6,214,160,0.08), transparent); margin: 1.2rem 0 1.5rem 0;"></div>
            """, unsafe_allow_html=True)
    
    # ─────────────────────────────────────────
    # ANALYZE BUTTON
    # ─────────────────────────────────────────
    st.markdown("<br>", unsafe_allow_html=True)
    analyze_clicked = st.button("ANALYZE DISRUPTION READINESS", type="primary", use_container_width=True)
    
    # ─────────────────────────────────────────
    # SECTION 3: Results
    # ─────────────────────────────────────────
    if analyze_clicked:
        # Calculate ODRS
        odrs = calculate_odrs(scores)
        classification = classify_odrs(odrs)
        
        st.markdown('<div class="results-container">', unsafe_allow_html=True)
        st.markdown('<p class="section-header">Analysis Results</p>', unsafe_allow_html=True)
        
        # ── ODRS Hero Metric ──
        if odrs >= 4.0:
            cls_color = "#06d6a0"
        elif odrs >= 2.5:
            cls_color = "#f59e0b"
        else:
            cls_color = "#ef4444"
            
        st.markdown(f"""
        <div class="metric-card">
            <p class="metric-value">{odrs:.2f}</p>
            <p class="metric-label">Overall Disruption Readiness Score</p>
            <p style="
                font-size: 1.1rem;
                margin-top: 1.2rem;
                color: {cls_color};
                font-weight: 600;
                letter-spacing: 0.04em;
                font-family: 'Space Grotesk', sans-serif;
            ">{classification['label']}</p>
        </div>
        """, unsafe_allow_html=True)
        
        # ── Quick stats row ──
        avg_score = sum(scores.values()) / len(scores)
        max_dim = max(scores, key=scores.get)
        min_dim = min(scores, key=scores.get)
        max_name = next(d['name'] for d in DIMENSIONS if d['id'] == max_dim)
        min_name = next(d['name'] for d in DIMENSIONS if d['id'] == min_dim)
        
        st.markdown(f"""
        <div style="display: flex; justify-content: center; gap: 0.6rem; flex-wrap: wrap; margin-bottom: 2rem;">
            <span class="stat-chip">Avg <span class="stat-chip-value">{avg_score:.1f}</span></span>
            <span class="stat-chip">Best <span class="stat-chip-value">{max_name[:15]}</span></span>
            <span class="stat-chip">Focus <span class="stat-chip-value">{min_name[:15]}</span></span>
        </div>
        """, unsafe_allow_html=True)
        
        # ── Visualization Dashboard ──
        st.markdown("""
        <p style="
            font-family: 'Space Grotesk', sans-serif;
            font-size: 1.2rem;
            font-weight: 600;
            color: #e2e8f0;
            margin-bottom: 0.5rem;
        ">Visualization Dashboard</p>
        """, unsafe_allow_html=True)
        
        col1, col2 = st.columns(2)
        
        with col1:
            radar_fig = radar_chart(scores, company_name)
            st.plotly_chart(radar_fig, use_container_width=True)
        
        with col2:
            bar_fig = bar_chart(scores, company_name)
            st.plotly_chart(bar_fig, use_container_width=True)
        
        # ── Executive Summary ──
        st.markdown("""
        <p style="
            font-family: 'Space Grotesk', sans-serif;
            font-size: 1.2rem;
            font-weight: 600;
            color: #e2e8f0;
            margin: 1.5rem 0 0.5rem 0;
        ">Executive Summary</p>
        """, unsafe_allow_html=True)
        
        interpretation = generate_interpretation(company_name, odrs, classification, scores)
        st.markdown(f"""
        <div class="interpretation-box">
            <p class="interpretation-text">{interpretation}</p>
        </div>
        """, unsafe_allow_html=True)
        
        # ── Strategic Recommendations ──
        st.markdown("""
        <p style="
            font-family: 'Space Grotesk', sans-serif;
            font-size: 1.2rem;
            font-weight: 600;
            color: #e2e8f0;
            margin: 1.5rem 0 0.5rem 0;
        ">Strategic Recommendations</p>
        """, unsafe_allow_html=True)
        
        weakest = get_weakest_dimensions(scores, n=2)
        recommendations = generate_recommendations(scores, weakest)
        
        for i, rec in enumerate(recommendations, 1):
            priority_colors = ["#06d6a0", "#118ab2", "#7b2ff7"]
            p_color = priority_colors[min(i - 1, len(priority_colors) - 1)]
            
            st.markdown(f"""
            <div class="recommendation-card" style="border-left-color: {p_color};">
                <div class="recommendation-title" style="color: {p_color};">
                    Priority {i}: {rec['dimension_name']}
                </div>
                <div class="recommendation-text">{rec['recommendation']}</div>
                <div class="case-link">
                    <strong>Case Study Link:</strong> {rec['case_link']}
                </div>
            </div>
            """, unsafe_allow_html=True)
        
        # ── Assumptions & Limitations ──
        st.markdown("---")
        with st.expander("Assumptions & Limitations"):
            st.markdown("""
            This assessment tool has important limitations:
            
            - **Data Completeness**: Scores rely on publicly available information and may not reflect internal capabilities or confidential strategic initiatives
            - **Public Information Bias**: Organizations with greater transparency may appear more prepared simply due to disclosure practices
            - **Point-in-Time Nature**: Disruption readiness is dynamic; this assessment captures a snapshot that may quickly become outdated
            - **False Precision Risk**: Numerical scores suggest precision that may not reflect the complexity and ambiguity of real organizational capabilities
            
            Use this tool as a structured thinking framework, not as a definitive judgment of organizational fitness.
            """)
        
        st.markdown('</div>', unsafe_allow_html=True)


if __name__ == "__main__":
    main()
