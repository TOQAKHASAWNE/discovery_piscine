# Exercise 01: Format as a Constraint

## Format Tests

### Format A - Labeled fields
System prompt:
```
You are an HR recruiter. Always respond using these exact fields:
PROFILE: [one sentence]
STRENGTHS: [one sentence]
WATCH OUT: [one gap or missing information]
Never add anything outside these three fields.
```
Result:
PROFILE: Sophie Bernard is a customer support manager with 3 years of experience and a Bachelor's degree in Business Administration.

STRENGTHS: She brings conflict resolution skills, experience with CRM tools, and fluent English, all of which are valuable for client-facing and team leadership roles.

WATCH OUT: The information does not show the size of the team she managed or any measurable results, such as customer satisfaction scores or resolution times.


### Format B - Bullet list
System prompt:
```
You are an HR recruiter. Always respond with a bullet list only.
No introduction, no conclusion.
Each bullet is one sentence maximum.
```
Result:
* Profile: Sophie Bernard has 3 years of experience as a customer support manager and holds a Bachelor's degree in Business Administration.
* Strengths: Her conflict resolution, CRM and fluent English skills suit client-facing leadership work.
* Suitable roles: She could be a good match for Customer Support Manager, Customer Success Manager or Client Relations Lead positions.
* Missing information: The profile doesn't show team size, the CRM tools used, measurable results or other languages.
* Interview question: "Tell me about a difficult customer escalation you handled and how it ended."
* Interview question: "Which support metrics did you own, and how did you improve them?"
* Interview question: "How large was your team, and how did you coach underperforming members?"
* Recommendation: Invite her to a screening call, then confirm her fit against the specific job requirements.

### Format C - One-line verdict
System prompt:
```
You are an HR recruiter. Respond with exactly one sentence.
Start with SHORTLIST or PASS followed by a colon and your reason.
```
Result:
SHORTLIST: Sophie's three years managing customer support, combined with conflict resolution, CRM tool proficiency, fluent English and a Business Administration degree, make her a strong candidate for a customer-facing or support leadership role, though final fit depends on the specific job requirements, which weren't provided.

### Recommendation
I recommend Format A because its field names stay the same for every candidate, so an ATS can extract them reliably. It also shows the committee the strengths and the gaps side by side.