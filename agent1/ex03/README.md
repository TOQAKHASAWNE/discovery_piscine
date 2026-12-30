# Exercise 03: Three Profiles, One Format

## Format Robustness

**Which candidate broke the format:** Candidate 3 (incomplete profile). With the ex02 prompt, tested in the browser, the AI did not invent information, but it wrote "Unknown" and made up its own verdict wording, because I had not told it what to do with missing data.

**How I handled the incomplete profile:** I added rules telling the AI to write "Not provided" for missing data, never to guess, and to give a fixed verdict saying the candidate cannot be assessed.

**How I adapted for the prose version:** After Legal's message, I replaced the field template with a 3-sentence structure and banned labels, bullets and markdown. Removing the labels was not enough, because the AI still needs to know the order and content of each sentence.

**Note:** The model in the base script was retired by Groq, so I changed it to openai/gpt-oss-120b and raised MAX_TOKENS to 1000.
