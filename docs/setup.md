# Setup

Steps 1 to 3 are enough to find jobs and get a CV and a cover letter. They need no email, Canva or other connector. Everything after them is optional.

## 1. Create a folder

Install [the Claude desktop app](https://claude.com/download) if you don't have it: only the app can open a folder on your computer. Then create a folder for your job search and give Claude access to it. Your files stay there. The computer has to be on, with the app running.

Claude also needs access to the internet to open job boards. In a cloud session, their hosts must be allowed in the network settings.

## 2. Install the plugin

1. In the app, open **Plugins**, choose **Add**, then **Add marketplace**. If you don't see **Plugins**, look for **Customize > Plugins**.
2. Paste this address:

   ```
   https://github.com/MykytaPozdniakov/job-search-skills
   ```

3. Install **Job Search** from it, and turn on **Sync automatically** for the marketplace to get new versions.

You don't need a GitHub account. The plugin is saved to your Claude account, so the skills work in chats, Cowork and Claude Code. It contains only text instructions: no programs, and no connectors.

In Claude Code you can type this instead:

```
/plugin install job-search-skills --marketplace MykytaPozdniakov/job-search-skills
```

If you can't install plugins, see [Without the plugin](#without-the-plugin).

## 3. First run

Say: `help me find a job`. Claude takes you through the steps below, one at a time, and next time goes on from where you stopped. You can also do them yourself:

1. **Bring in old files, if you have any.** Put copies of old CVs and notes in `import/` and ask: `import my data`. See [Old files](#old-files).
2. **Build the profile and the config.** Ask: `build my career file`. Claude asks up to nine short questions about what you are looking for, then about what is still missing in your experience, and completes `candidate-profile.md` and `search-config.md`.
3. **Find jobs.** Ask: `any new jobs?`. Suitable ones appear in `applications.md`, each with an ID.
4. **Get a CV and a letter.** Ask: `create a CV for job 7`, with the ID of a job you like.

If you got a list of jobs and a CV as a PDF, the setup works. [How it works](how-it-works.md) explains the files and statuses.

## Old files

Files in `import/` can be in any format Claude can read: PDF, Word, Markdown, text, images. You can also attach a file to the chat, and Claude puts a copy in `import/` for you.

| Put in `import/` | Goes to |
|---|---|
| Old CVs, a LinkedIn profile saved as PDF, certificates, project notes | `candidate-profile.md` |
| [What another AI assistant remembers about your work](features/ai-export.md) | `candidate-profile.md`, and your wishes to `search-config.md` |
| Notes on the roles, pay or places you want | `search-config.md` |
| A list or spreadsheet of jobs you applied to, or [your LinkedIn history](features/job-alerts.md#your-linkedin-history) | `applications.md` |
| `candidate-profile.md`, `search-config.md` or `applications.md` from an earlier version of these skills | The same file, in the current structure |

Claude shows what it is going to add and asks about contradictions, for example two different dates for one job. Your files in `import/` are never changed. Before changing a file that already exists, it saves a copy in `import/backup/`.

You can run it again after adding files: only new facts are added. Don't put passwords, passport scans or bank details there.

## Search config

`build my career file` fills in `search-config.md` with you. To write it by hand, start from the empty [template](../search-config.example.md), or look at a filled-in example: [software developer](../examples/search-config.software-developer.md), [graphic designer](../examples/search-config.graphic-designer.md) or [nurse](../examples/search-config.nurse.md).

**To search in another field,** change `Target` and `Job boards`. The skills stay the same.

### Job boards

If you have no job boards yet, `job-search` suggests some for your field and country. It starts with a [checked list](../skills/job-search/job-boards.md) and searches the web for the rest. If a board has a connector in Claude, connect it: Claude can then search there and read messages from companies. Without one, it uses the board's website, if it opens.

Job boards sometimes limit requests. Claude skips that board and says so.

### Companies you want to join

Name the companies you would like to work for, and Claude checks their careers pages on every search, before the job boards. Tell Claude the names, or write them under `Target companies` in `search-config.md`, one per line. A link to the careers page is optional: Claude finds it.

Claude may also suggest a company when its job didn't fit but the company does. It adds nothing without your yes. To add one yourself, say `follow this company`.

This works best when Claude can use a browser, for example with the Claude in Chrome extension. Without one, the list may be out of date, and Claude says so. Some sites don't let programs in: you get the link and look yourself.

To discover companies, you can search Google Jobs yourself: type a role and `jobs` into Google. It isn't available in every country. Google doesn't allow programs to read it, so give Claude the link to the company's own page.

### LinkedIn and other closed sites

Claude doesn't read them, but it can read the job emails they send you, or a list you made: see [Jobs from emails and lists](features/job-alerts.md).

### Telegram channels

Channels that post jobs work as job boards too. Add a row to `Job boards` named `Telegram: <channel>` with the link `https://t.me/s/<channel>`. In a cloud session, allow the host `t.me`.

Claude reads only the public channels you list, through their web page: no Telegram account, no access to your chats, nothing can be sent. Private channels and groups don't work this way. The [software developer example](../examples/search-config.software-developer.md) lists 12 channels with jobs in Ukraine, abroad and remote.

### CV customs by country

Photo, date of birth, length and consent to data processing differ from country to country. Copy the rows you need from [CV customs by market](../examples/cv-markets.md) into section 6. Every row there has an official source.

## Optional features

- [Jobs from emails and lists](features/job-alerts.md): jobs from LinkedIn and other sites that Claude can't open.
- [Replies from companies](features/company-replies.md): Claude finds answers to your applications in your email.
- [Designed CV](features/designed-cv.md): a version of your CV with a design from Canva.

### Daily run

`check my applications` looks for replies and then for new jobs. It can run on a schedule: ask Claude to run it every day at a time when your computer is on.

## Update to a new version

1. With **Sync automatically** on, new versions arrive by themselves. Otherwise open the marketplace in **Plugins** and choose **Check for updates**.
2. Read [CHANGELOG.md](../CHANGELOG.md). Under "What you need to do", each version says whether your own files need a change.

To hear about new versions by email, choose **Watch > Custom > Releases** on the [GitHub page](https://github.com/MykytaPozdniakov/job-search-skills). You need a GitHub account for that.

## Without the plugin

You can save the skills one by one instead. They work the same, but you have to update them yourself.

1. Download this repository to get the `skills/` folder.
2. Save each skill in Claude: ask Claude to show its file as a skill card, or upload it in Claude's skill settings.
3. After a new version, download it and save the changed skills again. A new file in `skills/` doesn't change a saved skill.

Don't keep both. If you install the plugin later, delete the skills you saved by hand: otherwise Claude has two copies of each and may use the old one.
