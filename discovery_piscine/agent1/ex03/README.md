# README.md — Exercise 01: Format as a Constraint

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