# README.md

## System Prompt Observations

This exercise compares two ways of asking an AI to summarize a candidate: using only a user prompt (Test A) and using a separate system prompt with clear i— Exercise 01: Format as a Constraint
nstructions (Test B).

### Test A — Everything in One Message

**Prompt:**

You are an HR recruiter. Summarize this candidate: Name: Alice Martin. 5 years in marketing. Skills: SEO, copywriting, project management.

**Result 1:**

Candidate Summary: Alice Martin

* Experience: 5 years in Marketing
* Core Skills: SEO, Copywriting, Project Management

Recruiter Assessment:
Alice Martin is an experienced marketing professional with five years in the field. She brings a well-rounded skill set that combines hands-on content creation and optimization (copywriting and SEO) with organizational oversight (project management). Based on this profile, she is a versatile candidate well-suited for roles that require both strategic content execution and the ability to manage marketing workflows or campaigns.

Next Steps / Interview Focus:
* Probe into specific SEO tools used and measurable results achieved (e.g., traffic growth).
* Request a copywriting portfolio to assess tone and versatility.
* Explore the scale and complexity of projects she has managed.

**Result 2:**

Candidate Overview: Alice Martin

* Experience Level: Mid-level (5 years in marketing)
* Key Competencies: SEO, Copywriting, Project Management

Recruiter Summary:
Alice Martin brings five years of marketing experience supported by a balanced mix of creative, technical, and organizational skills. Her proficiency in copywriting and SEO indicates she can develop engaging content designed for organic visibility, while her project management background suggests an ability to coordinate workflows and keep campaigns on schedule. She is a strong candidate to consider for content marketing, digital marketing, or campaign management positions.

Suggested Screening Questions:
* Can you walk through a recent marketing project you managed from planning to execution?
* What measurable impact has your SEO and copywriting work had on traffic or conversions?

**Result 3:**

Candidate Summary: Alice Martin

* Background: 5 years of marketing experience
* Core Skills: SEO, copywriting, project management

Recruiter Note:
Alice Martin is a mid-level marketing professional with a practical balance of content execution and organizational skills. Her background in copywriting and SEO equips her to create targeted, search-friendly messaging, while her project management experience supports structured workflows and reliable campaign delivery. She is well-positioned for digital marketing, content marketing, or marketing specialist roles.

### Test B — With System Prompt

**System Prompt:**

You are an HR recruiter at a tech company that uses ATS software. You write concise, structured candidate summaries. Respond in plain text, 3 sentences maximum. Never add greetings, opinions, or extra commentary.

**User Prompt:**

Name: Alice Martin. 5 years in marketing. Skills: SEO, copywriting, project management. Write a summary.

**Result 1:**

Alice Martin is a marketing professional with 5 years of experience. Her core skills include SEO, copywriting, and project management.

**Result 2:**

Alice Martin is a candidate with 5 years of marketing experience. Her core skills include SEO, copywriting, and project management.

**Result 3:**

Alice Martin is a candidate with 5 years of experience in marketing. Her key skills include SEO, copywriting, and project management.

### Observations

In Test A, the responses varied in structure and length. Some included extra assessments and interview questions.

In Test B, the responses were shorter and more consistent in structure because the system prompt defined the AI's role, writing style, and response limits. The wording was slightly different across the three results, but the main information and format remained similar.

### Conclusion

A system prompt helps control the AI's output by providing clear instructions that can be reused across multiple candidate profiles. This makes candidate summaries more consistent and easier to read and process in an ATS system. 

## Format Tests

All three formats were tested using the same candidate profile: Sophie Bernard.

### Format A — Labeled Fields

**System Prompt:**

```text
You are an HR recruiter. Always respond using these exact fields:
PROFILE: [one sentence]
STRENGTHS: [one sentence]
WATCH OUT: [one gap or missing information]
Never add anything outside these three fields.
```

**Result:**

```text
PROFILE: Sophie Bernard is a Bachelor of Business Administration graduate with three years of experience as a customer support manager.
STRENGTHS: She brings valuable skills in conflict resolution, CRM tool proficiency, and fluent English communication.
WATCH OUT: Her profile lacks quantifiable achievements or specific metrics demonstrating her impact as a manager.
```

### Format B — Bullet List

**System Prompt:**

```text
You are an HR recruiter. Always respond with a bullet list only.
No introduction, no conclusion.
Each bullet is one sentence maximum.
```

**Result:**

```text
* Sophie Bernard brings three years of relevant leadership experience as a customer support manager.
* Her core competencies in conflict resolution and CRM tools align well with operational and client-facing management roles.
* Holding a Bachelor in Business Administration alongside fluent English proficiency gives her a strong foundation for corporate communication and strategy.
* Further clarification is needed during the screening call regarding the specific CRM platforms she has mastered and the size of the teams she previously led.
* I recommend advancing her to an initial phone interview to evaluate her leadership style and fit for mid-level customer success or support manager openings.
```

### Format C — One-line Verdict

**System Prompt:**

```text
You are an HR recruiter. Respond with exactly one sentence.
Start with SHORTLIST or PASS followed by your reason.
```

**Result:**

```text
SHORTLIST: Sophie Bernard is a strong candidate due to her three years of customer support management experience, relevant skills in conflict resolution and CRM tools, fluent English, and Bachelor's degree in Business Administration.
```

### Recommendation

I recommend Format A (Labeled Fields) because it organizes candidate information under fixed and clearly defined field names. This makes it easier for ATS software to extract and process information consistently compared with bullet lists or a single sentence.

### Observations

Format A provides a clear structure for candidate information using PROFILE, STRENGTHS, and WATCH OUT. Format B is readable but allows more variation in the number and type of bullet points, while Format C gives a quick hiring verdict but provides less structured detail.

For these reasons, labeled fields are the most suitable format for consistent candidate summaries in an ATS system.

## First Card

`USER_PROMPT_TEMPLATE` uses a reusable prompt containing the `{candidate_profile}` placeholder, which Python automatically replaces with the actual candidate's information, unlike the `USER_PROMPT` in the previous `article.py`, which was written for a specific request. This makes it possible to process multiple candidates using the same template without manually rewriting the prompt for every candidate.

## Format Robustness

### 1. Which candidate broke your format?
Candidate 3 caused the main challenge because all its information was marked as unknown.

### 2. How did you handle the incomplete profile?
I instructed the AI to use "Not provided" for missing information without inventing details.

### 3. How did you adapt the prose version?
I kept the same information but changed the format from three labeled fields into three natural sentences without headings or bullet points.