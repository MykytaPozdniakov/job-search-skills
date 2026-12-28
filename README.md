# Job search skills for Claude

Five Claude skills for the whole job search: build your profile, find and score jobs, tailor your CV in Canva, write cover letters, apply and track replies.

They work for any profession. The skills hold no job titles, industries or job boards. All of that is in one file, `search-config.md`, which you change to change the search.

The repository holds only the guide, the skills and examples. Your config, profile, CVs, letters and applications stay on your computer: `.gitignore` leaves them out. The folders `cv/`, `cover-letters/` and `job-posts/` are here only as empty folders.

## Quick start

1. Save the skills in Claude (see [Setup](#setup)).
2. Ask Claude: `build my career file`. It asks about your experience and what you are looking for, and creates `candidate-profile.md` and `search-config.md`.
3. Every day: `check my applications`. It reads replies, updates statuses and finds new jobs.
4. For a job you like: `create a CV for job 7`, then `apply to job 7`.

The number is the ID from `applications.md`. A company name, job title or link works too.

## How the files connect

```
 search-config.md            candidate-profile.md
 what you want, where        who you are
        |                            |
        +-------------+--------------+
                      |
      job-search, create-cv, apply, check-status
                      |
                      v
               applications.md
               jobs and statuses
```

`search-config.md` lists the skills that use it, and each skill says which section it reads:

| Section | Contents | Read by |
|---|---|---|
| 1. Target | Field, roles, level, places, work format | job-search, create-cv |
| 2. Limits | Minimum pay, hours, what not to offer | job-search, apply |
| 3. Job boards | Where to search and where replies arrive | job-search, apply, check-status |
| 4. Search details | Filters and link parameters of a job board | job-search |
| 5. Skip | Job boards not to use | job-search |
| 6. Documents | Language, CV length, base CV, style | create-cv |

Start from the empty [template](search-config.example.md), or look at a filled-in example: [software developer](examples/search-config.software-developer.md) or [nurse](examples/search-config.nurse.md). If you have no job boards yet, `job-search` suggests some for your field and country.

**To search in another field,** change `Target` and `Job boards`. The skills stay the same.

## Order of the skills

```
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
   create-cv             tailored CV and cover letter
        |
        | you review them
        v
     apply               fills in the form, sends after your "yes"
        |
        +--> back to check-status the next day
```

Two shortcuts:
- `check-status` runs `job-search` at the end, so you don't need to start both.
- `apply` runs `create-cv` if the CV or letter is missing. Run `create-cv` yourself when you want to review the documents first.

## The skills

| Skill | Say | Needs | Result |
|---|---|---|---|
| [candidate-profile](skills/candidate-profile/SKILL.md) | "build my career file" | Your answers, old CVs if you have them | The profile and the search config |
| [check-status](skills/check-status/SKILL.md) | "check my applications" | `applications.md`, email | Updated statuses, then new jobs |
| [job-search](skills/job-search/SKILL.md) | "any new jobs?" | The config, the profile, internet access | New rows in `applications.md`, each with a fit score from 1 to 5 |
| [create-cv](skills/create-cv/SKILL.md) | "create a CV for job 7" | The profile, a base CV in Canva | A new CV in Canva, a letter in `cover-letters/`, the job post in `job-posts/` |
| [apply](skills/apply/SKILL.md) | "apply to job 7" | CV and letter, Chrome or a job board connector | Application sent, or a note on what you have to do |

## Connectors

| Connector | Used by | What for | Without it |
|---|---|---|---|
| Email, such as Gmail | check-status, apply | Finding replies, drafting an application by email | Only job board messages are checked |
| Canva | create-cv, apply | Copying and editing the CV, exporting a PDF | No tailored CV. The letter can still be written |
| Claude in Chrome | apply | Filling in forms on employers' sites | You fill in the form yourself |
| A job board, if it has one | job-search, check-status, apply | Searching, reading messages, applying | The job board's website is used, if it opens |

Claude also needs:
- **Access to your job search folder.** The computer has to be on, with the Claude desktop app running. For forms, Chrome has to be open too.
- **Network access to your job boards.** In a cloud session their hosts must be allowed, and `export-download.canva.com` for PDFs.

## Setup

1. Create a folder for your job search and give Claude access to it.
2. Save each skill in Claude: ask Claude to show the file from `skills/` as a skill card, or upload it in Claude's skill settings. Changing a file later doesn't change the saved skill, so save it again.
3. Connect email, Canva and Claude in Chrome in Claude's connector settings, and a job board if it has a connector.
4. Have at least one CV in Canva. `create-cv` copies it and never edits the original.
5. Build the profile and the config: `build my career file`.

## Files

| Path | Contents | Written by | In the repository |
|---|---|---|---|
| `search-config.md` | What to look for and where | candidate-profile, job-search, you | Only the template |
| `candidate-profile.md` | Full experience, private. Never send it to employers | candidate-profile | No |
| `applications.md` | Every application with its status | job-search creates it, the others update it | No |
| `job-search-seen.md` | Every job looked at, so the same one isn't offered twice | job-search | No |
| `job-posts/` | What each vacancy asked for, useful before an interview | create-cv | Empty |
| `cover-letters/` | One letter per job | create-cv | Empty |
| `cv/` | CVs exported as PDF | create-cv, apply | Empty |
| `skills/` | Text of the skills | | Yes |
| `examples/` | Filled-in configs for made-up people | | Yes |

## Statuses

| Status | Meaning | What to do |
|---|---|---|
| `just found` | Nothing done yet | Decide whether it interests you |
| `cv ready` | CV and letter are ready | Review them, then `apply` |
| `need manual input` | Claude couldn't finish | Read `Notes` in that row |
| `applied` | Sent | Wait |
| `pending` | The company confirmed it has the application | Wait |
| `interview` | Call, interview or test task | Answer the company |
| `offer` | Offer received | Decide |
| `rejected`, `withdrawn`, `closed` | Finished | Nothing |

You can edit `applications.md` and `search-config.md` by hand. Keep the headings, column names, statuses and IDs as they are, because the skills rely on them.

## What Claude won't do

- Send an application without your "yes" to that application.
- Invent experience. If a job asks for something the profile doesn't have, Claude tells you.
- Enter passwords, solve captchas or create accounts without asking.
- Apply or collect contacts on LinkedIn, because your account could be restricted. The `Company` column is there so you can search by hand.

## Known limits

- Claude can't always attach a file in Chrome. If it can't, it fills in the rest and you attach the PDF from `cv/`.
- Some replies never reach email, for example calls or LinkedIn messages. Tell Claude and it will update the status.
- Job boards sometimes limit requests. Claude skips that board and says so.

## Daily run

`check my applications` can run on a schedule. Ask Claude to run it every day at a time when your computer is on. A scheduled run never sends applications.

## License

[Apache 2.0](LICENSE)
