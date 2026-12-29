# Designed CV

The text of your CV in a design from your Canva account, for sending to a person. Useful if you write to recruiters directly or bring a CV to an interview.

**Needs:** a Canva connector, and at least one CV in your Canva account
**Without it:** you still have the simple CV, as PDF and Word

## Which version to use

| Version | Made by | Use it for |
|---|---|---|
| Simple: one column, no graphics | create-cv | Application forms, job boards, addresses such as jobs@ |
| Designed, in Canva | prettify-cv | Writing to a named person, showing it at an interview |

Software that reads CVs can mix up columns and miss contacts in graphics, so the simple one is the default. `apply` picks the version by where the application goes.

## Set it up

1. Connect Canva in Claude's connector settings.
2. In section 6 of `search-config.md`, put the link to your CV design in the row `Canva design for each kind of role`. Without that row, Claude tries your base CV, then searches Canva and asks which one to use. If you have none, it offers to make a simple design.
3. In a cloud session, allow the host `export-download.canva.com`, so that the PDF can be downloaded.
4. Say: `make the CV for job 7 look nice`. If it works, a file ending in `- designed.pdf` appears next to the simple CV.

## Use it

Say `make the CV for job 7 look nice`. If there is no simple CV for the job yet, Claude makes it first. You get a link to the design in Canva, the PDF, and a list of anything left out to make the text fit.

Both versions have the same facts, because both are made from `cv.md`. To correct something, ask Claude to change it there and make the files again, the designed one too.

## What Claude can see and change

This is what the [skill](../../skills/prettify-cv/SKILL.md) tells Claude to do. What the connector itself is allowed to do is shown when you connect it.

- **Reads:** `cv.md` for the job, your search config, and the design it starts from. If the config names no design, it searches Canva for your CVs.
- **Writes:** a new copy of the design in your Canva account with your CV text in it, the PDF in the job's folder in `cv/`, and links in `applications.md`.
- **Never:** edits the original design, adds facts, or changes numbers, job titles, employers or dates.

## Limits

- The text of a designed PDF may come out in a mixed order when software reads it. Use the simple one for forms.
- A design has less room, so a weaker point may be shortened or left out. Claude tells you which.
- A photo stays only if you want it, and is removed if the customs of the employer's country say to leave it out. See [CV customs by country](../setup.md#cv-customs-by-country).
- Each job gets its own copy in Canva, so they add up over time.
