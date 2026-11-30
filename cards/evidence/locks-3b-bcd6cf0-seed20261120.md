# Fight card: Otari Fight Night

**locks-3b** beat the stock team by **+44.3 points**: net repair 88.6% vs 44.3% on 50 rows (63 messy, 88 problems), preset `medium`. Generated 2026-11-30T06:10:43+00:00.

Net repair = (dirty cells fixed - clean cells broken) / dirty cells. An untouched file scores 0. Removing duplicates and junk earns nothing (the referee can do that); keeping them costs.

## Machine

- OS: Linux 7.0.0-1020-azure (x86_64)
- CPU: AMD EPYC 9V74 80-Core Processor
- RAM: 16 GB
- GPU: none detected
- Ollama 0.40.19, Otari 0.54.0 at http://localhost:8000

## Stock vs your team

| | stock | yours |
|---|---|---|
| Team file | `teams/stock.yml` | `experiments/locks-3b.yml` |
| Models | `qwen2.5:3b` | `qwen2.5:3b` |
| Net repair | 44.3% | **88.6%** (+44.3) |
| Problems fixed | 55 / 88 | 81 / 88 |
| Clean cells broken | 16 | 3 |
| Cells exactly right (reference) | 81.5% | 93.2% |
| Duplicates kept | 0 | 2 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 3 | 0 |
| Rows a model lost or garbled (kept as-is) | 14 | 1 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 35 | 23 |
| Request seconds (including failures) | 692.6 | 1729.7 |
| Requests | 14 | 121 |
| Model weights loaded | 1.93 GB | 1.93 GB |
| Net repair per GB | 23.0 | 45.9 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 83.3%, vendor 47.6%, amount 88.9%, category 31.6%, note 50.0%

Repair rate per column, yours: date 100.0%, vendor 90.5%, amount 100.0%, category 84.2%, note 66.7%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 14 | 121 |
| Errors | 0 | 0 |
| Prompt tokens | 19845 | 67880 |
| Completion tokens | 6768 | 19293 |
| Avg gateway latency (ms) | 49451 | 14271 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| drop_junk | qwen2.5:3b | 1 | 6 | 8.7 | 0 | 0 |
| amount | qwen2.5:3b | 29 | 57 | 304.5 | 0 | 0 |
| note | qwen2.5:3b | 12 | 57 | 286.2 | 1 | 0 |
| date | qwen2.5:3b | 29 | 57 | 317.5 | 0 | 0 |
| vendor | qwen2.5:3b | 29 | 57 | 323.0 | 0 | 0 |
| category | qwen2.5:3b | 12 | 57 | 288.4 | 0 | 0 |
| dedup_groceries | qwen2.5:3b | 1 | 8 | 21.8 | 0 | 0 |
| dedup_dining | qwen2.5:3b | 1 | 6 | 13.5 | 0 | 0 |
| dedup_transport | qwen2.5:3b | 1 | 8 | 34.3 | 0 | 0 |
| dedup_utilities | qwen2.5:3b | 1 | 1 | 3.4 | 0 | 0 |
| dedup_rent | qwen2.5:3b | 1 | 10 | 36.4 | 0 | 0 |
| dedup_entertainment | qwen2.5:3b | 1 | 6 | 25.5 | 0 | 0 |
| dedup_health | qwen2.5:3b | 1 | 9 | 20.3 | 0 | 0 |
| dedup_office | qwen2.5:3b | 1 | 7 | 35.3 | 0 | 0 |
| dedup_other | qwen2.5:3b | 1 | 2 | 11.0 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| drop_junk | 355 | 39 | 0.5% | 0.5% | ollama: 1 |
| amount | 15007 | 3400 | 21.1% | 17.6% | ollama: 29 |
| note | 6213 | 3332 | 10.9% | 16.5% | ollama: 12 |
| date | 19735 | 3516 | 26.7% | 18.4% | ollama: 29 |
| vendor | 14026 | 3744 | 20.4% | 18.7% | ollama: 29 |
| category | 6820 | 3318 | 11.6% | 16.7% | ollama: 12 |
| dedup_groceries | 734 | 126 | 1.0% | 1.3% | ollama: 1 |
| dedup_dining | 618 | 99 | 0.8% | 0.8% | ollama: 1 |
| dedup_transport | 723 | 375 | 1.3% | 2.0% | ollama: 1 |
| dedup_utilities | 331 | 24 | 0.4% | 0.2% | ollama: 1 |
| dedup_rent | 848 | 364 | 1.4% | 2.1% | ollama: 1 |
| dedup_entertainment | 630 | 276 | 1.0% | 1.5% | ollama: 1 |
| dedup_health | 788 | 147 | 1.1% | 1.2% | ollama: 1 |
| dedup_office | 662 | 409 | 1.2% | 2.0% | ollama: 1 |
| dedup_other | 390 | 124 | 0.6% | 0.6% | ollama: 1 |

Most request time: **vendor** (18.7%). Most tokens: **date** (26.7%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 6187
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=experiments/locks-3b.yml SEED=20261120 PRESET=medium ROWS=50 make fight`. Messy file sha256 `f244b6558da5`. Team file sha256 `cb57a1260db2`, stock `13571dac3037`.
