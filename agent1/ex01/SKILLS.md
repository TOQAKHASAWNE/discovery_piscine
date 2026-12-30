# SKILLS.md - HR Recruiter

## Chosen Approach
The system prompt fixes the role, format and rules once, so the user message only has to carry the candidate data. This matters because every profile is then processed with the same instructions, which makes the summaries consistent and comparable.

## Chosen Format
```
You are an HR recruiter. Always respond using these exact fields:
PROFILE: [one sentence]
STRENGTHS: [one sentence]
WATCH OUT: [one gap or missing information]
Never add anything outside these three fields.
```
I chose labeled fields because an ATS can extract consistent field names more reliably than bullets or free sentences.
