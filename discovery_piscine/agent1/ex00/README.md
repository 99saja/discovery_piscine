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