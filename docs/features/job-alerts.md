# Jobs from emails and lists

Some job boards, LinkedIn and Google Jobs among them, don't let programs read their pages. Claude doesn't try. But you can get jobs from them yourself and hand them over: Claude reads your emails or your list, not the site.

**Needs:** an email connector, such as Gmail, for emails. A list needs only your folder
**Without it:** paste the jobs into the chat, or put them in `import/jobs/`

## Emails with jobs

1. On the job board, create a job alert and choose to get it by email. On LinkedIn this is described in [Job alerts](https://www.linkedin.com/help/linkedin/answer/a511279).
2. Connect your email in Claude's connector settings.
3. Tell Claude: `read my LinkedIn job alerts`. It adds a row to `Job boards` in `search-config.md`, with the address the emails come from. You can write the row yourself:

   | Job board | How to search | Sign-in | Replies and applying | Watch for |
   |---|---|---|---|---|
   | Email alerts: LinkedIn | Email from `jobalerts-noreply@linkedin.com` and `jobs-noreply@linkedin.com` | Email connector | Employer's site | No pay, date or description in the email |

4. Say `any new jobs?`. If it works, the row `Email alerts: LinkedIn` in `applications.md` has today's date in `Last checked`.

An email holds only the title, the company and the place. So Claude looks for the same job on the company's own website and checks it there. Jobs it can't find come in a separate list, "needs a look": open them yourself, and paste the text of the ones you like.

**LinkedIn turns off alerts you don't use,** after about three months without opening a job from them. Claude doesn't open the links, so this will happen unless you open one now and then. LinkedIn warns by email, and Claude tells you if it sees the warning, or if no emails have come for two weeks.

## A list you made yourself

Put it in `import/jobs/`: links, a spreadsheet, saved pages, PDFs or screenshots. Or paste it into the chat. `job-search` reads new files on its next run and never changes them.

A full job post is checked as usual. For a link to a site that doesn't let programs in, Claude looks for the job on the company's website, as with emails.

## Your LinkedIn history

If you have applied through LinkedIn before, you can bring that history in once.

1. On LinkedIn, ask for [a copy of your data](https://www.linkedin.com/help/linkedin/answer/50191). Choose only the categories about jobs: the full archive also holds your messages and other people's contacts, and Claude doesn't need them.
2. Put the files in `import/` and say: `import my data`.

Applications get the status `applied`, because the file doesn't say how they ended.

## What Claude can see and change

This is what the [skill](../../skills/job-search/SKILL.md) tells Claude to do. What the connector itself is allowed to do is shown when you connect it.

- **Reads:** only emails from the senders listed in your config, and files in `import/jobs/`. From a LinkedIn archive, only the files about applications and saved jobs.
- **Writes:** suitable jobs in `applications.md`, and every job it looked at in `job-search-seen.md`.
- **Never:** opens links from the emails, replies, deletes, labels or marks messages as read. Links in these emails are tied to your account, so Claude doesn't save or show them in full.

## Limits

- Not every job is on the company's website, above all when a recruiting agency posted it.
- The place in an email can be wrong or incomplete, so Claude goes by the company's page.
