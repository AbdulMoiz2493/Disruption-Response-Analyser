# Disruption Response Analyzer

A Python + Streamlit web application for evaluating organizational readiness to respond to technological disruption. Built for the MG-2007 Technology Management course (Spring 2026), this tool uses an 8-dimension framework inspired by the Kodak vs. Fujifilm case study to assess and provide strategic recommendations for companies facing disruptive change.

## Features

- Modern, professional UI with custom styling and animations
- Interactive scoring interface with real-time progress tracking
- Visual score badges and color-coded feedback
- Comprehensive scoring guides with expandable sections
- Overall Disruption Readiness Score (ODRS) calculation and classification
- Advanced visual analytics with enhanced radar and bar charts
- Executive summary with strategic interpretation
- Priority-based strategic recommendations linked to case study insights
- Pre-loaded example analysis (OpenAI)
- Responsive design optimized for all screen sizes

## Setup

1. Create and activate a virtual environment:
```bash
python -m venv venv
```

On Windows:
```bash
venv\Scripts\activate
```

On macOS/Linux:
```bash
source venv/bin/activate
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Run the Application

Launch the Streamlit app:
```bash
streamlit run app.py
```

The application will open in your default web browser at `http://localhost:8501`

## Run Tests

Execute the test suite:
```bash
pytest tests/
```

For verbose output:
```bash
pytest tests/ -v
```

## Project Structure

```
disruption-analyzer/
├── app.py                      # Main Streamlit application
├── analyzer/
│   ├── __init__.py            # Package initialization
│   ├── framework.py           # 8-dimension framework definitions
│   ├── scorer.py              # ODRS calculation and classification
│   ├── recommender.py         # Strategic recommendation engine
│   └── visualizer.py          # Enhanced Plotly chart generation
├── styles/
│   ├── __init__.py            # Styles package initialization
│   └── theme.py               # Custom CSS and styling functions
├── data/
│   └── openai_scores.json     # Pre-loaded OpenAI example
├── tests/
│   └── test_scorer.py         # Unit tests for scoring logic
├── .streamlit/
│   └── config.toml            # Streamlit configuration
├── requirements.txt            # Python dependencies
└── README.md                   # This file
```

## The 8-Dimension Framework

1. **Strategic Clarity** - Vision for navigating technological change
2. **Technology Sensing** - Ability to detect and act on emerging trends
3. **Innovation Process Maturity** - Effectiveness of innovation processes
4. **Organizational Flexibility** - Speed of resource reconfiguration
5. **Knowledge-Sharing Culture** - Cross-boundary knowledge flows
6. **Ecosystem Openness** - External collaboration and open innovation
7. **Capability Development** - Building new competencies
8. **Ethical Responsibility** - Responsible innovation commitment

## Usage Guide

1. Enter the company name you want to analyze
2. Score each of the 8 dimensions on a 1-5 scale using the interactive sliders
3. View real-time score badges showing assessment quality (Critical/Weak/Moderate/Strong/Excellent)
4. Expand scoring guides to understand criteria and see evidence examples
5. Add supporting evidence notes to justify your assessment
6. Track your progress with the visual progress indicator
7. Click "ANALYZE DISRUPTION READINESS" to generate comprehensive results
8. Review the ODRS score, interactive visualizations, executive summary, and priority recommendations

Use the "Load Example: OpenAI" button in the sidebar to see a pre-filled analysis.

## Assignment Context

This tool was developed as part of the MG-2007 Technology Management course (Spring 2026). The framework draws on insights from the Kodak vs. Fujifilm case study, examining how two companies in the same industry responded differently to digital disruption.

## Limitations

- Assessments rely on publicly available information
- Scores represent point-in-time snapshots
- Numerical precision may not capture organizational complexity
- Recommendations are rule-based, not AI-generated

## License

Academic project for educational purposes.
