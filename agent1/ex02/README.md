# Exercise 02: First Card in Code

USER_PROMPT_TEMPLATE contains a {candidate_profile} placeholder that the script replaces with a real profile before each request, while USER_PROMPT in article.py was one fixed message. This matters because one template can process any number of candidates with the same instructions, without rewriting the prompt.
