# Roadmap

Where the project may go next. This is a list of ideas, not a promise: there are no dates or versions here, and any of them can change or be dropped. What has already been released is in [CHANGELOG.md](CHANGELOG.md).

The project is free and stays free.

Have an idea, or want to work on one of these? [Open a feature request](https://github.com/MykytaPozdniakov/job-search-skills/issues/new?template=feature_request.yml).

## Exploring now

### Applications in Google Sheets

Keep the applications list in a Google Sheet instead of `applications.md`, so it can be sorted, filtered and opened from a phone.

To decide:
- Does the sheet replace the file, or is it a copy of it? Two places that can both be edited will drift apart, so one has to be the main one.
- The Markdown file should keep working for people who don't use Google.
- The sheet holds personal data, so it stays private to its owner.

### Search analytics

Show what happens to applications over a month or any other period:
- how many were sent, and through which job boards
- how many got a reply from a recruiter, and how long it took
- how many got no reply at all
- how many were rejected, and how many of those were probably filtered out automatically
- how many reached an interview or an offer
- what works better: which job boards, roles, fit scores and CV versions get replies

What it needs first:
- **A history of statuses.** The list now keeps only the latest status and its date. If a job goes from `applied` to `interview` to `rejected`, the steps in between are lost, and so is the time between them.
- **A careful definition of "filtered out automatically".** Employers rarely say so. It can only be estimated, for example from a standard rejection that comes within hours, and has to be shown as an estimate.
- **Enough applications.** With ten of them, percentages say very little, so the numbers should be shown next to them.

## Ideas for later

- **Interview preparation.** A skill that takes the saved job post, the CV that was sent and the profile, and prepares likely questions, matching stories and questions to ask the employer.
- **Interview notes.** Write down what was asked and what went badly, and use it to improve the profile and the next preparation.
- **Follow-ups.** `check-status` already suggests writing to companies that haven't replied. It could keep track of when to write and when to stop.
- **Learning from the results.** Use the analytics to suggest changes to the search config, for example dropping a job board that never brings replies.
- **Skill gaps.** Collect the requirements that are missing most often in suitable jobs, to show what is worth learning next.
- **Comparing offers.** Put pay, taxes, hours, contract and risks of several offers side by side.
- **More example configs** for other professions and countries.

## Not planned

- **Sending applications automatically.** An application goes out in a person's name, so the person sends it.
- **Collecting data from LinkedIn or applying there automatically.** It can get the account restricted.
- **Paid versions or paid extras.**
