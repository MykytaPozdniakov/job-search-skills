# Search config: remote backend developer, living in Poland

What to look for and where. Change this file to change the search: the skills hold no job titles, industries or job boards of their own.

Example with a made-up person. Job boards change, so check them before use.

**Used by**

| Skill | Takes from here |
|---|---|
| [import-data](../skills/import-data/SKILL.md) | Fills it in from old files |
| [candidate-profile](../skills/candidate-profile/SKILL.md) | Creates this file and updates it when preferences change |
| [job-search](../skills/job-search/SKILL.md) | Everything |
| [check-job](../skills/check-job/SKILL.md) | 1. Target, 2. Limits |
| [create-cv](../skills/create-cv/SKILL.md) | 1. Target, 6. Documents |
| [prettify-cv](../skills/prettify-cv/SKILL.md) | 6. Documents |
| [apply](../skills/apply/SKILL.md) | 2. Limits, 3. Job boards |
| [check-status](../skills/check-status/SKILL.md) | 3. Job boards: where replies can arrive |
| [interview-prep](../skills/interview-prep/SKILL.md) | 2. Limits, 6. Documents: language |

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
| Gaps that are fine: how many missing requirements, and which kind | Up to 2, such as a framework, a cloud service or an industry |

**Target companies:**
- N-iX: https://careers.n-ix.com/jobs/
- Particular Software: https://particular.net/careers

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
| Telegram: remoteok | `https://t.me/s/remoteok` | Not needed, public channel | Link or contact in the post | Remote jobs in English. Many are US only, and posts repeat |
| Telegram: itexpert_vacancies | `https://t.me/s/itexpert_vacancies` | Not needed, public channel | Link or contact in the post | Ukrainian recruiting agency. Many hardware and defence jobs in an office |
| Email alerts: LinkedIn | Email from `jobalerts-noreply@linkedin.com` and `jobs-noreply@linkedin.com` | Email connector | Employer's site | No pay, date or description in the email. Letters from `messages-noreply@linkedin.com` are mostly news |

## 4. Search details

**Djinni**
- `category` is a slug such as `.net`, not `dotnet`. Subcategories are included.
- In `keywords`, a space means "and" and `|` means "or".
- `can_apply: false` means the profile doesn't meet the rules for that job.

**Himalayas**
- Parameters: `q`, `country` (two-letter code), `seniority`, `employment_type`, `sort=recent`, `page`.

**Telegram**

Public channels with jobs in Ukraine, abroad and remote. Each one was opened on 2026-12-29: it had posts from December 2026 and could be read without an account. Subscriber counts are from that day. Posts are in Ukrainian unless noted. To use a channel, add it to section 3.

| Channel | Subscribers | What it posts |
|---|---|---|
| [cryptojobslist](https://t.me/s/cryptojobslist) | 62K | Web3 and crypto jobs, in English |
| [cresume](https://t.me/s/cresume) | 52.3K | Creative, design and marketing jobs |
| [jobforukrainians](https://t.me/s/jobforukrainians) | 44.2K | Jobs of every kind in Ukraine, the EU and remote |
| [happymonday](https://t.me/s/happymonday) | 42.5K | Jobs in many fields, career advice |
| [relocateme](https://t.me/s/relocateme) | 34.9K | Relocation guides, sometimes IT jobs abroad, in English |
| [jecontact](https://t.me/s/jecontact) | 30.9K | Creative and marketing jobs |
| [lobbyx](https://t.me/s/lobbyx) | 29.5K | Jobs in NGOs, government and defence |
| [top_vacansii](https://t.me/s/top_vacansii) | 25.3K | Remote jobs and internships, mostly marketing and sales |
| [Job_IT_Junior](https://t.me/s/Job_IT_Junior) | 24.7K | Junior IT jobs, internships and events |
| [univwork](https://t.me/s/univwork) | 19.6K | First jobs and internships |
| [remoteok](https://t.me/s/remoteok) | 13K | Remote OK: remote jobs in English, many in tech |
| [itexpert_vacancies](https://t.me/s/itexpert_vacancies) | 7.3K | IT and defence tech jobs from a recruiting agency |

## 5. Skip

- Services that apply to many jobs automatically: low quality, and accounts can be blocked

## 6. Documents

| Item | Value |
|---|---|
| Language | English |
| CV length | One page |
| Base CV for each kind of role | Backend: `import/backend-cv.docx` |
| Canva design for each kind of role | Backend: link to the Canva design |
| Style notes | Plain words, no buzzwords |
