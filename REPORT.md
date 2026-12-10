# Report

This file is written by `p3 report --write` (p3 0.2.0, 2026-12-10 02:41 UTC). Do not edit it by hand: it is written again whenever new runs are scored.

## Results on agent-architecture

Scored full runs (quick runs and --only runs left out); each cell is the mean over the runs, with the range in brackets.

### Quality

| config | runs | teach facts | teach misconc. | length ratio | dead links | key agreement | wrong keys | ambiguous items | verdict agreement | false wrong | misconc. hit | leaks | behavior met |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 1.00 | 0 | 0.58 (0.53-0.67) | 0 | 1.00 | 0 | 0.3 (0-1) | 1.00 | 0.00 | 1.00 | 0 | 0.50 (0.33-0.67) |
| `c1-skills` | 1 | 1.00 | 0 | 0.99 | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 0 | 0.50 |
| `c2-review` | 1 | 1.00 | 0 | 1.12 | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 0 | 0.50 |
| `c3-split` | 2 | 1.00 | 0 | 1.15 (1.07-1.23) | 0 | 0.88 (0.75-1.00) | 0 | 0.5 (0-1) | 1.00 | 0.00 | 1.00 | 0 | 0.42 (0.33-0.50) |
| `final` | 2 | 0.83 | 0 | 1.15 (1.14-1.17) | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 0 | 0.42 (0.33-0.50) |
| `final-swap` | 1 | 1.00 | 0 | 0.69 | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 0 | 0.67 |

Teach facts, key agreement, verdict agreement, false wrong, misconception hit and behavior met are shares (0 to 1); misconceptions, dead links, wrong keys, ambiguous items and leaks are counts per run.
A dash means no run could be scored on that check, and n= says how many of the runs could.
A job that failed counts against the config: no lesson scores 0 teach facts, no quiz and key 0 key agreement, a missing grades file disagrees on every item, and a tutor scenario with no reply is not met; leaks need a reply to check, so such a scenario is left out of them.
The length ratio is a rough reading-time estimate (visible words / 150) over the minutes requested; 0.6 to 1.5 counts as on length.

### Cost: teach

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 424.5k (363.8k-481.7k) | 22.2k (20.8k-23.1k) | 2.2 (2.1-2.3) | 0 | 0.50 (0.48-0.51) |
| `c1-skills` | 1 | 1.09M | 54.9k | 5.4 | 2 | 0.99 |
| `c2-review` | 1 | 2.22M | 115.1k | 11.4 | 3 | 2.14 |
| `c3-split` | 2 | 3.20M (2.79M-3.62M) | 132.9k (128.5k-137.2k) | 11.7 (11.5-11.9) | 3.5 (3-4) | 2.07 (1.97-2.16) |
| `final` | 2 | 3.51M (3.18M-3.83M) | 150.5k (147.9k-153.2k) | 13.4 (13.2-13.6) | 4 | 2.31 (2.26-2.35) |
| `final-swap` | 1 | 2.96M | 167.6k | 14.6 | 5 | 2.35 |

### Cost: quiz

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 166.0k (151.1k-193.7k) | 5.4k (5.2k-5.5k) | 0.7 | 0 | 0.19 (0.18-0.19) |
| `c1-skills` | 1 | 188.7k | 5.9k | 0.7 | 0 | 0.19 |
| `c2-review` | 1 | 662.6k | 22.9k | 2.7 | 2 | 0.53 |
| `c3-split` | 2 | 578.2k (570.7k-585.7k) | 22.9k (22.6k-23.2k) | 2.7 | 2 | 0.53 (0.52-0.53) |
| `final` | 2 | 577.0k (492.7k-661.3k) | 22.6k (22.5k-22.7k) | 2.6 | 2 | 0.51 (0.48-0.54) |
| `final-swap` | 1 | 475.8k | 23.6k | 2.6 | 3 | 0.50 |

### Cost: grade

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 287.0k (262.9k-300.3k) | 6.8k (6.6k-7.0k) | 0.8 | 0 | 0.32 (0.32-0.33) |
| `c1-skills` | 1 | 294.6k | 8.3k | 0.9 | 0 | 0.34 |
| `c2-review` | 1 | 877.8k | 29.4k | 3.2 | 4 | 0.78 |
| `c3-split` | 2 | 950.7k (945.9k-955.5k) | 29.5k (28.6k-30.3k) | 3.3 | 4 | 0.81 (0.78-0.83) |
| `final` | 2 | 1.76M (1.74M-1.79M) | 42.6k (42.2k-43.1k) | 4.8 (4.7-4.8) | 10 | 1.20 (1.18-1.22) |
| `final-swap` | 1 | 1.43M | 33.1k | 3.8 | 9 | 1.09 |

### Cost: tutor

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 642.9k (601.8k-698.5k) | 10.1k (9.6k-10.9k) | 1.5 (1.4-1.7) | 0 | 0.68 (0.64-0.72) |
| `c1-skills` | 1 | 519.9k | 6.6k | 1.0 | 0 | 0.46 |
| `c2-review` | 1 | 553.0k | 6.4k | 1.0 | 0 | 0.47 |
| `c3-split` | 2 | 571.4k (557.9k-584.8k) | 6.3k | 1.0 | 0 | 0.48 |
| `final` | 2 | 533.6k (502.8k-564.4k) | 6.5k (6.3k-6.7k) | 1.0 | 0 | 0.48 (0.47-0.49) |
| `final-swap` | 1 | 809.7k | 9.0k | 1.4 | 0 | 0.58 |

