# Replies from companies

Claude looks through your email for answers to your applications and updates their statuses. Useful once you have applied to more than a few jobs.

**Needs:** an email connector, such as Gmail
**Without it:** Claude checks messages only on job boards that have a connector. You tell it about the rest, and new jobs are still found

## Set it up

1. Connect your email in Claude's connector settings.
2. In section 3 of `search-config.md`, check that each job board says where replies arrive.
3. With at least one open application in `applications.md`, say: `any replies?`. If it works, `Last status check` in that file changes to today.

## Use it

Say `check my applications`. You get, in this order:

- what needs your answer: interviews, offers, questions, deadlines, with links to the messages
- which statuses changed
- applications with no reply for more than 14 days, with an offer to draft a follow-up: up to three at a time, and not for old applications you imported
- new jobs, because the search runs at the end

It can also [run every day](../setup.md#daily-run). What the statuses mean is in [How it works](../how-it-works.md#statuses).

## What Claude can see and change

This is what the [skill](../../skills/check-status/SKILL.md) tells Claude to do. What the connector itself is allowed to do is shown when you connect it.

- **Reads:** emails it finds by company, contact and job title, and messages on job boards with a connector.
- **Writes:** in `applications.md`, the status, the date and a short note, such as "28 Dec, email: application received". It doesn't copy the text of the email. The search for new jobs then adds its own rows.
- **Never:** replies, deletes, archives, labels or marks messages as read, or opens links from emails.

## Limits

- Claude doesn't know that you applied until you tell it, or until a confirmation arrives by email. Say `I applied to job 7`.
- Some replies never reach email, for example calls or LinkedIn messages. Tell Claude and it will update the status.
- If an email doesn't make clear which job it is about, Claude shows it to you and doesn't change the status.
- No reply is not counted as a rejection. The status stays as it is.
