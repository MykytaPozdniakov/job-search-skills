# Roadmap

Where the project may go next. This is a list of ideas, not a promise: there are no dates or versions here, and any of them can change or be dropped. What has already been released is in [CHANGELOG.md](CHANGELOG.md).

The project is free and stays free.

Have an idea, or want to work on one of these? [Open a feature request](https://github.com/MykytaPozdniakov/job-search-skills/issues/new?template=feature_request.yml).

## Exploring now

### Interview notes

After an interview, tell Claude how it went while you still remember it. It writes down what was asked, which answers went well or badly, and what you learned about the job. Each interview then makes the next one easier:
- a gap or a good story goes into the profile, after you agree
- the next `interview-prep` sheet for the same company starts from what was already discussed
- something that keeps going badly becomes visible after a few interviews

To decide:
- Where the notes live: next to the `interview-prep` sheet, or in a file of their own.
- How to keep it short, because nobody wants a long form after an interview.
- Past questions are notes about that interview, not a prediction of what the next company will ask.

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
- **A careful definition of "filtered out automatically".** Employers rarely say so, and it may be less common than people think (see [What we know about ATS](#what-we-know-about-ats)). It can only be estimated, for example from a standard rejection that comes within hours, and has to be shown as an estimate.
- **Enough applications.** With ten of them, percentages say very little, so the numbers should be shown next to them.

## Ideas for later

- **Follow-ups.** `check-status` already suggests writing to companies that haven't replied. It could keep track of when to write and when to stop.
- **Learning from the results.** Use the analytics to suggest changes to the search config, for example dropping a job board that never brings replies.
- **Skill gaps.** Collect the requirements that are missing most often in suitable jobs, to show what is worth learning next.
- **Comparing offers.** Put pay, taxes, hours, contract and risks of several offers side by side.
- **Trying the simple CV on real systems.** The PDF is checked by extracting its text. Nobody has yet compared how different applicant tracking systems fill in their fields from it.
- **More example configs** for other professions, and more countries in [CV customs by market](examples/cv-markets.md).

## Not planned

- **Sending applications automatically.** An application goes out in a person's name, so the person sends it.
- **Collecting data from LinkedIn or applying there automatically.** It can get the account restricted.
- **Paid versions or paid extras.**

## What we know about ATS

Notes behind `create-cv` and the ideas above, checked on 2026-12-29.

- **"75% of CVs are rejected by a robot" has no known source.** In [interviews with 25 US recruiters](https://enhancv.com/blog/does-ats-reject-resumes/), 23 said their system doesn't reject CVs by itself for content or format. The sample is small, and the author, Enhancv, sells a CV builder.
- **Questions in the form are what filters people out:** right to work, licences, location, minimum education. `apply` should keep treating those answers as the most important part.
- **Match scores decide little.** In the same interviews, 8% of recruiters made decisions by them. So the skills shouldn't promise an "ATS score".
- **Layout matters for reading, not for a score.** [Greenhouse lists](https://support.greenhouse.io/hc/en-us/articles/200989175-Unsuccessful-resume-parse) columns, tables, graphics, contacts in headers or text boxes, and incomplete job titles among the reasons a CV isn't read correctly.

Projects worth learning from, both under the MIT licence:
- [resumasher](https://github.com/earino/resumasher) extracts the text of every PDF it makes to check it, and has US and EU styles.
- [ResumeSkills](https://github.com/Paramchoudhary/ResumeSkills) has 20 skills, including interviews, pay negotiation and comparing offers. It repeats the 75% claim, so check its ATS advice.
