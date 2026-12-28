# Search config: remote backend developer, living in Poland

What to look for and where. Change this file to change the search: the skills hold no job titles, industries or job boards of their own.

Example with a made-up person. Job boards change, so check them before use.

**Used by**

| Skill | Takes from here |
|---|---|
| [import-data](../skills/import-data/SKILL.md) | Fills it in from old files |
| [candidate-profile](../skills/candidate-profile/SKILL.md) | Creates this file and updates it when preferences change |
| [job-search](../skills/job-search/SKILL.md) | Everything |
| [create-cv](../skills/create-cv/SKILL.md) | 1. Target, 6. Documents |
| [apply](../skills/apply/SKILL.md) | 2. Limits, 3. Job boards |
| [check-status](../skills/check-status/SKILL.md) | 3. Job boards: where replies can arrive |

**Related files:** `candidate-profile.md` (who the person is), `applications.md` (jobs found and their status)

## 1. Target

| Item | Value |
|---|---|
| Field | Software development |
| Roles, most wanted first | Backend Developer, Software Engineer |
| Other names for these roles | Software Developer, .NET Developer, C# Engineer |
| Level | Senior |
| Key skills or qualifications to search by | .NET, C#, SQL |
| Employment: permanent, contract, full-time, part-time | Full-time, permanent or contract |
| Work format: on-site, hybrid, remote | Remote |
| Where the job can be: cities, countries, regions | Any country that hires from Poland |
| Nice to have | Cloud, messaging, product company |

**Target companies:** none yet

## 2. Limits

A job that breaks one of these is not offered.

| Item | Value |
|---|---|
| Minimum pay: amount, currency, per hour, month or year, before or after tax | 5,000 EUR per month, before tax |
| Working hours and time zone | Finish by 20:00 Warsaw time |
| Requirements the person doesn't meet, such as a licence or managing people | Security clearance |

**Do not offer:** gambling, unpaid test projects over 4 hours

## 3. Job boards

Searched from top to bottom.

| Job board | How to search | Sign-in | Replies and applying | Watch for |
|---|---|---|---|---|
| Djinni | Djinni connector: `search_jobs`, then `get_job` | Connector, the person signs in | Both in the connector | Many jobs are open only to people in Ukraine |
| JustJoin.it | `https://justjoin.it/job-offers/remote/net`, the last part is the technology | Not needed to browse | Email, employer's site | Often asks for a contract in Poland or the EU |
| Himalayas | `https://himalayas.app/jobs/api/search` | Not needed to browse | Email, employer's site | Country tags can be wrong, so read the post |
| DOU | `https://jobs.dou.ua/vacancies/?category=.NET&remote` | Not needed to browse | Email, employer's site | "за кордоном" means candidates abroad are accepted |
| Telegram: remoteit | `https://t.me/s/remoteit` | Not needed, public channel | Link or contact in the post | Remote IT jobs. "REMOTE GLOBAL" in the title means any country, "REMOTE RU" means Russia only |
| Telegram: relocats | `https://t.me/s/relocats` | Not needed, public channel | Link or contact in the post | Same format as remoteit, with relocation. The title lists the countries |
| Telegram: forcsharp | `https://t.me/s/forcsharp` | Not needed, public channel | Link or contact in the post | Only C# and .NET, a few posts a week. Many jobs are tied to one country |
| Telegram: opento_dev | `https://t.me/s/opento_dev` | Not needed, public channel | Link or contact in the post | Jobs outside Russia. One digest post holds many jobs, and few are .NET |

## 4. Search details

**Djinni**
- `category` is a slug such as `.net`, not `dotnet`. Subcategories are included.
- In `keywords`, a space means "and" and `|` means "or".
- `can_apply: false` means the profile doesn't meet the rules for that job.

**Himalayas**
- Parameters: `q`, `country` (two-letter code), `seniority`, `employment_type`, `sort=recent`, `page`.

**Telegram**

Popular public channels for IT jobs. Each one was opened on 2026-12-29: it had posts from December 2026 and could be read without an account. Subscriber counts are from that day. Most posts are in Russian. To use a channel, add it to section 3.

| Channel | Subscribers | What it posts |
|---|---|---|
| [careerspace](https://t.me/s/careerspace) | 165K | IT and digital jobs, career advice |
| [remotejobss](https://t.me/s/remotejobss) | 164K | Remote jobs of every kind, in English. Few are for developers |
| [evacuatejobs](https://t.me/s/evacuatejobs) | 142K | Remocate: remote and relocation jobs |
| [it_vakansii_jobs](https://t.me/s/it_vakansii_jobs) | 103K | IT job digests, mostly employers in Russia |
| [young_relocate](https://t.me/s/young_relocate) | 54.3K | Jobs abroad, remote and relocation |
| [remoteit](https://t.me/s/remoteit) | 52.9K | Remote IT jobs |
| [geekjobs](https://t.me/s/geekjobs) | 52.3K | IT and digital jobs |
| [hcareers_jobs](https://t.me/s/hcareers_jobs) | 45.6K | IT job digests, mostly employers in Russia |
| [devjobs](https://t.me/s/devjobs) | 44.7K | Game development |
| [youritjob](https://t.me/s/youritjob) | 39.4K | IT jobs in Serbia and remote |
| [relocats](https://t.me/s/relocats) | 34K | IT jobs with relocation, some remote |
| [job_python](https://t.me/s/job_python) | 23.7K | Python |
| [forallqa](https://t.me/s/forallqa) | 23K | QA |
| [datasciencejobs](https://t.me/s/datasciencejobs) | 22.9K | Data science |
| [getitrussia](https://t.me/s/getitrussia) | 22.4K | IT jobs, many in Uzbekistan and Cyprus |
| [cyithr](https://t.me/s/cyithr) | 22.2K | IT jobs in Cyprus |
| [job_react](https://t.me/s/job_react) | 16.9K | React and JavaScript |
| [opento_dev](https://t.me/s/opento_dev) | 11.5K | Developer jobs outside Russia |
| [csharpdevjob](https://t.me/s/csharpdevjob) | 10.5K | C# and .NET, mostly employers in Russia |
| [forcsharp](https://t.me/s/forcsharp) | 4.7K | C# and .NET |

## 5. Skip

- Telegram: `jobs_abroad`, `remote_software_developer_jobs`, `profunctor_jobs`: no new posts for over a year. `DotNetRuJobsFeed`: mostly CVs of job seekers
- Services that apply to many jobs automatically: low quality, and accounts can be blocked

## 6. Documents

| Item | Value |
|---|---|
| Language | English |
| CV length | One page |
| Base CV for each kind of role | Backend: link to the Canva design |
| Style notes | Plain words, no buzzwords |
