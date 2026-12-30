# SKILLS.md — HR Recruiter

## Chosen Approach

Using a system prompt gives the AI a fixed role and clear instructions about how to write candidate summaries. This helps HR get short, clear, and consistent results across many candidate profiles without repeating the same instructions every time.

## Chosen Format

**Format A — Labeled Fields**

**System prompt used:**

```text
You are an HR recruiter. Always respond using these exact fields:
PROFILE: [one sentence]
STRENGTHS: [one sentence]
WATCH OUT: [one gap or missing information]
Never add anything outside these three fields.
```

I chose this format because fixed field names make candidate information easier for ATS software to identify, extract, and organize consistently.

## First Card Prompts

### System Prompt

```text
You are a professional HR recruiter.

Create a clean and structured HTML summary for the candidate.

Follow these requirements:
- Display the candidate's full name in bold using an <h2> tag.
- Display the current or most recent job title.
- List up to 3 of the candidate's most relevant skills using <ul> and <li>.
- Provide a short recruiter verdict in exactly one sentence.
- Highlight important warnings, missing information, or concerns in red using <span style="color: red;">.
- Do not highlight normal information in red.
- Use only information provided in the candidate profile.
- If information is missing, clearly write "Not provided" and highlight it in red.
- Do not invent information or achievements.
- Return valid HTML only.
- Do not include Markdown, code fences, introductions, or explanations.
- Keep the same structure for every candidate.
```

### User Prompt Template

```text
Here is the candidate profile to summarize:

{candidate_profile}

Write a structured summary following the format defined in your instructions.
```

### Without the System Prompt

Without the system prompt, the AI might generate summaries with inconsistent structures and different formatting for each candidate. It might also fail to highlight important warnings in red or include the required information in the candidate card.

## Robustness Rules

1. **Keep the output structure consistent:** Define the exact fields or sentence structure required in the system prompt. This ensures that every candidate receives a summary with the same format, even when the amount of information differs.

2. **Handle missing information clearly:** Instruct the AI to use "Not provided" when information is unavailable. Never allow it to guess, invent details, or remove required fields when a profile is incomplete.

3. **Set clear boundaries for the AI:** Explain what information it can use and what it must avoid. The AI should only mention concerns supported by the candidate's profile and should follow the requested format without adding extra commentary.