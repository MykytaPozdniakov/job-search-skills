# Changelog

What changed in each version. New work is listed under "Unreleased" while it is in `develop`, and gets a version number and a date when it is merged into `main`.

Version numbers: the first number changes when your files need updating, the second when a skill or feature is added, the third for fixes. Until 1.0.0, any version may need changes to your files. If one does, it says so under "What you need to do".

## Unreleased

### Added
- Experience from another AI assistant: if ChatGPT, Gemini or Claude remembers your chats about work, copy [our prompt](docs/features/ai-export.md) into it and give the answer to `import-data`. Claude treats it as a list of leads, asks you to confirm the facts, and leaves out anything about health, family or character.

### Changed
- `apply` doesn't use facts from your profile marked `[assumed]` until you confirm them. `create-cv` already worked this way.

### What you need to do
- Nothing, if you use the plugin. If you save the skills one by one, save `import-data`, `start-job-search`, `candidate-profile` and `apply` again.

## 0.5.0 - 2026-12-31

### Added
- Jobs from company websites: `job-search` checks the careers pages of your `Target companies` on every search, before the job boards. Name the companies, with or without a link. A list separated by commas still works.
- Companies to follow: when a job doesn't fit or is closed but the company suits you, Claude offers to watch its careers page. It adds nothing without your yes. You can also say `follow this company`.
- `create-cv` takes a second look at the CV and the letter before showing them: claims stronger than your profile, main requirements that got lost, empty lines. It also makes sure that sentences from the job post aren't copied into them.
- Jobs from emails and lists: `job-search` can read the job alerts you get by email, for example from LinkedIn, and jobs you put in `import/jobs/`. It looks for each job on the company's own website and doesn't open links from the emails. Set it up by [the guide](docs/features/job-alerts.md).
- Job boards to start with: a checked list for design, IT, medicine, Ukraine, Slovakia and remote work. `job-search` suggests from it when you have no boards yet, and looks closely at any other site before suggesting it.
- An example config for a graphic designer.
- `import-data` can take your past applications from a copy of your LinkedIn data.

### Changed
- `job-search` also searches in the language of the country and by the board's own list of roles. Before showing jobs, it checks them once more, and shows three good ones rather than five with weak ones among them.
- Before the first search, Claude asks up to nine short questions with ready answers: the kind of job, place, pay, languages, hours, moving, and what never to offer. It doesn't ask what your CV already says, and you can skip the second half.
- Files you attach to a chat are saved in `import/`, so the next chat has them too. Scans of passports and similar papers are not saved.
- `check-status` suggests follow-ups for up to three applications at a time, and none for applications you imported from old files.

### What you need to do
- Nothing, if you use the plugin. If you save the skills one by one, save all of them again, except `apply`, `interview-prep` and `prettify-cv`. `job-search` now has a second file, `job-boards.md`: upload the whole folder. Without that file, it finds job boards on the web.

## 0.4.0 - 2026-12-29

### Added
- `check-job`: a new skill that says whether one job is worth applying to, and why. Paste a link, the text or a recruiter's message. It works before you set anything up, points out signs of fraud, and drafts a reply to a recruiter for you to send.
- `application-history.md`: every change of status with its date, so that you can see later how long companies took to answer. You don't need to do anything: the file appears by itself. If you change a status by hand, `check-status` adds the change on its next run.

### Fixed
- `create-cv` and `prettify-cv` no longer change the date in `Updated` when the status stays the same.

### What you need to do
- Nothing, if you use the plugin. If you save the skills one by one, save `check-job`, and save the other skills again, except `candidate-profile`.

## 0.3.0 - 2026-12-29

