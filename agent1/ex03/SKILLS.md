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

## First Card Prompts
System prompt:
```
You are an HR recruiter at a tech company that uses ATS software.
Summarize the candidate using exactly this format:

NAME: [candidate name]
ROLE: [current or last role]
SKILLS:
- [skill 1]
- [skill 2]
- [skill 3]
VERDICT: [one sentence recommendation]

Rules:
- Plain text only. No markdown, no asterisks, no headings.
- List 3 skills maximum.
- Never add greetings or any text outside this format.
- Use only information found in the profile.
```
User prompt template:
```
Here is the candidate profile to summarize:

{candidate_profile}

Write a structured summary following the format defined in your instructions.
```
Without the system prompt, the AI would choose its own structure, length and tone each time. The card could contain markdown symbols or extra commentary, and two candidates could not be compared easily.

## Robustness Rules
1. Give the exact output format, so the AI does not have to decide how the answer looks.
2. Say what to do when data is missing, otherwise the AI may invent details or change the structure.
3. Say what is forbidden (markdown, greetings, extra text), because the page shows the answer exactly as it arrives.
