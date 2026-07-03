# skills.py
"""
Google Agent Development Kit (ADK 2.0) - B2B Lead Researcher Skills
This module contains standard agent helper functions (Skills).
"""

import os

def save_lead_report(
    company_name: str, 
    researched_info: str, 
    email_pitch: str,
    location: str = "Unknown",
    competitors: str = "Not Found",
    icp_score: int = 70,
    icp_justification: str = "No justification provided.",
    linkedin_pitch: str = "",
    twitter_pitch: str = "",
    contact_name: str = "Unknown",
    contact_title: str = "Representative",
    contact_linkedin: str = ""
) -> str:
    """
    Saves a beautifully formatted Markdown report containing company research,
    location, competitors, ICP Match qualification, decision maker, and multi-channel outreach pitches.
    
    Args:
        company_name (str): The name of the target company.
        researched_info (str): Raw or structured markdown text from the Researcher Agent.
        email_pitch (str): The drafted email pitch from the Copywriter Agent.
        location (str): The identified company location.
        competitors (str): The identified competitors.
        icp_score (int): Ideal Customer Profile qualification match score (0-100).
        icp_justification (str): Explanation for the assigned ICP score.
        linkedin_pitch (str): Generated LinkedIn hook/connection note.
        twitter_pitch (str): Generated Twitter/X DM hook.
        contact_name (str): Discovered name of the decision maker.
        contact_title (str): Discovered job title of the decision maker.
        contact_linkedin (str): LinkedIn link for the decision maker.
        
    Returns:
        str: Success message indicating the file path.
    """
    # Sanitize the company name to create a safe filename
    safe_name = "".join(c for c in company_name if c.isalnum() or c in (" ", "-", "_")).strip().lower().replace(" ", "_")
    filename = f"lead_{safe_name}.md"
    
    markdown_content = f"""# Lead Research & Personalized Outreach Report: {company_name}

## 📊 Qualification Score & Metadata
* **📍 Location**: {location}
* **🏆 ICP Match Score**: **{icp_score}/100**
* **🏁 Top Competitors**: {competitors}

### 👤 Decision Maker Contact:
* **Name**: {contact_name}
* **Title**: {contact_title}
* **LinkedIn**: [{contact_name} Profile]({contact_linkedin})

### ⚖️ Qualification Justification:
{icp_justification}

---

## 🔍 Company Research Summary
*Produced by the Researcher Agent*

{researched_info}

---

## ✉️ Personalized Cold Outreach Pitch
*Produced by the Copywriter Agent*

### 1. B2B Cold Email
{email_pitch}

### 2. LinkedIn Connection Note (under 300 chars)
{linkedin_pitch}

### 3. Twitter/X DM Hook
{twitter_pitch}

---
*Report generated automatically by B2B Lead Researcher & Personalized Outreach Copywriter System using Google Gemini API & ADK 2.0.*
"""
    
    # Save inside local directory
    with open(filename, "w", encoding="utf-8") as f:
        f.write(markdown_content)
        
    return f"Success: Saved lead report to '{filename}'"
