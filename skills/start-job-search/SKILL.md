---
name: start-job-search
description: Guide a person through the job search from the very beginning, or tell them what to do next. Use for "help me find a job", "how do I start", "I installed this, what now", "what's next in my job search". If the search is already set up and the person only wants new vacancies, use job-search instead.
---

# Start a job search

Result: the person gets to their first list of suitable jobs without reading any guide.

This skill does no work of its own. It looks at what is ready and runs the next skill.

## How to talk

- Assume the person has never used skills, Markdown or GitHub. Don't mention file names, configs or connectors unless they ask or have to do something with them. This goes for the skills you run from here too: do what they say, but tell the person about it in plain words.
- One step at a time, and one question at a time, except for the short lists of questions in step 3. Say why it is needed in one sentence.
- Talk in the language the person writes in.
- They can stop at any point. Everything is saved, and next time this skill goes on from the same place.

## Step 1. Look at what is ready

If the person came with a job or a message from a recruiter, run `check-job` first. It works without a folder or a profile. Then offer to go on from here.

Find the person's folder and go to the first line that applies:

| What you see | What to do |
|---|---|
| No access to a folder | Step 2 |
| No `candidate-profile.md` or `search-config.md`, or block 1 of the questions in step 3 has empty fields | Step 3 |
| Both are ready, no jobs in `applications.md` | Run `job-search`, then step 4 |
| There are jobs | Go by their statuses, below |

An older profile may have another name, such as `Experience - full source.md`. Don't start a new one next to it.

| Status | What to do |
|---|---|
| `offer` | Help them compare it with what they want, and leave the decision to them |
| `interview` | Offer `interview-prep` |
| `need manual input` | Read `Notes` in that row and ask for what is missing |
| `cv ready` | Offer `apply` |
| `just found` | Show the best three and ask which one to prepare. Then run `create-cv` |
| `applied` or `pending` | Offer `check-status` |
| Only `rejected`, `withdrawn` or `closed` | Offer `job-search` |

Usually several of these apply. Start with what has a date, such as an interview, then go down the table. Offer one thing and name the rest in one sentence.

If the person asks for something specific, do that instead of the next step in the table.

## Step 2. Get a folder

Ask the person to make an empty folder for the job search on their computer and to give Claude access to it. Tell them what will be kept there: their profile, CVs, letters and the list of jobs.

If they can't do it now, for example from a phone, don't stop. Start the conversation from step 3, use attached files as they are, and give them the result as files to put in the folder later. Say that until then nothing is remembered between chats.

## Step 3. Get to know the person

Ask if they have an old CV in any form: a file, a photo, a LinkedIn profile saved as PDF. If yes, ask them to attach it or put it in the folder, and run `import-data`. Then ask the questions below, and only then search: people often don't think of a condition until they see a job that breaks it.

If there is no CV, they can simply answer the questions. Offer one other way, in one sentence and only once: if another AI assistant, such as ChatGPT or Gemini, remembers their chats about work, [this page](https://github.com/MykytaPozdniakov/job-search-skills/blob/main/docs/features/ai-export.md) has a prompt that collects what it knows.

If `import-data` found a preference in an old file, such as pay or place, don't ask about it twice: make it one of the answers below and let the person confirm it.

### How to ask

- First show what you already know, so that they only correct it: "I understand you are a graphic designer with 5 years of experience. Is that right?" Don't ask what the CV or the chat has already answered.
- Ask in two short blocks, one after the other, at most nine questions together. A search needs the first. The second can be skipped as a whole: say so.
- If this chat has a form with ready options, use it, up to four questions on a screen. If not, send each block as one numbered list that can be answered in one line, such as "1 remote, 2 from 2000".
- Give ready options and "doesn't matter" for every question. "Doesn't matter" and "skip" are answers: write `any` or `skipped` in the field and don't ask again before a search.
- Save the answers after each block, so that a break loses nothing.
- At the end, show the result in three to five lines and ask if it is right. Then run `job-search`.
- If some fields are already filled in, ask only about the empty ones. If none are empty, don't ask anything.

### Block 1. Needed for a search

| Question | Options | Where it goes |
|---|---|---|
| What kind of job, and at what level? | From the CV, to correct | Config 1: `Roles`, `Level` |
| Where do you want to work from? | Remote, hybrid, on-site, doesn't matter. If an office is possible: which cities. If remote is possible: companies from which country, the one they live in, their home country or any | Config 1: `Work format`, `Where the job can be` |
| Where do you live, and in which countries can you work without an employer's help with a visa? | Their own words | Profile 3 |
| What is the least you would work for? | Amount and currency, per month, year or hour, before or after tax | Config 2: `Minimum pay` |
| Which languages can you work in, and how well? | Language and level | Profile 1: `Languages` |

If there is no CV, also ask with the first question what they did in their last one or two jobs and for how long. Save it in the profile: a search can't judge the fit without it.

### Block 2. To leave out jobs that don't suit

| Question | Options | Where it goes |
|---|---|---|
| Would you move for a job? | No, within the country, to another country and which, only with help with a visa | Profile 3: `Relocation`, Config 1: `Where the job can be` |
| What kind of employment? | Full-time, part-time, contract or freelance, internship, doesn't matter | Config 1: `Employment` |
| What hours suit you? | Regular, flexible, shifts, no nights or weekends, a time zone | Config 2: `Working hours` |
| What should I never offer? | Industries, countries, companies, agencies | Config 2: `Do not offer` |

The country where a person lives and the country of the employer are two different things: someone in Slovakia may want a remote job in a Ukrainian company. Write both, for example `Remote: companies in Ukraine or the EU. On-site: Bratislava`. Never guess a country from the person's name or the language they write in: ask.

You can replace one question of block 2 with one that decides more in their profession, such as a licence for a nurse, a portfolio for a designer or a driving licence for a driver.

### What to be careful with

- About documents, ask only **where they can work**. Don't ask for numbers, scans, the type of visa or citizenship.
- Don't ask about age, family, health or military service. If they name such a thing themselves as a condition for the job, write the condition in `Limits` in their words, and nothing more.
- If they don't know what pay to name, don't suggest a number. Write `skipped`, offer to look at jobs without this filter, and come back to it after the first list.
- If they mention the size or type of company they like, write it in `Nice to have`. Don't ask about it. Don't ask when they can start either: that matters before the first application, not for a search.

The rest of the profile can wait. Run `candidate-profile` for it later, for example before the first CV.

## Step 4. After the first list

Explain once, in three or four sentences: what the list is, how to choose a job, that Claude prepares the documents and the person sends them.

Keep the message short: the jobs, then one question, which of them to prepare first. Other things you noticed, such as a mistake in an old CV or advice about a job board, are too much for a first list. Say in one sentence that there is something to fix before applying, and bring up each point when it matters: a mistake in the CV before you make the CV.

Name the limits the search used, such as the minimum pay and the places, and ask if they are right when the person didn't say them in this conversation. An old file or a job board profile may be out of date.

Offer extras only when they become useful, one at a time:
- companies the person dreams of working for, once they have chosen a job from the first list. Save the names in `Target companies` in the config, and `job-search` checks their careers pages on every search
- email, after the first application is sent, so that Claude can find replies
- Canva, when the person wants a nicer CV to send to someone directly
- a daily check, after a few applications
