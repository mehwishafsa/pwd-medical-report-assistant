"""
Utility functions for report processing
"""

import PyPDF2
import io
import re

def extract_text_from_pdf(pdf_file):
    """Extract text from uploaded PDF file"""
    try:
        pdf_reader = PyPDF2.PdfReader(pdf_file)
        text = ""
        for page in pdf_reader.pages:
            text += page.extract_text()
        return text.strip()
    except Exception as e:
        return f"Error extracting PDF: {str(e)}"

def extract_report_features(report_text):
    """
    Extract key features from medical report
    """
    features = {
        "conditions": [],
        "medications": [],
        "procedures": [],
        "functional_limitations": [],
        "severity_indicators": []
    }
    
    # Simple pattern matching (in real app, use NLP)
    report_lower = report_text.lower()
    
    # Detect conditions
    condition_patterns = [
        r"diagnosed with ([a-z\s]+)",
        r"suffers from ([a-z\s]+)",
        r"condition: ([a-z\s]+)",
        r"diagnosis: ([a-z\s]+)"
    ]
    
    for pattern in condition_patterns:
        matches = re.findall(pattern, report_lower)
        features["conditions"].extend(matches)
    
    # Detect severity
    if any(word in report_lower for word in ["severe", "chronic", "permanent", "progressive"]):
        features["severity_indicators"].append("high")
    elif any(word in report_lower for word in ["moderate", "manageable"]):
        features["severity_indicators"].append("moderate")
    else:
        features["severity_indicators"].append("mild")
    
    # Detect functional limitations
    limitation_keywords = ["mobility", "hearing", "vision", "speech", "cognitive", "mental"]
    for keyword in limitation_keywords:
        if keyword in report_lower:
            features["functional_limitations"].append(keyword)
    
    return features

def clean_text(text):
    """Clean and normalize text"""
    # Remove extra whitespace
    text = re.sub(r'\s+', ' ', text)
    return text.strip()

def format_policy_card(policy_data):
    """Format policy data for display"""
    policy = policy_data["policy"]
    
    card = f"""
### {policy['name']}

**Description:** {policy['description']}

**Benefits:**
"""
    for benefit in policy['benefits']:
        card += f"\n- {benefit}"
    
    card += "\n\n**Eligibility:**\n"
    for criteria in policy['eligibility']:
        card += f"- {criteria}\n"
    
    card += "\n**Required Documents:**\n"
    for doc in policy['documents']:
        card += f"- {doc}\n"
    
    card += f"\n**How to Apply:** {policy['how_to_apply']}"
    
    if policy_data.get("matched_keywords"):
        card += f"\n\n*Relevant because: Matches {', '.join(policy_data['matched_keywords'][:3])}*"
    
    return card