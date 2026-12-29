# SKILLS.md — HR Recruiter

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

SEO and copywriting complement each other well for organic acquisition and content work.

Project management is useful for running campaigns across teams and deadlines.

To clarify at screening

Which employers, industries and job titles make up the 5 years?

What measurable results has she delivered, such as organic traffic, leads or conversions?

What size of projects, budgets or teams has she managed, and with which tools?

What experience does she have with paid media, analytics or email marketing, none of which are listed?

What role is she looking for, and what are her availability and salary expectations?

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

### Why the system prompt approach is more reliable:

The system prompt fixed the role, length and limits before the candidate data was sent. Test A gave three different formats with extra opinions and questions, while Test B gave the same two-sentence summary three times. This consistency matters when processing many profiles.

## Chosen Approach

I will keep the fixed rules in the system prompt and send only the candidate profile in the user message. In my test, this removed extra commentary and made the output consistent. For 47 profiles, I will also define an exact template so every summary has the same fields.

## Chosen Format

```
You are an HR recruiter. Always respond using these exact fields:
PROFILE: [one sentence]
STRENGTHS: [one sentence]
WATCH OUT: [one gap or missing information]
Never add anything outside these three fields.
```

I chose this format because its consistent labels are easy to read, compare and parse.

## First Card Prompts

**System prompt:**
```
You are an HR recruiter at a tech company that uses ATS software.

Summarize the candidate using exactly this template:

NAME: [candidate name]
ROLE: [current or last role]
SKILLS: [up to 3 relevant skills, separated by commas]
VERDICT: [one sentence recommendation]

Rules:
- Output only the four fields above.
- Use plain text only.
- Never use Markdown, HTML, greetings or extra comments.
- Use only facts provided in the candidate profile.
- Never invent missing information.
- If information is missing, write "Not provided".
```
(الصق محتوى SYSTEM_PROMPT)
```

**User prompt template:**
```
Here is the candidate profile to summarize:

{candidate_profile}

Write a structured summary following the format defined in your instructions.
```

Without the system prompt, the AI would choose its own layout, length and fields, and might add Markdown or extra comments. The card could then be messy and different for each candidate.
