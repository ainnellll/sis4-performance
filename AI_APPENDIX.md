# AI appendix (SIS 4) — Level 1

**AI tool and model:** Claude (Anthropic), Claude Sonnet 5.5.

## Example 1: the load-test script would not start in PowerShell

**Prompt:** I sent a screenshot of the red PowerShell error that appeared when I ran
`.\run_levels.ps1` ("cannot load the file ... it is not digitally signed", `PSSecurityException`).

**What the AI said:** this is not a bug in the code. Windows does not trust a script that was
downloaded from the internet. It suggested `Unblock-File .\run_levels.ps1` and, as a fallback,
running the script with `powershell -ExecutionPolicy Bypass -File .\run_levels.ps1`.

**What I did and checked:** I ran `Unblock-File`, but my next command had a typo in the path.
Then I used the `-ExecutionPolicy Bypass` command, and all 5 load levels ran to the end.

## Example 2: reading the Locust results

**Prompt:** I sent the full Locust output for the 5 load levels and the screenshots of my two
terminals, and asked whether the first terminal was the one I needed and what the results mean.

**What the AI said:**
- the `ConnectionAbortedError` in the server terminal is harmless: Locust closes its connections
  at the end of every run, and Locust itself reported 0 % errors;
- the knee is between 100 and 140 users: the throughput stops rising at about 100 req/s while
  p95 grows 220 -> 560 -> 1100 ms;
- the measured 0.94 req/s per user (18.8 req/s at 20 users) matches my prediction of 0.93;
- a Little's Law check at 200 users: 100 req/s x (1.0 s think time + 0.98 s response time) is
  about 198, i.e. about 200 users.

**What I did and checked:** in the README I used the table that `summarize.py` builds from the
CSV files (not the rounded numbers printed in the console). I report p50, p95 and p99 of each
load level separately and do not average percentiles across runs, because the course brief
warns that AI reads percentile data badly.
