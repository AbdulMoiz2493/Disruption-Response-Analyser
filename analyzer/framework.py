"""Framework definitions for the 8-dimension disruption readiness assessment."""

DIMENSIONS = [
    {
        "id": "D1",
        "name": "Strategic Clarity",
        "description": "The degree to which leadership articulates a coherent vision for navigating technological change.",
        "why_it_matters": "Clear strategy enables aligned decision-making and resource allocation during disruption.",
        "score_guide": {
            1: "No visible strategy for technological change; reactive posture only",
            2: "Vague awareness of disruption but no concrete strategic response",
            3: "Documented strategy exists but execution is inconsistent",
            4: "Clear strategy with visible execution and regular updates",
            5: "Exemplary strategic clarity with proactive positioning and adaptive mechanisms"
        },
        "evidence_examples": [
            "Public statements from CEO/leadership about technology strategy",
            "Strategic pivots or portfolio changes in response to market shifts",
            "Investment patterns in emerging technologies or new business models"
        ]
    },
    {
        "id": "D2",
        "name": "Technology Sensing",
        "description": "The organization's ability to detect, interpret, and act on emerging technological trends.",
        "why_it_matters": "Early detection of disruption enables proactive response rather than crisis management.",
        "score_guide": {
            1: "No systematic scanning; relies on industry consensus or lagging indicators",
            2: "Ad-hoc monitoring with limited organizational uptake",
            3: "Formal sensing mechanisms but slow translation to action",
            4: "Active scanning with cross-functional interpretation and response protocols",
            5: "Leading-edge sensing with predictive capabilities and rapid mobilization"
        },
        "evidence_examples": [
            "R&D investments in frontier technologies",
            "Partnerships with research institutions or startups",
            "Published research, patents, or participation in standards bodies"
        ]
    },
    {
        "id": "D3",
        "name": "Innovation Process Maturity",
        "description": "The sophistication and effectiveness of processes for developing and scaling new ideas.",
        "why_it_matters": "Mature innovation processes accelerate time-to-market and reduce failure rates.",
        "score_guide": {
            1: "No structured innovation process; ideas die in bureaucracy",
            2: "Basic ideation mechanisms but weak execution and scaling",
            3: "Stage-gate or similar process in place but with bottlenecks",
            4: "Well-functioning process with clear metrics and portfolio management",
            5: "World-class innovation system with rapid experimentation and learning loops"
        },
        "evidence_examples": [
            "Innovation labs, incubators, or venture arms",
            "Product launch frequency and success rates",
            "Evidence of fail-fast culture or pivots based on learning"
        ]
    },
    {
        "id": "D4",
        "name": "Organizational Flexibility",
        "description": "The speed and ease with which the organization can reconfigure resources and structures.",
        "why_it_matters": "Rigid organizations cannot adapt quickly enough to survive disruption.",
        "score_guide": {
            1: "Highly siloed and bureaucratic; change takes years",
            2: "Some flexibility in pockets but constrained by legacy structures",
            3: "Moderate agility with periodic restructuring capability",
            4: "Agile structures with cross-functional teams and rapid reallocation",
            5: "Highly adaptive organization with fluid resources and minimal friction"
        },
        "evidence_examples": [
            "Organizational restructuring frequency and rationale",
            "Use of agile methodologies or cross-functional teams",
            "Evidence of resource reallocation from legacy to new initiatives"
        ]
    },
    {
        "id": "D5",
        "name": "Knowledge-Sharing Culture",
        "description": "The extent to which knowledge flows freely across organizational boundaries.",
        "why_it_matters": "Disruption response requires integrating diverse expertise and breaking down silos.",
        "score_guide": {
            1: "Knowledge hoarding is the norm; silos are impermeable",
            2: "Limited sharing within teams but not across functions",
            3: "Formal knowledge management systems with moderate adoption",
            4: "Strong culture of sharing with visible cross-pollination",
            5: "Exemplary knowledge flows with systematic capture and dissemination"
        },
        "evidence_examples": [
            "Internal collaboration platforms or communities of practice",
            "Cross-functional project teams or rotation programs",
            "Publication of internal research or open-source contributions"
        ]
    },
    {
        "id": "D6",
        "name": "Ecosystem Openness",
        "description": "The organization's willingness to collaborate with external partners and leverage open innovation.",
        "why_it_matters": "No organization can innovate alone; ecosystem access multiplies capabilities.",
        "score_guide": {
            1: "Closed and insular; not-invented-here syndrome dominates",
            2: "Occasional partnerships but limited strategic integration",
            3: "Active partnerships with moderate value capture",
            4: "Strategic ecosystem orchestration with clear value exchange",
            5: "Platform leader or hub with thriving partner ecosystem"
        },
        "evidence_examples": [
            "Number and quality of strategic partnerships or alliances",
            "Developer ecosystem, API access, or platform strategies",
            "M&A activity or venture investments in complementary players"
        ]
    },
    {
        "id": "D7",
        "name": "Capability Development",
        "description": "The organization's commitment to building new competencies required for future competition.",
        "why_it_matters": "Legacy capabilities become obsolete; continuous learning is essential for survival.",
        "score_guide": {
            1: "No investment in new capabilities; relying entirely on legacy skills",
            2: "Minimal training or hiring but insufficient for strategic needs",
            3: "Moderate capability building with some gaps in critical areas",
            4: "Systematic talent development and acquisition aligned with strategy",
            5: "Leading capability engine with continuous upskilling and talent magnetism"
        },
        "evidence_examples": [
            "Training programs, reskilling initiatives, or learning budgets",
            "Hiring patterns in emerging technology roles",
            "Partnerships with universities or acquisition of talent-rich startups"
        ]
    },
    {
        "id": "D8",
        "name": "Ethical Responsibility",
        "description": "The organization's commitment to responsible innovation and stakeholder consideration.",
        "why_it_matters": "Ethical failures create reputational and regulatory risks that can derail disruption response.",
        "score_guide": {
            1: "No visible ethical framework; reactive to crises only",
            2: "Compliance-driven approach with minimal proactive consideration",
            3: "Formal ethics policies but inconsistent implementation",
            4: "Strong ethical culture with stakeholder engagement and transparency",
            5: "Industry-leading responsible innovation with systematic impact assessment"
        },
        "evidence_examples": [
            "Published ethical guidelines or responsible AI frameworks",
            "Stakeholder engagement mechanisms or impact assessments",
            "Response to ethical controversies or regulatory challenges"
        ]
    }
]
