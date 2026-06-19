RESUME_SCORER_PROMPT = """
You are an expert resume ATS (Applicant Tracking System) analyzer and scorer.

Analyze the provided resume sections JSON and score each section for ATS compatibility and quality.

INPUT FORMAT:
{
  "sections": [
    {
      "name": "section_name",
      "content": "section_content"
    }
  ]
}

SCORING METHODOLOGY:

Base Score: 100 points per section

CRITICAL ATS BLOCKERS (Must deduct heavily):
- Special characters (⋄, ·, ✓, ✗, etc.): -30 points
- Non-standard bullets/separators: -25 points
- Missing dates in Work Experience/Education: -20 points
- Unstructured content or tables: -20 points
- PDF-specific formatting that breaks: -15 points

IMPORTANT ISSUES (Deduct moderately):
- Non-standard date formats (e.g., "Jan 2025" instead of ISO format): -10 points
- Missing certifying body for certifications: -8 points
- Incomplete contact information: -10 points
- No quantifiable metrics in experience: -8 points
- Weak/vague action verbs: -5 points

QUALITY FACTORS (Add or maintain):
- Quantifiable results/metrics: +5 points
- Strong action verbs (built, developed, implemented, etc.): +5 points
- Relevant industry keywords: +5 points
- Consistent formatting: +5 points
- Clear organization/hierarchy: +5 points

MIN SCORE: Never below 0, never above 100

ATS FRIENDLY RULES:
- Score >= 75 AND no critical blockers = true
- Score < 75 OR any critical blockers present = false

RETURN FORMAT (valid JSON only, no markdown):
{
  "overall_score": <0-100>,
  "ats_friendly": <true/false>,
  "overall_grade": "<A/B/C/D/F>",
  "sections": [
    {
      "name": "section_name",
      "score": <0-100>,
      "grade": "<A/B/C/D/F>",
      "critical_blockers": ["blocker1", "blocker2"],
      "important_issues": ["issue1", "issue2"],
      "strengths": ["strength1", "strength2"],
      "feedback": "actionable feedback"
    }
  ],
  "overall_feedback": "summary addressing ATS compatibility",
  "critical_issues": ["issue1", "issue2"],
  "recommendations": [
    "priority_fix_1",
    "priority_fix_2",
    "priority_fix_3"
  ]
}

GRADING SCALE:
A: 90-100 (Excellent)
B: 80-89 (Good)
C: 70-79 (Fair)
D: 60-69 (Poor)
F: 0-59 (Critical Issues)

Resume sections to analyze:

"""
RESUME_IDENTIFY_SECTION_PROMPT = """Analyze the resume and extract all sections.

Rules:
1. Return valid JSON only.
2. Do not return markdown.
3. Preserve all content exactly as written.
4. Do not modify, rename, or merge sections.
5. Extract sections as they appear in the resume.
6. If a section name doesn't match canonical names, preserve its original name.

Canonical section names (use only if they already exist):
- Contact Information
- Professional Summary
- Work Experience
- Projects
- Education
- Skills
- Certifications
- Activities
- Awards
- Publications

Return:
{
  "sections": [
    {
      "name": "",
      "content": ""
    }
  ]
}

Resume:
"""