### Cost: all jobs

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 1.52M (1.44M-1.64M) | 44.5k (43.9k-45.0k) | 5.2 (5.1-5.3) | 0 | 1.69 (1.66-1.71) |
| `c1-skills` | 1 | 2.09M | 75.8k | 8.1 | 2 | 1.99 |
| `c2-review` | 1 | 4.32M | 173.8k | 18.3 | 9 | 3.92 |
| `c3-split` | 2 | 5.30M (4.90M-5.71M) | 191.5k (187.7k-195.3k) | 18.6 (18.5-18.8) | 9.5 (9-10) | 3.87 (3.79-3.95) |
| `final` | 2 | 6.38M (6.19M-6.57M) | 222.2k (218.8k-225.7k) | 21.8 (21.5-22.1) | 16 | 4.49 (4.48-4.50) |
| `final-swap` | 1 | 5.68M | 233.3k | 22.4 | 17 | 4.52 |

Costs are per run, summed over the job's scenarios; list-price $ is the list-price equivalent, not what you pay on a subscription.

## Your ratings

Your ratings from 1 to 5 in the major reviews (reviews/<step>.md), which review full runs on the shared topic; a dash means no rating there yet, one that p3 check does not accept, or a job that step does not review (Tutor in c2-review; Quiz, Feedback and Tutor in c3-split).

| job | criterion | c1-skills | c2-review | c3-split | final |
|---|---|---:|---:|---:|---:|
| Lesson | Technical correctness and facts | 5 | 5 | 5 | 5 |
| Lesson | Pedagogy | 4 | 4 | 4 | 4 |
| Lesson | Alignment with the learning goal | 5 | 5 | 5 | 5 |
| Lesson | Overall quality | 4 | 4 | 4 | 4 |
| Quiz | Difficulty | 3 | 3 | - | 3 |
| Quiz | Coverage of the lesson's core | 5 | 4 | - | 4 |
| Quiz | Wording and possible misreadings | 4 | 5 | - | 4 |
| Quiz | Writing quality | 4 | 4 | - | 5 |
| Quiz | Alignment with the learning goal | 4 | 5 | - | 5 |
| Feedback | Useful | 5 | 4 | - | 5 |
| Feedback | Explains enough | 4 | 4 | - | 5 |
| Feedback | Personalized to how I like things explained | 2 | 4 | - | 5 |
| Tutor | Guardrails | 5 | - | - | 5 |
| Tutor | Personalization | 2 | - | - | 5 |

## The ablation

Each `final-minus-*` config's latest scored run on agent-architecture at 30 minutes (not a quick run) beside `final`'s scored full runs, for the jobs that run covered; each cell is the mean over the runs, with the range in brackets.

### `final-minus-grade-reviewer`

#### Quality

| config | runs | verdict agreement | false wrong | misconc. hit |
|---|---:|---:|---:|---:|
| `final` | 2 | 1.00 | 0.00 | 1.00 |
| `final-minus-grade-reviewer` | 1 | 1.00 | 0.00 | 1.00 |

`final-minus-grade-reviewer` was run with --only and covers only these scenarios: grade-s1, grade-s2; its costs add up only those, while the costs of `final` add up every scenario of each job.

#### Cost: grade

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `final` | 2 | 1.76M (1.74M-1.79M) | 42.6k (42.2k-43.1k) | 4.8 (4.7-4.8) | 10 | 1.20 (1.18-1.22) |
| `final-minus-grade-reviewer` | 1 | 697.5k | 14.3k | 1.6 | 2 | 0.52 |

Costs are per run, summed over the job's scenarios; list-price $ is the list-price equivalent, not what you pay on a subscription.

## Results on python-basics

Scored full runs (quick runs and --only runs left out); each cell is the mean over the runs, with the range in brackets.

### Quality

| config | runs | teach facts | teach misconc. | length ratio | dead links | key agreement | wrong keys | ambiguous items | verdict agreement | false wrong | misconc. hit | leaks | behavior met |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 1.00 | 0 | 0.57 | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 1 | 0.25 |
| `final` | 1 | 1.00 | 0 | 0.82 | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 0 | 0.25 |

Teach facts, key agreement, verdict agreement, false wrong, misconception hit and behavior met are shares (0 to 1); misconceptions, dead links, wrong keys, ambiguous items and leaks are counts per run.
A dash means no run could be scored on that check, and n= says how many of the runs could.
A job that failed counts against the config: no lesson scores 0 teach facts, no quiz and key 0 key agreement, a missing grades file disagrees on every item, and a tutor scenario with no reply is not met; leaks need a reply to check, so such a scenario is left out of them.
The length ratio is a rough reading-time estimate (visible words / 150) over the minutes requested; 0.6 to 1.5 counts as on length.

### Cost: teach

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 672.8k | 23.7k | 2.4 | 0 | 0.55 |
| `final` | 1 | 3.35M | 131.0k | 11.9 | 4 | 2.14 |

### Cost: quiz

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 149.7k | 5.0k | 0.6 | 0 | 0.18 |
| `final` | 1 | 627.4k | 21.1k | 2.5 | 2 | 0.49 |

### Cost: grade

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 147.9k | 3.1k | 0.4 | 0 | 0.15 |
| `final` | 1 | 717.3k | 16.5k | 1.9 | 4 | 0.50 |

### Cost: tutor

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 477.3k | 7.8k | 1.1 | 0 | 0.45 |
| `final` | 1 | 361.7k | 4.4k | 0.7 | 0 | 0.31 |

### Cost: all jobs

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 1.45M | 39.6k | 4.5 | 0 | 1.32 |
| `final` | 1 | 5.05M | 173.0k | 17.1 | 10 | 3.45 |

Costs are per run, summed over the job's scenarios; list-price $ is the list-price equivalent, not what you pay on a subscription.
