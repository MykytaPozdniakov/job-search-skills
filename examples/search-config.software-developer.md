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
| Telegram: opento_dev | `https://t.me/s/opento_dev` | Not needed, public channel | Link or contact in the post | Digests hold many jobs in one post, and few are .NET |

## 4. Search details

**Djinni**
- `category` is a slug such as `.net`, not `dotnet`. Subcategories are included.
- In `keywords`, a space means "and" and `|` means "or".
- `can_apply: false` means the profile doesn't meet the rules for that job.

**Himalayas**
- Parameters: `q`, `country` (two-letter code), `seniority`, `employment_type`, `sort=recent`, `page`.

## 5. Skip

- Services that apply to many jobs automatically: low quality, and accounts can be blocked

## 6. Documents

| Item | Value |
|---|---|
| Language | English |
| CV length | One page |
| Base CV for each kind of role | Backend: link to the Canva design |
| Style notes | Plain words, no buzzwords |
