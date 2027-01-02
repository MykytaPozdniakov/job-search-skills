# How it works

What is in which file, which skill uses it, and what each status means. To get started, see [Setup](setup.md).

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
  job-search, check-job, create-cv, prettify-cv,
      apply, check-status, interview-prep
                      |
                      v
               applications.md
               jobs and statuses
```

`search-config.md` lists the skills that use it, and each skill says which section it reads:

| Section | Contents | Read by |
|---|---|---|
| 1. Target | Field, roles, level, places, work format | job-search, check-job, create-cv |
| 2. Limits | Minimum pay, hours, what not to offer | job-search, check-job, apply, interview-prep |
| 3. Job boards | Where to search and where replies arrive | job-search, apply, check-status |
| 4. Search details | Filters and link parameters of a job board | job-search |
| 5. Skip | Job boards not to use | job-search |
| 6. Documents | Language, CV length, base CV, Canva design, style, CV customs by market | create-cv, prettify-cv, interview-prep (language) |

## Order of the skills

```
  start-job-search       at the beginning, or when you don't know what's next:
        |                it runs the skills below for you
        v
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

Four shortcuts:
- `check-job` works at any point, even before there is a profile: paste a job or a recruiter's message. If you agree, the job goes into `applications.md` like any other.
- `start-job-search` looks at what is ready and runs the next skill. You can also call each skill yourself.
- `check-status` runs `job-search` at the end, so you don't need to start both.
- `apply` runs `create-cv` if the CV or letter is missing. Run `create-cv` yourself when you want to review the documents first.

What to say for each skill is in the [README](../README.md#the-skills). What each one works from:

| Skill | Needs |
|---|---|
| [start-job-search](../skills/start-job-search/SKILL.md) | Nothing |
| [import-data](../skills/import-data/SKILL.md) | Files in `import/` |
| [candidate-profile](../skills/candidate-profile/SKILL.md) | Your answers, old CVs if you have them |
| [job-search](../skills/job-search/SKILL.md) | The config, the profile, internet access |
| [check-job](../skills/check-job/SKILL.md) | A link, the text of a job or a recruiter's message. Better with the config and the profile |
| [check-status](../skills/check-status/SKILL.md) | `applications.md`. Better with [email](features/company-replies.md) |
| [create-cv](../skills/create-cv/SKILL.md) | The profile, the job post |
| [prettify-cv](../skills/prettify-cv/SKILL.md) | The CV from create-cv, a CV design in [Canva](features/designed-cv.md) |
| [apply](../skills/apply/SKILL.md) | The job, the profile, the CV and letter |
| [interview-prep](../skills/interview-prep/SKILL.md) | The job, internet access. Better with the saved post, CV and letter |

## Files

| Path | Contents | Written by | In the repository |
|---|---|---|---|
| `import/` | Your old files to take data from | You. import-data adds copies of files from the chat, and `backup/` | Empty |
| `import/jobs/` | Jobs you collected, for job-search to check | You. Claude adds copies of files from the chat | No |
| `search-config.md` | What to look for and where | import-data, candidate-profile, job-search, you | Only the template |
| `candidate-profile.md` | Full experience, private. Never send it to employers | import-data, candidate-profile | No |
| `applications.md` | Every application with its status | job-search or import-data creates it, the others update it | No |
| `application-history.md` | Every change of status with its date. Lines are only added | create-cv, apply, check-status, interview-prep, import-data | No |
| `job-search-seen.md` | Every job looked at, so the same one isn't offered twice | job-search, check-job | No |
| `job-posts/` | What each vacancy asked for, useful before an interview | create-cv, check-job | Empty |
| `interview-prep/` | One cheat sheet per interview | interview-prep | Empty |
| `cover-letters/` | One letter per job | create-cv | Empty |
| `cv/` | One folder per job: `cv.md` with the text, the simple CV as PDF and Word, the designed PDF | create-cv, prettify-cv | Empty |
| `skills/` | Text of the skills | | Yes |
| `examples/` | Filled-in configs for made-up people, CV customs by market | | Yes |
| `.claude-plugin/` | What Claude needs to install the skills as a plugin | | Yes |
| `docs/` | Setup, features and this page | | Yes |
| `CHANGELOG.md` | What changed in each version | | Yes |
| `ROADMAP.md` | Ideas for what could come next | | Yes |
| `CONTRIBUTING.md`, `.github/` | How to help, forms for issues and pull requests | | Yes |
| `tests/` | Checks for people who change the skills | | Yes |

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

You can edit `applications.md` and `search-config.md` by hand. Keep the headings, column names, statuses and IDs as they are, because the skills rely on them. If you change a status by hand, `check-status` adds it to `application-history.md` on its next run.