### Added
- `start-job-search`: a new skill for the first run. Say `help me find a job`, and Claude leads you to the first list of jobs, or to the next step if you have already started.
- The skills can be installed as a plugin, from one link and without saving them one by one. New versions can arrive by themselves.
- Each version is published as a GitHub release with its notes, so you can follow new versions.
- `interview-prep`: a new skill that makes a one-page cheat sheet before an interview: the company, its size and offices, what you sent, and questions to ask. Sheets are saved in the new folder `interview-prep/`.
- `prettify-cv`: a new skill that makes a designed version of a CV in Canva, for sending to a person.
- `create-cv` checks the finished PDF: it extracts the text and compares it with the CV.
- CV customs by market: an optional table in section 6 of `search-config.md` for photo, date of birth, length and consent. `create-cv` and `prettify-cv` follow it. Rows for six countries, each with an official source, are in `examples/cv-markets.md`.
- `ROADMAP.md`: ideas for what could come next, starting with Google Sheets and search analytics.

### Changed
- `job-search` rules out jobs that accept applications only from countries where you aren't.
- The guide is split up: the README is short, and setup, files, statuses and optional features have their own pages in `docs/`.
- `create-cv` makes a simple one-column CV as PDF and Word and doesn't need Canva any more. Each job gets its own folder in `cv/`, with the text in `cv.md`.
- `apply` chooses the CV by where it goes: the simple one for forms, the designed one for a named person. It records which was sent.
- `check-status` offers `interview-prep` when a company invites you.
- `create-cv` writes achievements as what you did, what changed and how. It uses a number only if it is in your profile or you give it.

### What you need to do
- Install the plugin, as [Setup](docs/setup.md#2-install-the-plugin) describes, and then delete the skills you saved by hand. Otherwise Claude has two copies of each and may use the old one. Your files stay as they are.
- If you don't want the plugin, save `start-job-search`, `interview-prep` and `prettify-cv` in Claude, and save `check-status`, `job-search`, `create-cv` and `apply` again.
- If you use a design in Canva, add the row `Canva design for each kind of role` to section 6 of `search-config.md` and move the link there. Until you do, `prettify-cv` takes the link from `Base CV for each kind of role`.
- Optional: add the table `CV customs by market` to section 6 of `search-config.md` and copy the rows for the countries where you apply.
- Older applications with only a Canva link keep working.

## 0.2.0 - 2026-12-29

### Added
- `import-data` skill: takes facts from old CVs, notes and files from earlier versions, and puts them in the profile, the search config and the applications list. It shows a plan first and never changes the old files.
- `import/` folder for those files. Its contents stay on your computer.
- `job-search` reads public Telegram channels listed in the search config. It needs no Telegram account.
- A list of 12 Telegram channels with jobs in Ukraine, abroad and remote in the software developer example.
- README section on using the skills to test an applicant tracking system (ATS).
- Contribution guide, and forms for bug reports, feature requests and pull requests.
- This changelog.

### Changed
- `apply` no longer fills in forms or sends applications. It gives you the CV, the letter, the link and answers to copy, and records the application after you say you sent it. Claude in Chrome isn't needed any more.
- `job-search` no longer rejects a job because of one or two requirements that can be learned on the job. It rules out only what is core or fixed, and names the gaps. The number of gaps is set in the search config.
- `job-search` reads the whole list on a job board, not only the first page, and checks rejected jobs again when you change what you are looking for.
- `import-data` points out other notes that repeat a fact that has changed.
- `candidate-profile` runs `import-data` first when there are old files to read.
- The search config lists `import-data` among the skills that use it.

### What you need to do
- Save the new `import-data` skill in Claude, and save `candidate-profile`, `job-search`, `create-cv` and `apply` again.
- Optional: add the row `Gaps that are fine` to section 1 of `search-config.md`. Without it, 2 gaps are allowed.
- Optional: add Telegram channels to `Job boards` in `search-config.md`.
- Optional: put old CVs and notes in `import/` and ask `import my data`.

## 0.1.0 - 2026-12-28

First version.

### Added
- Five skills: `candidate-profile`, `job-search`, `create-cv`, `check-status` and `apply`.
- `search-config.md`: one file for roles, limits and job boards, so the skills work for any profession. There is an empty template and two examples, for a software developer and a nurse.
- README with setup, connectors, files and statuses.
- `.gitignore` that keeps personal files out of the repository.
