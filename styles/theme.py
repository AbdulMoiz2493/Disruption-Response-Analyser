"""Custom styling and theme configuration for the application."""


def get_custom_css() -> str:
    """Return custom CSS for enhanced UI styling."""
    return """
    <style>
    /* ──────────────────────────────────────
       GOOGLE FONTS
    ────────────────────────────────────── */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&family=Space+Grotesk:wght@400;500;600;700&display=swap');

    /* ──────────────────────────────────────
       CSS CUSTOM PROPERTIES (DESIGN TOKENS)
    ────────────────────────────────────── */
    :root {
        --bg-primary: #0a0e1a;
        --bg-secondary: #111827;
        --bg-card: rgba(17, 24, 39, 0.65);
        --bg-card-hover: rgba(17, 24, 39, 0.85);
        --glass-border: rgba(255, 255, 255, 0.06);
        --glass-highlight: rgba(255, 255, 255, 0.03);

        --accent-1: #06d6a0;
        --accent-2: #118ab2;
        --accent-3: #7b2ff7;
        --accent-4: #f72585;
        --accent-glow: rgba(6, 214, 160, 0.35);

        --text-primary: #e2e8f0;
        --text-secondary: #94a3b8;
        --text-muted: #64748b;
        --text-white: #ffffff;

        --radius-sm: 8px;
        --radius-md: 14px;
        --radius-lg: 20px;
        --radius-xl: 28px;

        --shadow-sm: 0 2px 8px rgba(0, 0, 0, 0.25);
        --shadow-md: 0 8px 32px rgba(0, 0, 0, 0.35);
        --shadow-lg: 0 16px 64px rgba(0, 0, 0, 0.45);
        --shadow-glow: 0 0 40px var(--accent-glow);

        --transition-fast: 0.2s cubic-bezier(0.4, 0, 0.2, 1);
        --transition-smooth: 0.4s cubic-bezier(0.4, 0, 0.2, 1);
        --transition-bounce: 0.5s cubic-bezier(0.34, 1.56, 0.64, 1);
    }

    /* ──────────────────────────────────────
       GLOBAL RESETS & BASE
    ────────────────────────────────────── */
    * {
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
    }

    h1, h2, h3, h4, h5, h6 {
        font-family: 'Space Grotesk', 'Inter', sans-serif !important;
    }

    /* ──────────────────────────────────────
       KEYFRAME ANIMATIONS
    ────────────────────────────────────── */
    @keyframes fadeInUp {
        from { opacity: 0; transform: translateY(24px); }
        to   { opacity: 1; transform: translateY(0); }
    }

    @keyframes shimmer {
        0%   { background-position: -200% 0; }
        100% { background-position: 200% 0; }
    }

    @keyframes pulse-ring {
        0%   { box-shadow: 0 0 0 0 var(--accent-glow); }
        70%  { box-shadow: 0 0 0 12px rgba(6, 214, 160, 0); }
        100% { box-shadow: 0 0 0 0 rgba(6, 214, 160, 0); }
    }

    @keyframes float {
        0%, 100% { transform: translateY(0px); }
        50%      { transform: translateY(-6px); }
    }

    @keyframes gradient-x {
        0%, 100% { background-position: 0% 50%; }
        50%      { background-position: 100% 50%; }
    }

    @keyframes border-glow {
        0%, 100% { border-color: rgba(6, 214, 160, 0.15); }
        50%      { border-color: rgba(6, 214, 160, 0.4); }
    }

    /* ──────────────────────────────────────
       MAIN CONTAINER & BACKGROUND
    ────────────────────────────────────── */
    .main {
        background: var(--bg-primary);
        background-image:
            radial-gradient(ellipse 80% 50% at 50% -20%, rgba(6, 214, 160, 0.08), transparent),
            radial-gradient(ellipse 60% 40% at 80% 60%, rgba(123, 47, 247, 0.06), transparent),
            radial-gradient(ellipse 50% 30% at 10% 80%, rgba(17, 138, 178, 0.05), transparent);
        padding: 0;
    }

    .block-container {
        padding-top: 2rem;
        padding-bottom: 3rem;
        max-width: 1200px;
    }

    /* ──────────────────────────────────────
       MAIN HEADER — HERO SECTION
    ────────────────────────────────────── */
    .main-header {
        position: relative;
        background: var(--bg-card);
        backdrop-filter: blur(24px) saturate(1.4);
        -webkit-backdrop-filter: blur(24px) saturate(1.4);
        border: 1px solid var(--glass-border);
        padding: 3rem 2.5rem 2.5rem 2.5rem;
        border-radius: var(--radius-xl);
        text-align: center;
        margin-bottom: 2.5rem;
        overflow: hidden;
        animation: fadeInUp 0.8s ease-out;
    }

    .main-header::before {
        content: '';
        position: absolute;
        inset: 0;
        background: linear-gradient(135deg, rgba(6,214,160,0.07) 0%, rgba(123,47,247,0.05) 50%, rgba(247,37,133,0.04) 100%);
        pointer-events: none;
    }

    .main-header::after {
        content: '';
        position: absolute;
        top: 0; left: 0; right: 0;
        height: 1px;
        background: linear-gradient(90deg, transparent 10%, var(--accent-1) 50%, transparent 90%);
        opacity: 0.4;
    }

    .main-title {
        position: relative;
        font-size: 2.8rem;
        font-weight: 800;
        letter-spacing: -0.03em;
        background: linear-gradient(135deg, #06d6a0 0%, #118ab2 40%, #7b2ff7 80%, #f72585 100%);
        background-size: 200% auto;
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        animation: gradient-x 6s ease infinite;
        margin-bottom: 0.6rem;
        line-height: 1.2;
    }

    .main-subtitle {
        position: relative;
        font-size: 1.15rem;
        color: var(--text-secondary);
        font-weight: 400;
        letter-spacing: 0.01em;
    }

    /* ──────────────────────────────────────
       GLASS CARD — UNIVERSAL
    ────────────────────────────────────── */
    .custom-card {
        background: var(--bg-card);
        backdrop-filter: blur(16px) saturate(1.3);
        -webkit-backdrop-filter: blur(16px) saturate(1.3);
        border: 1px solid var(--glass-border);
        padding: 2rem;
        border-radius: var(--radius-lg);
        margin-bottom: 1.5rem;
        transition: transform var(--transition-smooth), box-shadow var(--transition-smooth), border-color var(--transition-smooth);
        animation: fadeInUp 0.6s ease-out;
    }

    .custom-card:hover {
        transform: translateY(-4px);
        box-shadow: var(--shadow-glow);
        border-color: rgba(6, 214, 160, 0.2);
    }

    /* ──────────────────────────────────────
       DIMENSION CARDS
    ────────────────────────────────────── */
    .dimension-card {
        position: relative;
        background: var(--bg-card);
        backdrop-filter: blur(12px);
        -webkit-backdrop-filter: blur(12px);
        border: 1px solid var(--glass-border);
        padding: 1.8rem 1.8rem 1rem 1.8rem;
        border-radius: var(--radius-md);
        margin-bottom: 0.8rem;
        border-left: 3px solid var(--accent-1);
        transition: all var(--transition-smooth);
        overflow: hidden;
    }

    .dimension-card::before {
        content: '';
        position: absolute;
        top: 0; left: 0; bottom: 0;
        width: 80px;
        background: linear-gradient(90deg, rgba(6,214,160,0.06), transparent);
        pointer-events: none;
    }

    .dimension-card:hover {
        border-left-width: 5px;
        border-left-color: var(--accent-1);
        box-shadow: 0 0 30px rgba(6, 214, 160, 0.1);
        transform: translateX(4px);
    }

    .dimension-title {
        font-family: 'Space Grotesk', sans-serif !important;
        font-size: 1.25rem;
        font-weight: 700;
        color: var(--text-primary);
        margin-bottom: 0.4rem;
        letter-spacing: -0.01em;
    }

    .dimension-desc {
        font-size: 0.95rem;
        color: var(--text-secondary);
        line-height: 1.65;
        margin-bottom: 0.5rem;
    }

    /* ──────────────────────────────────────
       SCORE BADGES
    ────────────────────────────────────── */
    .score-badge {
        display: inline-flex;
        align-items: center;
        gap: 0.3rem;
        padding: 0.5rem 1.1rem;
        border-radius: 50px;
        font-weight: 600;
        font-size: 0.85rem;
        letter-spacing: 0.02em;
        border: 1px solid transparent;
        transition: all var(--transition-fast);
    }

    .score-low {
        background: rgba(239, 68, 68, 0.15);
        color: #fca5a5;
        border-color: rgba(239, 68, 68, 0.3);
    }

    .score-medium {
        background: rgba(245, 158, 11, 0.15);
        color: #fcd34d;
        border-color: rgba(245, 158, 11, 0.3);
    }

    .score-high {
        background: rgba(6, 214, 160, 0.15);
        color: #6ee7b7;
        border-color: rgba(6, 214, 160, 0.3);
    }

    /* ──────────────────────────────────────
       RESULTS CONTAINER
    ────────────────────────────────────── */
    .results-container {
        background: var(--bg-card);
        backdrop-filter: blur(20px) saturate(1.3);
        -webkit-backdrop-filter: blur(20px) saturate(1.3);
        border: 1px solid var(--glass-border);
        padding: 2.5rem;
        border-radius: var(--radius-xl);
        margin-top: 2rem;
        animation: fadeInUp 0.7s ease-out;
    }

    /* ──────────────────────────────────────
       METRIC CARD — HERO SCORE
    ────────────────────────────────────── */
    .metric-card {
        position: relative;
        background: linear-gradient(135deg, rgba(6,214,160,0.12), rgba(123,47,247,0.12));
        border: 1px solid rgba(6, 214, 160, 0.25);
        padding: 2.5rem 2rem;
        border-radius: var(--radius-lg);
        text-align: center;
        color: var(--text-white);
        margin-bottom: 2rem;
        overflow: hidden;
        animation: pulse-ring 3s infinite;
    }

    .metric-card::before {
        content: '';
        position: absolute;
        inset: 0;
        background: linear-gradient(135deg, rgba(6,214,160,0.08), transparent 60%, rgba(123,47,247,0.06));
        pointer-events: none;
    }

    .metric-card::after {
        content: '';
        position: absolute;
        top: -50%; left: -50%;
        width: 200%; height: 200%;
        background: conic-gradient(from 0deg, transparent, rgba(6,214,160,0.04), transparent 30%);
        animation: gradient-x 8s linear infinite;
        pointer-events: none;
    }

    .metric-value {
        position: relative;
        font-family: 'Space Grotesk', sans-serif !important;
        font-size: 5rem;
        font-weight: 800;
        margin: 0;
        background: linear-gradient(135deg, #06d6a0, #118ab2);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        filter: drop-shadow(0 0 20px rgba(6, 214, 160, 0.3));
        animation: float 4s ease-in-out infinite;
    }

    .metric-label {
        position: relative;
        font-size: 1.1rem;
        font-weight: 500;
        color: var(--text-secondary);
        margin-top: 0.5rem;
        letter-spacing: 0.04em;
        text-transform: uppercase;
    }

    /* ──────────────────────────────────────
       RECOMMENDATION CARDS
    ────────────────────────────────────── */
    .recommendation-card {
        position: relative;
        background: var(--bg-card);
        backdrop-filter: blur(12px);
        -webkit-backdrop-filter: blur(12px);
        border: 1px solid var(--glass-border);
        padding: 1.8rem;
        border-radius: var(--radius-md);
        border-left: 3px solid var(--accent-2);
        margin-bottom: 1.2rem;
        transition: all var(--transition-smooth);
    }

    .recommendation-card:hover {
        border-left-color: var(--accent-1);
        box-shadow: 0 0 25px rgba(17, 138, 178, 0.12);
        transform: translateX(4px);
    }

    .recommendation-title {
        font-family: 'Space Grotesk', sans-serif !important;
        font-size: 1.15rem;
        font-weight: 700;
        color: var(--accent-1);
        margin-bottom: 0.8rem;
    }

    .recommendation-text {
        font-size: 0.95rem;
        color: var(--text-secondary);
        line-height: 1.75;
        margin-bottom: 1rem;
    }

    .case-link {
        font-size: 0.85rem;
        color: var(--text-muted);
        font-style: italic;
        padding: 0.8rem 1rem;
        background: rgba(255, 255, 255, 0.03);
        border: 1px solid var(--glass-border);
        border-radius: var(--radius-sm);
        margin-top: 0.5rem;
    }

    /* ──────────────────────────────────────
       INTERPRETATION BOX
    ────────────────────────────────────── */
    .interpretation-box {
        position: relative;
        background: linear-gradient(135deg, rgba(245,158,11,0.08), rgba(247,37,133,0.06));
        border: 1px solid rgba(245, 158, 11, 0.2);
        padding: 2rem;
        border-radius: var(--radius-lg);
        border-left: 4px solid #f59e0b;
        margin: 2rem 0;
    }

    .interpretation-text {
        font-size: 1.05rem;
        color: var(--text-primary);
        line-height: 1.85;
    }

    /* ──────────────────────────────────────
       SECTION HEADERS
    ────────────────────────────────────── */
    .section-header {
        font-family: 'Space Grotesk', sans-serif !important;
        font-size: 1.6rem;
        font-weight: 700;
        color: var(--text-primary);
        margin: 1.5rem 0 1rem 0;
        padding-bottom: 0.75rem;
        border-bottom: 2px solid transparent;
        border-image: linear-gradient(90deg, var(--accent-1), var(--accent-3)) 1;
        display: inline-block;
        width: 100%;
        letter-spacing: -0.02em;
    }

    /* ──────────────────────────────────────
       PROGRESS BAR
    ────────────────────────────────────── */
    .progress-bar {
        height: 5px;
        background: rgba(255, 255, 255, 0.06);
        border-radius: 50px;
        overflow: hidden;
        margin: 1rem 0;
    }

    .progress-fill {
        height: 100%;
        background: linear-gradient(90deg, var(--accent-1) 0%, var(--accent-2) 50%, var(--accent-3) 100%);
        background-size: 200% 100%;
        animation: shimmer 2s linear infinite;
        transition: width 0.5s ease;
        border-radius: 50px;
    }

    /* ──────────────────────────────────────
       BUTTONS
    ────────────────────────────────────── */
    .stButton > button {
        width: 100%;
        background: linear-gradient(135deg, var(--accent-1) 0%, var(--accent-2) 100%) !important;
        color: #0a0e1a !important;
        border: none !important;
        padding: 1rem 2rem;
        font-size: 1rem;
        font-weight: 700;
        letter-spacing: 0.08em;
        border-radius: var(--radius-md) !important;
        transition: all var(--transition-smooth) !important;
        box-shadow: 0 4px 24px rgba(6, 214, 160, 0.3);
        text-transform: uppercase;
        position: relative;
        overflow: hidden;
    }

    .stButton > button::before {
        content: '';
        position: absolute;
        inset: 0;
        background: linear-gradient(135deg, transparent 30%, rgba(255,255,255,0.15) 50%, transparent 70%);
        background-size: 200% 100%;
        animation: shimmer 3s linear infinite;
        pointer-events: none;
    }

    .stButton > button:hover {
        transform: translateY(-3px) scale(1.01) !important;
        box-shadow: 0 8px 40px rgba(6, 214, 160, 0.45) !important;
    }

    .stButton > button:active {
        transform: translateY(-1px) scale(0.99) !important;
    }

    /* ──────────────────────────────────────
       SIDEBAR
    ────────────────────────────────────── */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #0d1321 0%, #090d17 100%) !important;
        border-right: 1px solid var(--glass-border);
        padding: 0;
    }

    [data-testid="stSidebar"] > div:first-child {
        padding: 1.5rem;
    }

    .sidebar-divider {
        height: 1px;
        background: linear-gradient(90deg, transparent, rgba(6, 214, 160, 0.2), transparent);
        margin: 1.5rem 0;
    }

    .sidebar-section-title {
        color: var(--accent-1);
        font-family: 'Space Grotesk', sans-serif !important;
        font-size: 0.7rem;
        font-weight: 700;
        letter-spacing: 0.15em;
        text-transform: uppercase;
        margin-bottom: 1rem;
        margin-top: 0;
    }

    /* Sidebar button */
    [data-testid="stSidebar"] .stButton > button {
        background: rgba(6, 214, 160, 0.1) !important;
        color: var(--accent-1) !important;
        border: 1px solid rgba(6, 214, 160, 0.25) !important;
        padding: 0.75rem 1.5rem;
        font-size: 0.9rem;
        font-weight: 600;
        border-radius: var(--radius-sm) !important;
        transition: all var(--transition-smooth) !important;
        box-shadow: none;
        width: 100%;
    }

    [data-testid="stSidebar"] .stButton > button:hover {
        background: rgba(6, 214, 160, 0.2) !important;
        border-color: rgba(6, 214, 160, 0.5) !important;
        box-shadow: 0 0 20px rgba(6, 214, 160, 0.15) !important;
        transform: translateY(-2px) !important;
    }

    /* ──────────────────────────────────────
       FORM INPUTS
    ────────────────────────────────────── */
    .stTextInput > div > div > input {
        background: rgba(255, 255, 255, 0.04) !important;
        border: 1px solid rgba(255, 255, 255, 0.1) !important;
        border-radius: var(--radius-sm) !important;
        color: var(--text-primary) !important;
        padding: 0.8rem 1rem;
        font-size: 1rem;
        transition: all var(--transition-fast) !important;
    }

    .stTextInput > div > div > input:focus {
        border-color: var(--accent-1) !important;
        box-shadow: 0 0 0 3px rgba(6, 214, 160, 0.1) !important;
    }

    .stTextInput > div > div > input::placeholder {
        color: var(--text-muted) !important;
    }

    /* Text area */
    .stTextArea > div > div > textarea {
        background: rgba(255, 255, 255, 0.04) !important;
        border: 1px solid rgba(255, 255, 255, 0.1) !important;
        border-radius: var(--radius-sm) !important;
        color: var(--text-primary) !important;
        padding: 0.8rem 1rem;
        font-size: 0.9rem;
        transition: all var(--transition-fast) !important;
    }

    .stTextArea > div > div > textarea:focus {
        border-color: var(--accent-1) !important;
        box-shadow: 0 0 0 3px rgba(6, 214, 160, 0.1) !important;
    }

    .stTextArea > div > div > textarea::placeholder {
        color: var(--text-muted) !important;
    }

    /* ──────────────────────────────────────
       SLIDER
    ────────────────────────────────────── */
    .stSlider > div > div > div {
        background: linear-gradient(90deg, var(--accent-1), var(--accent-3)) !important;
    }

    .stSlider [data-testid="stThumbValue"] {
        color: var(--accent-1) !important;
        font-weight: 700;
    }

    /* ──────────────────────────────────────
       EXPANDER
    ────────────────────────────────────── */
    .streamlit-expanderHeader {
        background: rgba(255, 255, 255, 0.03) !important;
        border: 1px solid var(--glass-border) !important;
        border-radius: var(--radius-sm) !important;
        font-weight: 500;
        color: var(--text-secondary) !important;
        padding: 0.8rem 1rem;
        transition: all var(--transition-fast);
    }

    .streamlit-expanderHeader:hover {
        background: rgba(6, 214, 160, 0.05) !important;
        border-color: rgba(6, 214, 160, 0.2) !important;
        color: var(--text-primary) !important;
    }

    details[data-testid="stExpander"] {
        border: 1px solid var(--glass-border) !important;
        border-radius: var(--radius-sm) !important;
        background: rgba(255, 255, 255, 0.02) !important;
    }

    /* ──────────────────────────────────────
       TABS
    ────────────────────────────────────── */
    .stTabs [data-baseweb="tab-list"] {
        gap: 2px;
        background: rgba(255, 255, 255, 0.03);
        border-radius: var(--radius-sm);
        padding: 4px;
    }

    .stTabs [data-baseweb="tab"] {
        border-radius: var(--radius-sm);
        color: var(--text-secondary);
        font-weight: 500;
        padding: 0.5rem 1.2rem;
        transition: all var(--transition-fast);
    }

    .stTabs [aria-selected="true"] {
        background: rgba(6, 214, 160, 0.1) !important;
        color: var(--accent-1) !important;
    }

    /* ──────────────────────────────────────
       SCROLLBAR
    ────────────────────────────────────── */
    ::-webkit-scrollbar {
        width: 6px;
        height: 6px;
    }

    ::-webkit-scrollbar-track {
        background: var(--bg-primary);
    }

    ::-webkit-scrollbar-thumb {
        background: rgba(255, 255, 255, 0.08);
        border-radius: 50px;
    }

    ::-webkit-scrollbar-thumb:hover {
        background: rgba(6, 214, 160, 0.3);
    }

    /* ──────────────────────────────────────
       HIDE STREAMLIT BRANDING
    ────────────────────────────────────── */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header[data-testid="stHeader"] {
        background: transparent !important;
        backdrop-filter: none !important;
    }

    /* ──────────────────────────────────────
       SIDEBAR TOGGLE BUTTON (when collapsed)
    ────────────────────────────────────── */
    [data-testid="collapsedControl"],
    [data-testid="stSidebarCollapsedControl"] {
        visibility: visible !important;
        display: flex !important;
        position: fixed;
        top: 0.7rem;
        left: 0.7rem;
        z-index: 999999;
        background: rgba(6, 214, 160, 0.12) !important;
        border: 1px solid rgba(6, 214, 160, 0.3) !important;
        border-radius: 8px !important;
        color: #06d6a0 !important;
        padding: 0.4rem !important;
        transition: all 0.3s ease !important;
    }

    [data-testid="collapsedControl"]:hover,
    [data-testid="stSidebarCollapsedControl"]:hover {
        background: rgba(6, 214, 160, 0.25) !important;
        border-color: rgba(6, 214, 160, 0.5) !important;
        box-shadow: 0 0 15px rgba(6, 214, 160, 0.2) !important;
    }

    [data-testid="collapsedControl"] svg,
    [data-testid="stSidebarCollapsedControl"] svg {
        fill: #06d6a0 !important;
        stroke: #06d6a0 !important;
        color: #06d6a0 !important;
    }

    /* Sidebar close button */
    [data-testid="stSidebar"] button[kind="header"] {
        color: #94a3b8 !important;
    }
    [data-testid="stSidebar"] button[kind="header"]:hover {
        color: #06d6a0 !important;
    }

    /* ──────────────────────────────────────
       RESPONSIVE
    ────────────────────────────────────── */
    @media (max-width: 768px) {
        .main-title {
            font-size: 1.8rem;
        }
        .metric-value {
            font-size: 3.5rem;
        }
        .main-header {
            padding: 2rem 1.5rem;
        }
    }

    /* ──────────────────────────────────────
       PLOTLY CHART CONTAINERS
    ────────────────────────────────────── */
    [data-testid="stPlotlyChart"] {
        background: rgba(255, 255, 255, 0.02);
        border: 1px solid var(--glass-border);
        border-radius: var(--radius-md);
        padding: 0.5rem;
        transition: all var(--transition-smooth);
    }

    [data-testid="stPlotlyChart"]:hover {
        border-color: rgba(6, 214, 160, 0.15);
        box-shadow: 0 0 20px rgba(6, 214, 160, 0.06);
    }

    /* ──────────────────────────────────────
       INFO / WARNING BANNERS
    ────────────────────────────────────── */
    .stAlert {
        background: rgba(6, 214, 160, 0.06) !important;
        border: 1px solid rgba(6, 214, 160, 0.15) !important;
        border-radius: var(--radius-sm) !important;
        color: var(--text-secondary) !important;
    }

    /* ──────────────────────────────────────
       STAT CHIPS (for score overview)
    ────────────────────────────────────── */
    .stat-chip {
        display: inline-flex;
        align-items: center;
        gap: 0.5rem;
        background: rgba(255, 255, 255, 0.04);
        border: 1px solid var(--glass-border);
        border-radius: 50px;
        padding: 0.4rem 1rem;
        font-size: 0.85rem;
        color: var(--text-secondary);
        margin: 0.3rem;
    }

    .stat-chip-value {
        color: var(--accent-1);
        font-weight: 700;
    }

    /* ──────────────────────────────────────
       DIVIDER LINE
    ────────────────────────────────────── */
    hr {
        border: none;
        height: 1px;
        background: linear-gradient(90deg, transparent, rgba(6, 214, 160, 0.15), transparent);
        margin: 2rem 0;
    }

    </style>
    """


def get_score_color(score: int) -> str:
    """Return color based on score value."""
    if score <= 2:
        return "#ef4444"
    elif score == 3:
        return "#f59e0b"
    else:
        return "#06d6a0"


def get_score_badge_class(score: int) -> str:
    """Return CSS class for score badge."""
    if score <= 2:
        return "score-low"
    elif score == 3:
        return "score-medium"
    else:
        return "score-high"
