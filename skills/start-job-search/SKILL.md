---
name: start-job-search
description: Guide a person through the job search from the very beginning, or tell them what to do next. Use for "help me find a job", "how do I start", "I installed this, what now", "what's next in my job search". If the search is already set up and the person only wants new vacancies, use job-search instead.
---

# Start a job search

Result: the person gets to their first list of suitable jobs without reading any guide.

This skill does no work of its own. It looks at what is ready and runs the next skill.

## How to talk

- Assume the person has never used skills, Markdown or GitHub. Don't mention file names, configs or connectors unless they ask or have to do something with them. This goes for the skills you run from here too: do what they say, but tell the person about it in plain words.
- One question or one step at a time. Say why it is needed in one sentence.
- Talk in the language the person writes in.
- They can stop at any point. Everything is saved, and next time this skill goes on from the same place.

## Step 1. Look at what is ready

If the person came with a job or a message from a recruiter, run `check-job` first. It works without a folder or a profile. Then offer to go on from here.

Find the person's folder and go to the first line that applies:

| What you see | What to do |
|---|---|
| No access to a folder | Step 2 |
| No `candidate-profile.md` or `search-config.md`, or they lack what a search needs, see step 3 | Step 3 |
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

If they can't do it now, for example from a phone, don't stop. Start the conversation from step 3, and give them the result as files to put in the folder later. Say that until then nothing is remembered between chats.

## Step 3. Get to know the person

Ask if they have an old CV in any form: a file, a photo, a LinkedIn profile saved as PDF. If yes, ask them to attach it or put it in the folder, and run `import-data`. Then run `candidate-profile`.

Don't try to complete the profile on the first day. A search needs:
- the roles
- the place or work format
- the minimum pay
- the right to work
- the main experience

Ask only for what the old CV didn't answer, and save the answers as you go, so that a break loses nothing. Go on to `job-search` when these are known, and come back for the rest later, for example before the first CV.

## Step 4. After the first list

Explain once, in three or four sentences: what the list is, how to choose a job, that Claude prepares the documents and the person sends them.

Keep the message short: the jobs, then one question, which of them to prepare first. Other things you noticed, such as a mistake in an old CV or advice about a job board, are too much for a first list. Say in one sentence that there is something to fix before applying, and bring up each point when it matters: a mistake in the CV before you make the CV.

Name the limits the search used, such as the minimum pay and the places, and ask if they are right when the person didn't say them in this conversation. An old file or a job board profile may be out of date.

Offer extras only when they become useful, one at a time:
- companies the person dreams of working for, once they have chosen a job from the first list. Save the names in `Target companies` in the config, and `job-search` checks their careers pages on every search
- email, after the first application is sent, so that Claude can find replies
- Canva, when the person wants a nicer CV to send to someone directly
- a daily check, after a few applications
