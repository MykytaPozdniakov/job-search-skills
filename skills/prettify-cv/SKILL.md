---
name: prettify-cv
description: Make a designed version of a CV in Canva, for sending to a person rather than through an application form. Uses the text that create-cv has already written. Use for "make the CV for job 7 look nice", "prettify my CV", "designed CV for this recruiter".
---

# Make a designed CV

Input: one job, given as an ID from `applications.md`, a link, or a company or job title.

Result: a designed CV in Canva and as a PDF, with the same facts as the simple one. The simple CV stays the one for application forms, because software often mixes up columns.

**This skill changes how the CV looks, not what it says.**

## Step 1. Check what you need

- **The text.** `cv/<ID>-<company>-<position>/cv.md` in the root folder. If it doesn't exist, run `create-cv` first. Don't take the text from an old design.
- **Canva connector,** with tools to copy, read, edit and export a design. If it isn't connected, offer to connect it and wait. The simple CV is ready without it.
- **The base design.** Take it from `Canva design for each kind of role` in `search-config.md`, section 6. If that row is missing, use `Base CV for each kind of role` when it links to Canva, then `CV files` in the profile. If it still isn't clear, search Canva for the person's CVs, show the matches and ask once. If there is none, offer to create a simple design. If all designs are for other jobs, use the newest one: only its look matters.

## Step 2. Fill a copy

Copy the base and check that you have the new design's ID before editing. Never edit the base: other applications rely on it.

1. Open the copy and follow the editing guide Canva returns.
2. Set the title to `CV <Name> - <Company> - <Position>`.
3. Replace all text with the text from `cv.md`, in place, so that fonts, colors and layout stay. Text left over from the base is the most common mistake: look for old summaries, skills and dates.
4. Sections may move, for example skills to a side column. You may leave out a weaker bullet or shorten a line to fit. Don't add facts, and don't change numbers, titles, employers or dates. Keep the lines the market needs, such as consent to data processing, and the same limit on pages.
5. Keep the text as text. Don't turn it into an image, and don't use wide letter spacing or skill bars with made-up levels.
6. Photo: find the market, the employer's country, in `CV customs by market` in `search-config.md`, section 6. If the row says to leave the photo out, remove the one in the base. If a photo is usual there or a choice, ask the person. If there is no row, or it says "not stated", leave the photo out unless the person wants it. Never generate a photo or change the person's face.
7. If there are fewer jobs or less text than in the base, remove the blocks that aren't used, with their dots and lines, and close the gaps. If a date or a heading wraps to a second line, make its field wider.
8. After each change, look at the page image and the layout warnings. Fix overlaps, cut-off text and text running off the page. A warning the base already had, such as text on its own coloured panel, can stay.

If the text itself should change, change `cv.md`, make the simple files again as `create-cv` describes, and then update the design.

## Step 3. Save and check

Save the copy. The person's request covers this. Export a PDF to the folder with `cv.md` as `CV <Name> - <Position> - designed.pdf`. If it can't be downloaded here, give the export link.

Read the saved design again and compare it with `cv.md`: every name, number, date, title and employer has to match. List what was left out.

Extract the text from the PDF and check that the name, phone and email come out. The order may be mixed: that is why this file is for people.

## Step 4. Update `applications.md` and show the result

Read the file again right before writing. In the row for this job, add the Canva link and the PDF to `Documents`, both labelled `CV designed`, and keep the links that are there. Don't change the status or `Updated`, which is the date of the last status change.

Give the person the link, the PDF, what was left out, and one line: use this one when writing to a person, and the simple one for forms.
