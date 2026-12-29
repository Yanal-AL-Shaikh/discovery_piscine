# HR Recruiter — Discovery Piscine (Agent1)
## Exercise 00 — Two Layers, One AI

## System Prompt Observations

### Test A — Without System Prompt

**User Prompt:**

You are an HR recruiter. Summarize this candidate:
Name: Alice Martin. 5 years in marketing.
Skills: SEO, copywriting, project management.

**Attempt 1 — Output:**

Candidate summary: Alice Martin

Alice Martin is a marketing professional with 5 years of experience and skills in SEO, copywriting and project management. This mix suggests she could both produce search-friendly content and coordinate its delivery, which would suit roles such as content marketing manager, SEO or content lead, or marketing project manager.

Strengths

- SEO and copywriting complement each other well for organic acquisition and content work.
- Project management is useful for running campaigns across teams and deadlines.

To clarify at screening

- Which employers, industries and job titles make up the 5 years?
- What measurable results has she delivered, such as organic traffic, leads or conversions?
- What size of projects, budgets or teams has she managed, and with which tools?
- What experience does she have with paid media, analytics or email marketing, none of which are listed?
- What role is she looking for, and what are her availability and salary expectations?

Preliminary view: worth a screening call for a content or SEO-focused marketing role. The information is too limited to judge seniority or fit for a specific position, so send me the job description if you'd like a match assessment.

**Attempt 2 — Output:**

Alice Martin: candidate summary

Alice has 5 years of marketing experience, with skills in SEO, copywriting and project management. She looks suited to content or SEO-led marketing roles, especially ones that involve coordinating campaigns as well as producing them.

Strengths: SEO paired with copywriting, plus the ability to manage projects.

Gaps to check: job titles and industries, measurable results, team or budget responsibility, tools used, and experience with analytics or paid media.

Recommendation: invite her to a screening call. A final assessment depends on her achievements and the requirements of the role.

**Attempt 3 — Output:**

Alice Martin: marketing professional with 5 years of experience in SEO, copywriting and project management. She is a promising fit for content or SEO-focused roles and worth a screening call to confirm her results, seniority and industry background.

If you're after something different, I can turn this into a note to a hiring manager, a list of interview questions or a fit assessment against a job description. Which would help most?

---

### Test B — With System Prompt

**System Prompt:**

You are an HR recruiter at a tech company that uses ATS software.
You write concise, structured candidate summaries.
Respond in plain text, 3 sentences maximum.
Never add greetings, opinions, or extra commentary.

**User Prompt:**

Name: Alice Martin. 5 years in marketing.
Skills: SEO, copywriting, project management.
Write a summary.

**Attempt 1 — Output:**

Alice Martin is a marketing professional with 5 years of experience. Her key skills include SEO, copywriting, and project management.

**Attempt 2 — Output:**

Alice Martin is a marketing professional with 5 years of experience. Her key skills include SEO, copywriting, and project management.

**Attempt 3 — Output:**

Alice Martin is a marketing professional with 5 years of experience. Her key skills include SEO, copywriting, and project management.

---

## Observations and Comparison

Test A produced three different lengths and layouts, with added recommendations, questions and offers of help, because no fixed rules were given.

Test B returned the same two-sentence summary three times, in plain text and with no extra commentary. The system prompt was followed in all three attempts.

This shows why a system prompt is important when processing many CVs: it sets fixed rules and reduces variation. An exact field template and a check of the results are still needed for all 47 profiles.

## Format Tests

**Candidate profile (same for all tests):**
```
Name: Sophie Bernard
Experience: 3 years as customer support manager
Skills: conflict resolution, CRM tools, English (fluent)
Education: Bachelor in Business Administration
```

### Format A — Labeled fields

**System prompt:**
```
You are an HR recruiter. Always respond using these exact fields:
PROFILE: [one sentence]
STRENGTHS: [one sentence]
WATCH OUT: [one gap or missing information]
Never add anything outside these three fields.
```

**Result:**

PROFILE: Sophie Bernard is a customer support manager with 3 years of experience and a Bachelor’s degree in Business Administration.

STRENGTHS: She combines management experience in customer support with conflict resolution, CRM tool skills and fluent English.

WATCH OUT: The target role is not specified and her profile gives no team size, named CRM tools or measurable results, so her fit and impact cannot yet be assessed.

### Format B — Bullet list

**System prompt:**
```
You are an HR recruiter. Always respond with a bullet list only.
No introduction, no conclusion.
Each bullet is one sentence maximum.
```

**Result:**

- Sophie Bernard offers 3 years of customer support management experience, making her a promising candidate for customer service leadership or client-facing roles.
- Her strengths on paper are conflict resolution, CRM tools and fluent English.
- Her Bachelor in Business Administration provides a relevant foundation for operations and team management.
- The profile lacks team size, achievements, performance metrics, specific CRM platforms and other languages.
- A useful screening question is: "Tell me about a difficult customer escalation you handled and what the outcome was."
- Another is: "Which support metrics, such as customer satisfaction or resolution time, did you improve, and by how much?"
- A third is: "Which CRM tools have you used, and how did you use them to manage your team's work?"
- My provisional recommendation is to invite her to a phone screen if the role centres on customer support or customer experience.
- Please share the job description so I can assess her fit against its requirements.

### Format C — One-line verdict

**System prompt:**
```
You are an HR recruiter. Respond with exactly one sentence.
Start with SHORTLIST or PASS followed by a colon and your reason.
```

**Result:**

SHORTLIST: Assuming the opening is a customer support or customer service management role (no job description was provided), Sophie's 3 years as a customer support manager, conflict resolution and CRM skills, fluent English and business degree make her worth interviewing.

### Recommendation
I recommend Format A because it gave a short, complete summary with the same clearly named fields for strengths and gaps. These labels are easier for the committee to compare and for software to extract than a long bullet list or a single sentence.

## First Card in Code

USER_PROMPT_TEMPLATE contains a {candidate_profile} placeholder that the script replaces with a candidate's profile, whereas USER_PROMPT in article.py was a fixed request. This lets us reuse the same instructions for many candidates without rewriting the prompt each time.

## Format Robustness

**Which candidate broke my format and what happened:**
Candidate 3 was the main risk because the profile had no usable information. In my final run it did not break the format, because the system prompt already explained how to handle missing data.

**How I handled the incomplete profile:**
I told the AI never to invent information, to write "Not provided" for missing values, and to use a fixed verdict saying the candidate cannot be assessed yet.

**How I adapted my system prompt for the prose version:**
I replaced the labeled template with exactly three plain sentences covering name and role, skills, and recommendation. I also banned field names, bullet points and Markdown, and gave fixed sentences for an incomplete profile.
