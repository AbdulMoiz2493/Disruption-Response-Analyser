"""Rule-based recommendation engine for strategic interventions."""

from typing import Dict, List

RECOMMENDATION_RULES = {
    "D1": {
        "trigger": 3,
        "recommendation": "Establish a dedicated strategic foresight function reporting to the C-suite to continuously scan for disruption signals and update strategic responses. Conduct quarterly strategy reviews with scenario planning exercises to stress-test assumptions. Communicate the technology strategy clearly and consistently across all levels of the organization.",
        "kodak_fujifilm_link": "Fujifilm's leadership articulated a clear diversification strategy early, while Kodak's strategic ambiguity left the organization rudderless during the digital transition."
    },
    "D2": {
        "trigger": 3,
        "recommendation": "Create cross-functional sensing teams with members from R&D, strategy, and business units to interpret emerging technologies. Invest in partnerships with research institutions and startups to gain early access to frontier developments. Implement a formal process to translate sensing insights into strategic experiments.",
        "kodak_fujifilm_link": "Fujifilm actively monitored adjacent industries and identified healthcare and materials science opportunities, while Kodak remained narrowly focused on imaging despite inventing the digital camera."
    },
    "D3": {
        "trigger": 3,
        "recommendation": "Implement a dual-track innovation system: optimize core business processes while creating protected spaces for disruptive experiments with separate metrics and governance. Adopt rapid prototyping and customer co-creation methodologies to accelerate learning cycles. Establish clear criteria for scaling or killing projects to avoid innovation theater.",
        "kodak_fujifilm_link": "Fujifilm's systematic approach to repurposing film chemistry expertise into new markets contrasts with Kodak's inability to commercialize its digital innovations effectively."
    },
    "D4": {
        "trigger": 3,
        "recommendation": "Reduce organizational layers and create cross-functional teams with clear decision rights to accelerate response times. Implement dynamic resource allocation mechanisms that allow rapid redeployment from legacy to emerging opportunities. Consider creating separate business units for disruptive initiatives to avoid cultural and structural conflicts.",
        "kodak_fujifilm_link": "Fujifilm restructured decisively, divesting unprofitable units and reallocating resources to growth areas, while Kodak's bureaucratic inertia prevented timely adaptation."
    },
    "D5": {
        "trigger": 3,
        "recommendation": "Deploy modern collaboration platforms and incentivize knowledge sharing through performance metrics and recognition programs. Create communities of practice around critical technologies and rotate talent across functions to build bridges. Establish a lessons-learned repository from both successes and failures to accelerate organizational learning.",
        "kodak_fujifilm_link": "Fujifilm leveraged its deep materials science knowledge across multiple new businesses, while Kodak's siloed structure prevented effective knowledge transfer from its research labs to business units."
    },
    "D6": {
        "trigger": 3,
        "recommendation": "Develop a formal ecosystem strategy identifying key partners, platforms, and complementors needed for future competitiveness. Launch developer programs, APIs, or partnership frameworks to attract external innovation. Consider strategic investments or acquisitions to access capabilities that cannot be built internally within the required timeframe.",
        "kodak_fujifilm_link": "Fujifilm actively partnered with pharmaceutical companies and acquired complementary businesses, while Kodak's closed approach limited its ability to access external capabilities."
    },
    "D7": {
        "trigger": 3,
        "recommendation": "Conduct a strategic skills gap analysis and launch targeted reskilling programs for existing employees while aggressively recruiting talent in critical emerging areas. Partner with universities to create talent pipelines and consider acqui-hiring startups for specialized expertise. Make capability development a CEO-level priority with dedicated budget and accountability.",
        "kodak_fujifilm_link": "Fujifilm invested heavily in building new competencies in biotechnology and advanced materials, while Kodak failed to develop the digital and software capabilities needed for the new competitive landscape."
    },
    "D8": {
        "trigger": 3,
        "recommendation": "Establish an ethics board or responsible innovation committee with diverse stakeholder representation to review major technology decisions. Implement impact assessment frameworks that consider societal, environmental, and ethical implications before scaling innovations. Engage transparently with regulators and civil society to build trust and anticipate governance challenges.",
        "kodak_fujifilm_link": "Both companies faced environmental challenges from film chemistry, but Fujifilm's proactive approach to sustainability and stakeholder engagement contrasted with Kodak's more reactive posture."
    }
}


def generate_recommendations(scores: Dict[str, int], weakest: List[str]) -> List[Dict[str, str]]:
    """Generate strategic recommendations based on weakest dimensions.
    
    Args:
        scores: Dictionary mapping dimension id to score
        weakest: List of weakest dimension ids
        
    Returns:
        List of recommendation dictionaries with dimension info and guidance
    """
    from analyzer.framework import DIMENSIONS
    
    recommendations = []
    
    for dim_id in weakest[:2]:  # Always return exactly 2 recommendations
        rule = RECOMMENDATION_RULES[dim_id]
        dim_info = next(d for d in DIMENSIONS if d["id"] == dim_id)
        
        recommendations.append({
            "dimension_id": dim_id,
            "dimension_name": dim_info["name"],
            "recommendation": rule["recommendation"],
            "case_link": rule["kodak_fujifilm_link"]
        })
    
    return recommendations
