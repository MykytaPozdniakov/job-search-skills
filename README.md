# Job search skills for Claude

[![License: Apache 2.0](https://img.shields.io/badge/license-Apache_2.0-blue.svg)](LICENSE)
[![Pull requests welcome](https://img.shields.io/badge/pull_requests-welcome-brightgreen.svg)](CONTRIBUTING.md)

Eight Claude skills for the whole job search: build your profile, find and score jobs, tailor your CV, give it a design in Canva, write cover letters, prepare applications, track replies and get ready for interviews.

They work for any profession. The skills hold no job titles, industries or job boards. All of that is in one file, `search-config.md`, which you change to change the search.

The repository holds only the guide, the skills and examples. Your config, profile, CVs, letters and applications stay on your computer: `.gitignore` leaves them out. The folders `import/`, `cv/`, `cover-letters/`, `job-posts/` and `interview-prep/` are here only as empty folders.

## Quick start

1. Save the skills in Claude (see [Setup](#setup)).
2. Have old CVs or notes? Put them in `import/` and ask: `import my data`. See [Import what you already have](#import-what-you-already-have).
3. Ask Claude: `build my career file`. It asks about whatever is still missing in your experience and what you are looking for, and completes `candidate-profile.md` and `search-config.md`.
4. Every day: `check my applications`. It reads replies, updates statuses and finds new jobs.
5. For a job you like: `create a CV for job 7`, then `apply to job 7`. You get the CV, the letter, the link and answers to copy. You send the application yourself, then say `I applied to job 7`.
6. Writing to a recruiter directly? Say `make the CV for job 7 look nice` for a designed version.
7. Invited to an interview? Ask: `prepare me for the interview for job 7`.

The number is the ID from `applications.md`. A company name, job title or link works too.

## Import what you already have

`import/` is for files you already have. Put copies there, in any format Claude can read (PDF, Word, Markdown, text, images), then ask: `import my data`.

| Put in `import/` | Goes to |
|---|---|
| Old CVs, a LinkedIn profile saved as PDF, certificates, project notes | `candidate-profile.md` |
| Notes on the roles, pay or places you want | `search-config.md` |
| A list or spreadsheet of jobs you applied to | `applications.md` |
| `candidate-profile.md`, `search-config.md` or `applications.md` from an earlier version of these skills | The same file, in the current structure |

Claude shows what it is going to add and asks about contradictions, for example two different dates for one job. Your files in `import/` are never changed. Before changing a file that already exists, it saves a copy in `import/backup/`.

You can run it again after adding files: only new facts are added. Don't put passwords, passport scans or bank details there.

## How the files connect

```
        import/  old CVs, notes, earlier versions
                      |
                 import-data
                      |
        +-------------+--------------+
        v                            v
 search-config.md            candidate-profile.md
 what you want, where        who you are
        |                            |
        +-------------+--------------+
                      |
  job-search, create-cv, prettify-cv, apply,
         check-status, interview-prep
                      |
                      v
               applications.md
               jobs and statuses
```

`search-config.md` lists the skills that use it, and each skill says which section it reads:

| Section | Contents | Read by |
|---|---|---|
| 1. Target | Field, roles, level, places, work format | job-search, create-cv |
| 2. Limits | Minimum pay, hours, what not to offer | job-search, apply, interview-prep |
| 3. Job boards | Where to search and where replies arrive | job-search, apply, check-status |
| 4. Search details | Filters and link parameters of a job board | job-search |
| 5. Skip | Job boards not to use | job-search |
| 6. Documents | Language, CV length, base CV, Canva design, style, CV customs by market | create-cv, prettify-cv, interview-prep (language) |

Start from the empty [template](search-config.example.md), or look at a filled-in example: [software developer](examples/search-config.software-developer.md) or [nurse](examples/search-config.nurse.md). If you have no job boards yet, `job-search` suggests some for your field and country.

**CV customs** differ from country to country: photo, date of birth, length, consent to data processing. Copy the rows you need from [CV customs by market](examples/cv-markets.md) into section 6. Every row there has an official source.

**Telegram channels** that post jobs work as job boards too. Add a row to `Job boards` named `Telegram: <channel>` with the link `https://t.me/s/<channel>`. Claude reads only the public channels you list, through their web page: no Telegram account, no access to your chats, nothing can be sent. Private channels and groups don't work this way. The [software developer example](examples/search-config.software-developer.md) lists 12 channels with jobs in Ukraine, abroad and remote.

**To search in another field,** change `Target` and `Job boards`. The skills stay the same.

## Order of the skills

```
  import-data            optional: when you have old files
        |
        v
candidate-profile        once, then when something changes
        |
        v
  check-status           daily: replies and statuses
        |
        | starts by itself
        v
   job-search            new jobs go into applications.md
        |
        | you choose a job
        v
   create-cv             simple CV for forms, and a cover letter
        |
        +--> prettify-cv         optional: a designed CV to send to a person
        |
        | you review them
        v
     apply               gives you the full set, you send it
        |
        +--> back to check-status the next day
                      |
                      | a company invites you
                      v
               interview-prep     facts about the company, questions to ask
```

Two shortcuts:
- `check-status` runs `job-search` at the end, so you don't need to start both.
- `apply` runs `create-cv` if the CV or letter is missing. Run `create-cv` yourself when you want to review the documents first.

## The skills

| Skill | Say | Needs | Result |
|---|---|---|---|
| [import-data](skills/import-data/SKILL.md) | "import my data" | Files in `import/` | Their facts in the profile, the config and `applications.md` |
| [candidate-profile](skills/candidate-profile/SKILL.md) | "build my career file" | Your answers, old CVs if you have them | The profile and the search config |
| [check-status](skills/check-status/SKILL.md) | "check my applications" | `applications.md`, email | Updated statuses, then new jobs |
| [job-search](skills/job-search/SKILL.md) | "any new jobs?" | The config, the profile, internet access | New rows in `applications.md`, each with a fit score from 1 to 5 |
| [create-cv](skills/create-cv/SKILL.md) | "create a CV for job 7" | The profile, the job post | A simple one-column CV as PDF and Word in `cv/`, a letter in `cover-letters/`, the job post in `job-posts/` |
| [prettify-cv](skills/prettify-cv/SKILL.md) | "make the CV for job 7 look nice" | The CV from create-cv, a CV design in Canva | The same CV with a design, in Canva and as a PDF |
| [apply](skills/apply/SKILL.md) | "apply to job 7" | The job, the profile, CV and letter | The right CV for where it goes, letter, link and answers to copy. After you apply, the status `applied` |
| [interview-prep](skills/interview-prep/SKILL.md) | "prepare me for the interview for job 7" | The job, internet access. Better with the saved post, CV and letter | A one-page cheat sheet in `interview-prep/`: the company, its size and offices, what you sent, questions to ask |

## Connectors

| Connector | Used by | What for | Without it |
|---|---|---|---|
| Email, such as Gmail | check-status | Finding replies | Only job board messages are checked |
| Canva, optional | prettify-cv | Copying and editing a CV design, exporting a PDF | No designed version. The simple CV still works |
| A job board, if it has one | job-search, check-status | Searching, reading messages | The job board's website is used, if it opens |

Claude also needs:
- **Access to your job search folder.** The computer has to be on, with the Claude desktop app running.
- **Network access to your job boards.** In a cloud session their hosts must be allowed, `t.me` for Telegram channels, and `export-download.canva.com` for PDFs from Canva.

## Setup

1. Create a folder for your job search and give Claude access to it.
2. Save each skill in Claude: ask Claude to show the file from `skills/` as a skill card, or upload it in Claude's skill settings. Changing a file later doesn't change the saved skill, so save it again.
3. Connect email in Claude's connector settings, and a job board if it has a connector.
4. Optional, for designed CVs: connect Canva and have at least one CV there. `prettify-cv` copies it and never edits the original.
5. Put old CVs and notes in `import/`, if you have any, and ask: `import my data`.
6. Build the rest of the profile and the config: `build my career file`.

## Files

| Path | Contents | Written by | In the repository |
|---|---|---|---|
| `import/` | Your old files to take data from | You. import-data adds only `backup/` | Empty |
| `search-config.md` | What to look for and where | import-data, candidate-profile, job-search, you | Only the template |
| `candidate-profile.md` | Full experience, private. Never send it to employers | import-data, candidate-profile | No |
| `applications.md` | Every application with its status | job-search or import-data creates it, the others update it | No |
| `job-search-seen.md` | Every job looked at, so the same one isn't offered twice | job-search | No |
| `job-posts/` | What each vacancy asked for, useful before an interview | create-cv | Empty |
| `interview-prep/` | One cheat sheet per interview | interview-prep | Empty |
| `cover-letters/` | One letter per job | create-cv | Empty |
| `cv/` | One folder per job: `cv.md` with the text, the simple CV as PDF and Word, the designed PDF | create-cv, prettify-cv | Empty |
| `skills/` | Text of the skills | | Yes |
| `examples/` | Filled-in configs for made-up people, CV customs by market | | Yes |
| `CHANGELOG.md` | What changed in each version | | Yes |
| `CONTRIBUTING.md`, `.github/` | How to help, forms for issues and pull requests | | Yes |

## Statuses

| Status | Meaning | What to do |
|---|---|---|
| `just found` | Nothing done yet | Decide whether it interests you |
| `cv ready` | CV and letter are ready | Review them, then `apply` |
| `need manual input` | Claude couldn't finish the documents | Read `Notes` in that row |
| `applied` | Sent | Wait |
| `pending` | The company confirmed it has the application | Wait |
| `interview` | Call, interview or test task | Answer the company, then `interview-prep` |
| `offer` | Offer received | Decide |
| `rejected`, `withdrawn`, `closed` | Finished | Nothing |

You can edit `applications.md` and `search-config.md` by hand. Keep the headings, column names, statuses and IDs as they are, because the skills rely on them.

## Two versions of a CV

| Version | Made by | Use it for |
|---|---|---|
| Simple: one column, no graphics | create-cv | Application forms, job boards, addresses such as jobs@ |
| Designed, in Canva | prettify-cv | Writing to a named person, showing it at an interview |

Software that reads CVs can mix up columns and miss contacts in graphics, so the simple one is the default. Both have the same facts, because both are made from `cv.md`. To correct something, ask Claude to change it there, and it makes the files again.

## What Claude won't do

- Fill in or send an application, or message an employer. Claude prepares everything, you check it and send it.
- Invent experience. If a job asks for something the profile doesn't have, Claude tells you.
- Enter passwords, solve captchas or create accounts without asking.
- Collect contacts or data on LinkedIn, because your account could be restricted. The `Company` column is there so you can search by hand.

## Known limits

- Claude doesn't know that you applied until you tell it, or until a confirmation arrives by email.
- Some replies never reach email, for example calls or LinkedIn messages. Tell Claude and it will update the status.
- Job boards sometimes limit requests. Claude skips that board and says so.

## Daily run

`check my applications` can run on a schedule. Ask Claude to run it every day at a time when your computer is on.

## Versions

`main` is the stable version. New work goes into `develop` and is merged into `main` after a full run of the skills. [CHANGELOG.md](CHANGELOG.md) says what changed in each version and whether you need to do anything. [ROADMAP.md](ROADMAP.md) lists ideas for what could come next.

After an update, save the changed skills in Claude again: a new file in `skills/` doesn't change a saved skill.

## Another use: test your ATS

Recruiting teams can use the same skills to check their own applicant tracking system (ATS), the software that receives, filters and ranks applications.

The idea is to send in a CV that should pass. Take an employee who already does this job, or a closely related one, and apply with a CV built from their real experience. If it never reaches a recruiter, the problem is likely in the ATS setup, not in the candidate.

1. Choose an open vacancy and an employee who clearly meets its requirements. Get their consent, and agree on the test with whoever runs the ATS.
2. Create a separate folder for the test. Put the employee's CV and project notes in `import/` and ask: `import my data`, then `build my career file`.
3. Ask: `create a CV for <link to the vacancy>`. The CV is tailored to the vacancy and uses only facts from the profile.
4. Submit it the way an outside candidate would, through the public application form, with an email address the ATS doesn't know yet.
5. Check what the recruiting team sees.

| What happened | What to check |
|---|---|
| The CV reached a recruiter | This path works. Repeat with another vacancy or CV layout |
| It was rejected automatically | Screening questions, required keywords, location and experience filters |
| It arrived but ranked low | Ranking criteria, and whether the vacancy describes the real job |
| Fields are empty or wrong | How the ATS reads the file: columns, tables, fonts, PDF or Word |
| It isn't there at all | The form, integrations, duplicate detection, spam filters |

To narrow down the cause, send the employee's original CV as well. If only the tailored one gets through, the filters may depend too much on exact wording, and good candidates could be lost the same way.

To test how the ATS reads layouts, send the simple and the designed version of the same CV and compare the fields it fills in. The text is the same, so a difference comes from the layout.

One test shows that something is wrong, not how often it happens, so try several vacancies before changing the setup. Test only your own company's ATS, and delete the test applications and the employee's data afterwards.

## Contributing

Bug reports, ideas and pull requests are welcome, and you don't need to write code: the skills are plain Markdown.

- **Something doesn't work, or you have an idea:** [open an issue](https://github.com/MykytaPozdniakov/job-search-skills/issues/new/choose).
- **You have a question or want to show your setup:** [start a discussion](https://github.com/MykytaPozdniakov/job-search-skills/discussions).
- **You want to change something:** read [CONTRIBUTING.md](CONTRIBUTING.md), then open a pull request into `develop`. An example config for your profession is a good first one.

Issues and discussions are public, so leave out personal data: names, contacts, pay and the companies you applied to.

## License

[Apache 2.0](LICENSE)
