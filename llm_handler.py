"""
LLM Handler with demo mode support
"""

import os
from typing import Optional

# Demo mode flag
DEMO_MODE = True

class LLMHandler:
    def __init__(self, api_key: Optional[str] = None):
        self.api_key = api_key
        self.demo_mode = DEMO_MODE or not api_key
        
        if not self.demo_mode:
            try:
                import google.generativeai as genai
                genai.configure(api_key=api_key)
                self.model = genai.GenerativeModel('gemini-pro')
            except Exception as e:
                print(f"Failed to initialize LLM: {e}")
                self.demo_mode = True
    
    def simplify_report(self, report_text: str, mode: str = "simple") -> str:
        """Simplify medical report based on mode"""
        
        if self.demo_mode:
            return self._demo_simplify_report(report_text, mode)
        
        # Real LLM implementation
        try:
            prompts = {
                "simple": "Explain this medical report in very simple, non-medical language that anyone can understand:",
                "bullet": "Summarize this medical report in clear bullet points:",
                "caregiver": "Explain this medical report to a caregiver, focusing on what they need to know:",
                "professional": "Provide a professional medical summary of this report:"
            }
            
            prompt = f"{prompts.get(mode, prompts['simple'])}\n\n{report_text}"
            response = self.model.generate_content(prompt)
            return response.text
        except Exception as e:
            return f"Error generating response: {str(e)}"
    
    def answer_question(self, question: str, report_context: str) -> str:
        """Answer questions about the medical report"""
        
        if self.demo_mode:
            return self._demo_answer_question(question, report_context)
        
        # Real LLM implementation
        try:
            prompt = f"""Based on this medical report:
{report_context}

Answer this question in simple, clear language:
{question}"""
            
            response = self.model.generate_content(prompt)
            return response.text
        except Exception as e:
            return f"Error generating response: {str(e)}"
    
    def _demo_simplify_report(self, report_text: str, mode: str) -> str:
        """Demo mode: Generate realistic mock responses"""
        
        snippets = report_text[:200].lower()
        
        if mode == "simple":
            return f"""**What This Report Says (In Simple Words):**

The patient has been examined and the doctors have found some health conditions that need attention. Based on the medical findings:

- **Main Condition:** The report indicates a health condition that affects daily activities
- **What It Means:** This condition may impact mobility, comfort, or ability to perform certain tasks
- **Current Status:** The condition is being monitored and may require ongoing care
- **What's Important:** The patient should follow the doctor's advice and attend regular check-ups

**Important:** This is a simplified explanation. Please consult with your doctor for detailed medical advice.

*[DEMO MODE – API NOT ENABLED YET]*
"""
        
        elif mode == "bullet":
            return f"""**Medical Report Summary:**

- **Patient Status:** Under medical care for documented condition
- **Primary Findings:** Functional limitations identified requiring assessment
- **Severity:** Condition noted in medical evaluation
- **Recommendations:** Follow-up care and monitoring advised
- **Documentation:** Report suitable for disability certification if criteria met
- **Next Steps:** Consult specialist for management plan

*[DEMO MODE – API NOT ENABLED YET]*
"""
        
        elif mode == "caregiver":
            return f"""**Information for Caregivers:**

**What You Need to Know:**
The patient has a medical condition documented in this report. As a caregiver, here's what matters:

**Daily Care:**
- The patient may need assistance with certain activities
- Monitor for any changes in symptoms or comfort
- Maintain a routine for medications if prescribed

**Important Points:**
- Keep this report safe for future medical appointments
- The condition may qualify for government assistance programs
- Regular check-ups are important for monitoring progress

**When to Seek Help:**
- If symptoms worsen or new symptoms appear
- For questions about medications or treatment
- To explore rehabilitation or support services

**Support Available:**
This condition may qualify for government benefits. Check the "Policies & Benefits" tab to see what assistance is available.

*[DEMO MODE – API NOT ENABLED YET]*
"""
        
        else:  # professional
            return f"""**Professional Medical Summary:**

**Clinical Documentation:** Medical report indicates diagnosed condition with functional implications.

**Assessment Findings:** Objective evaluation demonstrates measurable impact on patient's functional capacity.

**Clinical Significance:** Documentation supports assessment for disability certification under applicable guidelines.

**Recommendations:** 
- Continued medical management
- Functional assessment for rehabilitation services
- Documentation for disability benefits eligibility
- Periodic re-evaluation as clinically indicated

**Certification Note:** Report contains sufficient clinical evidence for disability certification proceedings if applicable criteria are met.

*[DEMO MODE – API NOT ENABLED YET]*
"""
    
    def _demo_answer_question(self, question: str, report_context: str) -> str:
        """Demo mode: Generate contextual answers"""
        
        question_lower = question.lower()
        
        # Common question patterns
        if any(word in question_lower for word in ["mean", "what is", "explain"]):
            return """Based on the medical report, this refers to a health condition that has been clinically documented. Medical conditions can vary in severity and impact. 

The important thing is that this documentation provides:
- Official medical evidence of the condition
- Basis for seeking appropriate treatment
- Support for accessing disability benefits if eligible
- Foundation for any workplace or educational accommodations needed

For a detailed explanation specific to this condition, please consult with your treating physician.

*[DEMO MODE – API NOT ENABLED YET]*"""
        
        elif any(word in question_lower for word in ["do", "next", "should", "action"]):
            return """**Recommended Next Steps:**

1. **Medical Care:** Continue following your doctor's treatment plan and attend all scheduled appointments

2. **Documentation:** Keep this medical report safe - you'll need it for:
   - Future medical visits
   - Disability certificate applications
   - Insurance or benefits claims

3. **Government Benefits:** Check your eligibility for:
   - UDID (Unique Disability ID)
   - Disability pension (if severe)
   - Assistive devices (wheelchairs, aids)
   - Employment reservation

4. **Support Services:** Consider exploring:
   - Rehabilitation programs
   - Support groups
   - Vocational training (if needed)

Check the "Policies & Benefits" tab to see specific programs you may qualify for.

*[DEMO MODE – API NOT ENABLED YET]*"""
        
        elif any(word in question_lower for word in ["permanent", "cure", "recovery", "heal"]):
            return """**About Permanency and Recovery:**

Whether a condition is permanent depends on several factors:
- The specific diagnosis
- Severity and duration
- Response to treatment
- Medical prognosis

According to the medical report:
- Some conditions may improve with treatment
- Others may be chronic (long-term) requiring ongoing management
- Permanency is determined by medical boards for disability certification

**Important:** Only your treating physician can provide a definitive prognosis for your specific condition. This report documents the current state, but medical evaluations can be updated as conditions change.

For disability benefits, typically conditions lasting 1+ year or permanent conditions qualify.

*[DEMO MODE – API NOT ENABLED YET]*"""
        
        elif any(word in question_lower for word in ["benefits", "help", "support", "assistance"]):
            return """**Available Support and Benefits:**

Based on this medical documentation, you may be eligible for:

**Financial Support:**
- Disability pension (state-specific, ₹1000-3000/month)
- Assistive devices with 50-90% subsidy
- Health insurance under Ayushman Bharat

**Employment & Education:**
- 4% job reservation in government sector
- 5% reservation in educational institutions
- Workplace accommodations

**Healthcare:**
- Priority healthcare services
- Rehabilitation programs
- Free/subsidized assistive devices

**Rights & Protection:**
- Legal protection under RPWD Act 2016
- Right to accessibility
- Anti-discrimination protections

Visit the "Policies & Benefits" tab to see detailed eligibility and application procedures.

*[DEMO MODE – API NOT ENABLED YET]*"""
        
        else:
            return f"""Thank you for your question about: "{question}"

Based on the medical report provided, this documentation can help you:

1. **Understand your medical status** - The report contains clinical findings from qualified medical professionals
2. **Access support services** - Medical documentation is often required for disability benefits
3. **Make informed decisions** - About treatment options and lifestyle adjustments

For specific medical advice about your condition, please consult directly with your healthcare provider. They can provide personalized guidance based on your complete medical history.

You can also explore the "Policies & Benefits" tab to see what government support programs you may be eligible for.

*[DEMO MODE – API NOT ENABLED YET]*"""