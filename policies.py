"""
Indian Government Policies and Benefits for Persons with Disabilities
"""

INDIAN_PWD_POLICIES = {
    "udid": {
        "name": "Unique Disability ID (UDID)",
        "description": "National database for persons with disabilities",
        "benefits": [
            "Single document for identity proof",
            "Access to all government schemes",
            "Digital disability certificate",
            "Track welfare benefits"
        ],
        "eligibility": ["Any disability (40% or above)"],
        "documents": [
            "Disability certificate from medical board",
            "Aadhaar card",
            "Passport size photo",
            "Address proof"
        ],
        "how_to_apply": "Visit www.swavlambancard.gov.in or nearest District Disability Rehabilitation Centre",
        "keywords": ["disability", "certificate", "identification", "permanent", "chronic"]
    },
    "rpwd_act": {
        "name": "Rights of Persons with Disabilities Act, 2016",
        "description": "Comprehensive law protecting rights of PwD",
        "benefits": [
            "4% reservation in government jobs",
            "5% reservation in educational institutions",
            "Legal protection against discrimination",
            "Right to accessibility in public spaces",
            "Special courts for speedy trials"
        ],
        "eligibility": ["Persons with 21 specified disabilities"],
        "documents": ["Disability certificate (40% or above)"],
        "how_to_apply": "Rights are automatic; enforce through District Disability Officer or courts",
        "keywords": ["discrimination", "rights", "employment", "education", "accessibility"]
    },
    "adip": {
        "name": "Assistance to Disabled Persons (ADIP) Scheme",
        "description": "Financial assistance for purchase of assistive devices",
        "benefits": [
            "Wheelchairs, hearing aids, artificial limbs",
            "Visual aids, braille equipment",
            "Crutches, walkers, tricycles",
            "90% subsidy for BPL, 50% for others"
        ],
        "eligibility": [
            "Person with disability requiring assistive device",
            "Income less than ₹15,000/month (for subsidy)"
        ],
        "documents": [
            "Disability certificate",
            "Income certificate",
            "Prescription from government hospital",
            "Aadhaar card"
        ],
        "how_to_apply": "Apply through District Social Welfare Office or ALIMCO",
        "keywords": ["mobility", "hearing", "vision", "assistive", "device", "wheelchair", "aid"]
    },
    "pmjay": {
        "name": "Ayushman Bharat (PM-JAY)",
        "description": "Health insurance for economically vulnerable families",
        "benefits": [
            "₹5 lakh health cover per family per year",
            "Cashless treatment at empanelled hospitals",
            "Covers secondary and tertiary care",
            "Pre and post hospitalization expenses"
        ],
        "eligibility": [
            "SECC database beneficiaries",
            "Priority for PwD families"
        ],
        "documents": [
            "Aadhaar card",
            "Ration card",
            "Proof of disability (priority)"
        ],
        "how_to_apply": "Check eligibility at www.pmjay.gov.in or visit nearest CSC/Aarogya Mitra",
        "keywords": ["treatment", "surgery", "hospital", "medical", "insurance", "health"]
    },
    "disability_pension": {
        "name": "Disability Pension Schemes (State-wise)",
        "description": "Monthly pension for persons with severe disabilities",
        "benefits": [
            "Monthly pension (₹1000-3000, varies by state)",
            "Financial security for basic needs",
            "Additional benefits in some states"
        ],
        "eligibility": [
            "Disability 40% or above (80% in some states)",
            "Income below poverty line",
            "Age and residency criteria (state-specific)"
        ],
        "documents": [
            "Disability certificate",
            "Income certificate (BPL)",
            "Age proof",
            "Bank account details",
            "Residence proof"
        ],
        "how_to_apply": "Apply at District Social Welfare Office or online state portal",
        "keywords": ["financial", "pension", "income", "support", "severe", "permanent"]
    },
    "deen_dayal": {
        "name": "Deendayal Disabled Rehabilitation Scheme (DDRS)",
        "description": "Support for NGOs working in disability rehabilitation",
        "benefits": [
            "Free rehabilitation services",
            "Vocational training programs",
            "Community-based rehabilitation",
            "Early intervention centers"
        ],
        "eligibility": ["All persons with disabilities"],
        "documents": ["Disability certificate"],
        "how_to_apply": "Contact registered NGOs or District Rehabilitation Centers",
        "keywords": ["rehabilitation", "training", "therapy", "skill", "vocational"]
    },
    "reservation": {
        "name": "Reservation in Employment & Education",
        "description": "Quota system for PwD in government jobs and education",
        "benefits": [
            "4% reservation in government jobs",
            "3% in Group A, B, C, D posts each",
            "5% reservation in higher education",
            "Relaxation in age limit and exam fees"
        ],
        "eligibility": ["40% or above disability"],
        "documents": [
            "Disability certificate from competent authority",
            "Educational certificates",
            "Aadhaar card"
        ],
        "how_to_apply": "Apply under PwD category in job/education applications",
        "keywords": ["job", "employment", "education", "admission", "college", "government"]
    },
    "accessible_india": {
        "name": "Accessible India Campaign (Sugamya Bharat Abhiyan)",
        "description": "Universal accessibility for PwD",
        "benefits": [
            "Accessible public buildings",
            "Accessible transportation",
            "Accessible ICT ecosystem",
            "Barrier-free environment"
        ],
        "eligibility": ["All persons with disabilities"],
        "documents": ["Disability certificate for complaints"],
        "how_to_apply": "Report accessibility issues to District Administration or www.accessibleindia.gov.in",
        "keywords": ["accessibility", "barrier", "building", "transport", "infrastructure"]
    }
}

def match_policies(report_text, disability_type=None, severity=None):
    """
    Match relevant policies based on report content
    """
    matched_policies = []
    report_lower = report_text.lower()
    
    for policy_id, policy in INDIAN_PWD_POLICIES.items():
        score = 0
        matched_keywords = []
        
        # Keyword matching
        for keyword in policy.get("keywords", []):
            if keyword in report_lower:
                score += 1
                matched_keywords.append(keyword)
        
        # Add all policies with matched keywords
        if score > 0:
            matched_policies.append({
                "id": policy_id,
                "policy": policy,
                "relevance_score": score,
                "matched_keywords": matched_keywords
            })
    
    # Sort by relevance
    matched_policies.sort(key=lambda x: x["relevance_score"], reverse=True)
    
    # Always include UDID and RPWD Act as they're universal
    universal_policies = ["udid", "rpwd_act"]
    for policy_id in universal_policies:
        if not any(p["id"] == policy_id for p in matched_policies):
            matched_policies.append({
                "id": policy_id,
                "policy": INDIAN_PWD_POLICIES[policy_id],
                "relevance_score": 0,
                "matched_keywords": []
            })
    
    return matched_policies[:6]  # Return top 6 most relevant