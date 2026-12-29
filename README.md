# Job search skills for Claude

[![License: Apache 2.0](https://img.shields.io/badge/license-Apache_2.0-blue.svg)](LICENSE)
[![Pull requests welcome](https://img.shields.io/badge/pull_requests-welcome-brightgreen.svg)](CONTRIBUTING.md)

Ten Claude skills for the whole job search: build your profile, find and score jobs, check a job someone sent you, tailor your CV, write cover letters, prepare applications, track replies and get ready for interviews.

They work for any profession. The skills hold no job titles, industries or job boards. All of that is in one file, `search-config.md`, which you change to change the search.

Your profile, CVs, letters and applications stay in your own folder. This repository holds only the guide, the skills and examples, and `.gitignore` keeps personal files out of it.

## Quick start

You don't need email, Canva or any other connector to begin.

Install the plugin:

1. In Claude, open **Customize > Plugins** and choose **Add marketplace**.
2. Paste `https://github.com/MykytaPozdniakov/job-search-skills`.
3. Install **Job Search**.
4. Turn on **Sync automatically** for the marketplace, so new versions arrive by themselves.

In Claude Code: `/plugin install job-search-skills --marketplace MykytaPozdniakov/job-search-skills`

**Try it without any setup:** paste a job post, or a link to one, and ask `is this job worth it?` Claude asks three short questions and gives a rough answer. With a profile, the answer is more precise.

Then start the search:

1. Say: `help me find a job`. Claude asks for a folder to keep your files in, an old CV if you have one, and what you are looking for. Then it shows you the first jobs. You can stop at any time and say the same thing later to go on.
2. For a job you like: `create a CV for job 7`, then `apply to job 7`. You get the CV, the letter, the link and answers to copy.
3. Send the application yourself, then say: `I applied to job 7`.

The number is the ID of the job in your list. A company name, job title or link works too.

## Features

| Feature | Needs | Without it |
|---|---|---|
| Profile, job search, simple CV and cover letter, interview cheat sheet | A folder on your computer, internet access | This is the base |
| [Replies from companies](docs/features/company-replies.md) | Email, such as Gmail | Only job board messages are checked, and you tell Claude about the rest |
| [Designed CV](docs/features/designed-cv.md) | Canva | You still have the simple CV |

## The skills

| Skill | Say | Result |
|---|---|---|
| [start-job-search](skills/start-job-search/SKILL.md) | "help me find a job", "what's next?" | Claude looks at what is ready and takes you to the next step |
| [import-data](skills/import-data/SKILL.md) | "import my data" | Facts from your old files in the profile, the config and `applications.md` |
| [candidate-profile](skills/candidate-profile/SKILL.md) | "build my career file" | The profile and the search config |
| [job-search](skills/job-search/SKILL.md) | "any new jobs?" | New rows in `applications.md`, each with a fit score from 1 to 5 |
| [check-job](skills/check-job/SKILL.md) | "is this job worth it?", "a recruiter wrote to me" | A clear answer with the reason, warning signs, and a draft reply to a recruiter |
| [check-status](skills/check-status/SKILL.md) | "check my applications" | Updated statuses, then new jobs. Can run every day |
| [create-cv](skills/create-cv/SKILL.md) | "create a CV for job 7" | A simple one-column CV as PDF and Word, a cover letter, the saved job post |
| [prettify-cv](skills/prettify-cv/SKILL.md) | "make the CV for job 7 look nice" | The same CV with a design, in Canva and as a PDF |
| [apply](skills/apply/SKILL.md) | "apply to job 7" | The right CV for where it goes, the letter, the link and answers to copy |
| [interview-prep](skills/interview-prep/SKILL.md) | "prepare me for the interview for job 7" | A one-page cheat sheet: the company, its size and offices, what you sent, questions to ask |

## What Claude won't do

- Fill in or send an application, or message an employer. Claude prepares everything, you check it and send it.
- Invent experience. If a job asks for something the profile doesn't have, Claude tells you.
- Enter passwords, solve captchas or create accounts without asking.
- Collect contacts or data on LinkedIn, because your account could be restricted. The `Company` column is there so you can search by hand.

## Learn more

- [Setup](docs/setup.md): the folder, the plugin, old files, job boards, the daily run, updates
- [How it works](docs/how-it-works.md): what is in which file, what each status means
- [Examples](examples/): filled-in search configs and CV customs by country
- [Test your ATS](docs/test-your-ats.md): for recruiting teams that want to check their own system
- [Roadmap](ROADMAP.md) and [changelog](CHANGELOG.md): what could come next, and what has changed

## Contributing

Bug reports, ideas and pull requests are welcome, and you don't need to write code: the skills are plain Markdown.

- **Something doesn't work, or you have an idea:** [open an issue](https://github.com/MykytaPozdniakov/job-search-skills/issues/new/choose).
- **You have a question or want to show your setup:** [start a discussion](https://github.com/MykytaPozdniakov/job-search-skills/discussions).
- **You want to change something:** read [CONTRIBUTING.md](CONTRIBUTING.md), then open a pull request into `develop`. An example config for your profession is a good first one.

Issues and discussions are public, so leave out personal data: names, contacts, pay and the companies you applied to.

## License

[Apache 2.0](LICENSE)
