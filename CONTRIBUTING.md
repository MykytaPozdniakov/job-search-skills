# Contributing

Thanks for helping. You don't need to be a developer: the skills are plain Markdown, and a clear report of what went wrong is as useful as a fix.

## Keep personal data out

This repository is public, and so are issues, discussions and pull requests. Before you post, remove names, emails, phone numbers, links to your CV, pay and the names of companies you applied to. Use made-up details instead. The same goes for screenshots and copied chat text.

## Where to write

| You want to | Go to |
|---|---|
| Report something that doesn't work | [Bug report](https://github.com/MykytaPozdniakov/job-search-skills/issues/new?template=bug_report.yml) |
| Suggest a new skill or a change | [Feature request](https://github.com/MykytaPozdniakov/job-search-skills/issues/new?template=feature_request.yml) |
| Ask a question or show how you use the skills | [Discussions](https://github.com/MykytaPozdniakov/job-search-skills/discussions) |

Look through the open issues and [ROADMAP.md](ROADMAP.md) first. If yours is already there, add your details to it.

## What helps most

- An example search config for another profession or country, like the ones in [examples/](examples/).
- Job boards for your profession or country in [job-boards.md](skills/job-search/job-boards.md). Open each link yourself and write the date. Leave out boards that cost money to look at, need an account to browse, or ask for free work as a contest. If a site asks AI programs to stay away, for example in its `robots.txt`, put it in the last table.
- A fix for a step that Claude misreads or skips.
- Clearer wording in the guide.
- Reports from a full run: which skills you ran, in what order, and where they stopped.

For a small fix, open a pull request right away. For a new skill, or a change to file names, columns or statuses, open an issue first, because other skills depend on them.

## Making a change

1. Fork the repository and create a branch from `develop`. `main` is the stable version and gets changes only from `develop`, after a full run of the skills.
2. Make one change per pull request.
3. Try it on made-up data: save the changed skill in Claude, or start Claude Code with `claude --plugin-dir .` to load them all.
4. Add a line under "Unreleased" in [CHANGELOG.md](CHANGELOG.md). If people have to do something after updating, say so under "What you need to do".
5. Check that the files still agree with each other. You need Python, nothing else:

   ```
   python tests/check_repo.py
   ```

   It looks at links, step numbers, the two config templates, statuses, skill names, both READMEs and personal files. The same check runs on every pull request.
6. Open a pull request into `develop` and say what you ran and what happened.

`.gitignore` ignores everything that isn't on its list, so that personal files can't be committed by accident. If you add a new file or folder at the top level, add it there too.

## Where things are written

| Place | Answers |
|---|---|
| `README.md` | What this is, whether it suits me, how to start |
| `README.uk.md` | The same in Ukrainian |
| `docs/` | How to set it up, and what is where |
| `skills/*/SKILL.md` | How Claude does it |
| `ROADMAP.md` | What doesn't exist yet |
| `CHANGELOG.md` | What has changed |

- **Write each fact in one place** and link to it from the others.
- **Put an address or a command that people copy in its own code block,** with nothing after it. Inside a sentence, the full stop gets copied too, and the address doesn't work.
- **If you change `README.md`, change `README.uk.md` in the same pull request.** If you don't know Ukrainian, say so in the pull request, and someone else will translate it. Only the README is translated.
- **If the setup of a feature changes, change its page in the same pull request.**
- **Add a page in `docs/features/` together with the feature,** not before. A feature needs one if it needs a new connector, account or access, if its setup takes more than three steps, or if it changes what data Claude sees or where it goes. Use the headings of the pages that are there. Under "What Claude can see and change", write only what the skill says.

## Rules for skills

- **Work for any profession.** Job titles, industries, countries and job boards belong in `search-config.md`, not in a skill. The one exception is `skills/job-search/job-boards.md`, a checked list that helps with the first search. After that, `job-search` uses the person's own config.
- **Keep the shared names.** Section numbers, column names and statuses are used by several skills. If one changes, change it everywhere.
- **Update both copies of the config template:** `search-config.example.md` and the end of `skills/job-search/SKILL.md`.
- **Ask before acting for the person.** A skill never fills in or sends an application, and never creates an account or shares data without a clear "yes".
- **Never invent experience,** and never ask for passwords or codes.
- **Write in plain English,** and explain why a rule exists when it isn't obvious.
- **Use made-up people in examples,** and check that job boards and links open.

You can use Claude or another assistant to prepare a change. Read the result yourself before you send it.

## Releasing

For the maintainer. People install from `main`, so nothing unfinished goes there.

1. Check that everything new is under "Unreleased" in the changelog, and run `claude plugin validate . --strict`.
2. Run the test search on `develop`. It takes a made-up graphic designer through two saved job boards and checks which jobs end up in `applications.md`. It needs Claude Code, signed in, and uses your limits:

   ```
   python tests/run.py graphic-designer --runs 3
   ```

   Every run has to pass. To compare with an older version, add `--ref` and its tag. Compare only results with the same model and the same version of Claude Code.
3. Merge `develop` into `main` with a pull request and a merge commit.

The rest is done by the [Release workflow](.github/workflows/release.yml). It raises the second number of the version, moves "Unreleased" under that number and today's date, sets the number in `.claude-plugin/plugin.json`, publishes a GitHub release with those notes, and brings the change back to `develop`. If "Unreleased" is empty, there is no new version.

A branch is deleted when its pull request is merged, except `main` and `develop`. Keep GitHub's setting **Automatically delete head branches** off: it would delete `develop` after a release.

For another number, such as 0.4.1 for a fix or 1.0.0, set it in `.claude-plugin/plugin.json` on `develop` before the merge.

Don't change `name` in `.claude-plugin/` after a release, because every installation depends on it. The visible name is `displayName`. Don't add a `bin/` folder at the top level: the Claude app refuses to install a plugin that has one.

## License

By contributing, you agree that your work is published under the [Apache 2.0 license](LICENSE).
