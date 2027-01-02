---
name: candidate-profile
description: Create or update a job seeker's full profile with education, experience, skills and form answers, and their job preferences in search-config.md. Use for "build my career file", "update my profile", "collect my experience".
---

# Candidate profile

Result: two files about a person who is looking for a job, in any profession:
- `candidate-profile.md`: who they are. CVs, cover letters, application forms and the `job-search` skill take their facts from it.
- `search-config.md`: what they want and where to look. Every other skill reads it. Its template is in the `job-search` skill.

Keep each fact in one file only, so they can't disagree.

The profile is not a CV. A CV is short and sells. The profile is complete and honest, and includes things a CV leaves out. It is never sent to employers.

Write the files in English unless the person asks for another language. Talk to them in the language they write in.

## Main rules

1. **Never invent anything.** Every fact comes from a document or from the person. One made-up skill will surface in an interview and undermine the rest.
2. **Mark what is uncertain.** No mark: a fact from a source. `[assumed]`: a likely link the person has not confirmed. `[fill in]`: only the person knows.
3. **Separate the person's work from the team's.** "Integrated the model" and "built the model" are different claims. If the role is unclear, ask.
4. **When sources disagree, show both versions** and ask which is right. Don't choose silently.
5. **Store no secrets.** Passwords, codes, passport numbers and bank details never go into the file, even if the person sends them.

## Step 1. Find what already exists

Check the person's folder and the project files. If a profile exists, read all of it and add to it. An older profile may have another name, such as `Experience - full source.md`: keep its name, structure and wording, and add only the missing sections.

If there are old CVs, notes or files from an earlier version, in the `import/` folder or named by the person, run the `import-data` skill first. It moves their facts into both files. Then go on from step 3 with what is still missing.

Otherwise gather sources: every CV version, LinkedIn, job board profiles, project notes, and what the person wrote in chat. Ask for anything missing in one message. If there are no documents at all, start with a conversation.

## Step 2. Write a draft

Fill in the template below with what you found and save the file right away. Correcting a draft is easier than answering an empty questionnaire. Mark gaps `[fill in]` and list them in section 11.

## Step 3. Interview the person

Start with what affects the search most:

1. Preferences and hard limits (`Target` and `Limits` in `search-config.md`) and right to work (section 3). Jobs can't be filtered without them. Ask with the two short blocks of questions in step 3 of the `start-job-search` skill, only about what is empty. `any` and `skipped` are answers, not gaps.
2. The last two jobs: what the organization or product was, what the person did themselves, what was hard, how it ended.
3. Earlier jobs, education, languages.
4. Interview stories.
5. Companies they would like to join, for `Target companies` in the config. Leave this until after the first list of jobs.

From the second point on, ask **one question at a time**: stories about work need room.

Answers may be long, out of order or dictated. Sort them into sections yourself, save the file, and say briefly what you added. If the person doesn't remember exact numbers, an order of magnitude marked "approximately" is fine. "I don't remember" and "skip" are answers too: leave `[fill in]` and move on. The first time they can't remember something about a job, mention once that another AI assistant may: [this page](https://github.com/MykytaPozdniakov/job-search-skills/blob/main/docs/features/ai-export.md) has a prompt that collects what it knows, and `import-data` reads the answer.

Stop when the config and sections 1 to 5 are filled in, or earlier if the person is tired. The rest can be added later.

## Step 4. Check and show

- Dates don't contradict each other. Gaps and overlaps are noted.
- Every skill says where it was used.
- Section 3 and the config's `Target` and `Limits` have no gaps. If they do, raise those first: without them `job-search` searches blind.
- The file holds no secrets.

In your reply, link both files, say what changed, and name up to three of the most important gaps.

## File template

Keep the section numbers and names, because `job-search` uses them to find data. Delete rows that don't apply.

```markdown
# <Name>: candidate profile

**Private source file. Do not send it to employers.**
Last updated: <date>. Sources: <list>
Marks: no mark = from a source, [assumed] = not confirmed, [fill in] = only the candidate knows.

## 1. Basics
| Item | Value |
|---|---|
| Name (as in documents / as in CV) | |
| Email, phone | |
| LinkedIn, GitHub, portfolio | |
| Current title, years of experience | |
| Licences and registrations needed for the profession | |
| Languages and levels | |

## 2. Job preferences
Kept in `search-config.md`, so that one file controls the search.

## 3. Location and right to work
| Item | Value |
|---|---|
| Country and city of residence | |
| Citizenship, residence and work permits | |
| Countries where the candidate can work without sponsorship | |
| Contract setup: employee, contractor, own company | |
| Relocation and business trips | |

## 4. Education
For each place: name, years, field as written in the diploma, degree. Courses and certificates separately.

## 5. Work experience
First a table: real dates, company, title, topic. Then a section per job, newest first:
- Organization, product or service: what it is and who it is for
- Confidentiality: what can't be named, and a safe way to say it
- What the candidate did personally
- Hard problems and results, numbers with their source
- Tools, methods or technologies used
- Reason for leaving
- Draft CV bullets

## 6. Skills
| Area | Skills | Where used, how deep, how recent |
|---|---|---|

## 7. Interview stories
Problem, actions, result, lesson. 3 to 6 stories on different topics.

## 8. What to emphasize, what not to claim
| Applying for | Lead with |
|---|---|
Below: claims to avoid, and accurate wording to use instead.

## 9. Answers for application forms
| Question | Approved answer |
|---|---|
| Notice period / start date | |
| Salary expectation | |
| Work authorization and sponsorship | |
| References | |
| Why are you looking for a job | |
Only answers the candidate has confirmed.

## 10. CV files
| Version | Use for | File or link | Date |
|---|---|---|---|

## 11. Blanks to fill in
A numbered list of every [fill in], most important first.
```
