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
- **A careful definition of "filtered out automatically".** Employers rarely say so, and it may be less common than people think (see [What we know about ATS](#what-we-know-about-ats)). It can only be estimated, for example from a standard rejection that comes within hours, and has to be shown as an estimate.
- **Enough applications.** With ten of them, percentages say very little, so the numbers should be shown next to them.

### CVs that software can read

`create-cv` checks how the CV looks. It should also check what an applicant tracking system (ATS) gets out of the finished PDF:
- Extract the text and compare it with the CV: name and contacts, order of sections, and each job title next to its own company, dates and bullets.
- Extract it in more than one way, because programs read the same file differently. In our first try, a two-column CV came out in order with one method. With another, the contacts came before the name and two jobs were mixed together.
- Warn about what parsers have trouble with: columns, tables, graphics, contacts in the page header or a text box, shortened job titles such as "Sr.", links with no visible address.
- Offer a simple one-column version for application forms, and keep the designed one for sending to people.

Not planned: a separate CV for each ATS. A simple layout solves the main problems, and applicants often can't tell which system a company uses.

### CVs for different countries

Customs differ: photo, date of birth, length, consent to data processing. The idea is a `Market` field in the search config, with the rules for each country in a separate file.

- If the job post says something else, the post wins.
- Every rule needs an official source, such as a national employment service, and the date it was checked. Blogs disagree with them. For example, blogs often call a photo optional in Germany, while the [German employment agency](https://www.arbeitsagentur.de/vor-ort/zav/working-and-living-in-germany/iss-en/issue-01-2026/application-cv) says it isn't mandatory but most employers still expect one. It also lists the date of birth, and two pages at most.
- To check first: the US, the UK, Germany, the Netherlands, Poland and Ukraine.

### Results with numbers

Write achievements as "did X, measured by Y, by doing Z", but only when the number is in the profile. If it isn't, `create-cv` asks or leaves it out. It never makes one up.

## Ideas for later

- **Interview notes.** Write down what was asked and what went badly, and use it to improve the profile and the next `interview-prep` sheet.
- **Follow-ups.** `check-status` already suggests writing to companies that haven't replied. It could keep track of when to write and when to stop.
- **Learning from the results.** Use the analytics to suggest changes to the search config, for example dropping a job board that never brings replies.
- **Skill gaps.** Collect the requirements that are missing most often in suitable jobs, to show what is worth learning next.
- **Comparing offers.** Put pay, taxes, hours, contract and risks of several offers side by side.
- **More example configs** for other professions and countries.

## Not planned

- **Sending applications automatically.** An application goes out in a person's name, so the person sends it.
- **Collecting data from LinkedIn or applying there automatically.** It can get the account restricted.
- **Paid versions or paid extras.**

## What we know about ATS

Notes behind the ideas above, checked on 2026-12-29.

- **"75% of CVs are rejected by a robot" has no known source.** In [interviews with 25 US recruiters](https://enhancv.com/blog/does-ats-reject-resumes/), 23 said their system doesn't reject CVs by itself for content or format. The sample is small, and the author, Enhancv, sells a CV builder.
- **Questions in the form are what filters people out:** right to work, licences, location, minimum education. `apply` should keep treating those answers as the most important part.
- **Match scores decide little.** In the same interviews, 8% of recruiters made decisions by them. So the skills shouldn't promise an "ATS score".
- **Layout matters for reading, not for a score.** [Greenhouse lists](https://support.greenhouse.io/hc/en-us/articles/200989175-Unsuccessful-resume-parse) columns, tables, graphics, contacts in headers or text boxes, and incomplete job titles among the reasons a CV isn't read correctly.

Projects worth learning from, both under the MIT licence:
- [resumasher](https://github.com/earino/resumasher) extracts the text of every PDF it makes to check it, and has US and EU styles.
- [ResumeSkills](https://github.com/Paramchoudhary/ResumeSkills) has 20 skills, including interviews, pay negotiation and comparing offers. It repeats the 75% claim, so check its ATS advice.
