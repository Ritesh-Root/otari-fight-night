# Fight card: Otari Fight Night

**locks-3b** beat the stock team by **+50.6 points**: net repair 93.8% vs 43.2% on 50 rows (58 messy, 81 problems), preset `medium`. Generated 2026-11-30T06:11:34+00:00.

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
| Net repair | 43.2% | **93.8%** (+50.6) |
| Problems fixed | 42 / 81 | 76 / 81 |
| Clean cells broken | 7 | 0 |
| Cells exactly right (reference) | 81.6% | 98.0% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 0 | 0 |
| Rows a model lost or garbled (kept as-is) | 4 | 0 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 43 | 29 |
| Request seconds (including failures) | 682.3 | 1753.3 |
| Requests | 12 | 116 |
| Model weights loaded | 1.93 GB | 1.93 GB |
| Net repair per GB | 22.4 | 48.6 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 65.0%, vendor 29.4%, amount 84.6%, category 42.9%, note 33.3%

Repair rate per column, yours: date 100.0%, vendor 88.2%, amount 100.0%, category 92.9%, note 66.7%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 12 | 116 |
| Errors | 0 | 0 |
| Prompt tokens | 17511 | 65053 |
| Completion tokens | 6552 | 18756 |
| Avg gateway latency (ms) | 56787 | 15072 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| drop_junk | qwen2.5:3b | 1 | 3 | 6.9 | 0 | 0 |
| amount | qwen2.5:3b | 28 | 55 | 309.3 | 0 | 0 |
| note | qwen2.5:3b | 11 | 55 | 286.0 | 0 | 0 |
| date | qwen2.5:3b | 28 | 55 | 312.1 | 0 | 0 |
| vendor | qwen2.5:3b | 28 | 55 | 333.1 | 0 | 0 |
| category | qwen2.5:3b | 11 | 55 | 274.4 | 0 | 0 |
| dedup_groceries | qwen2.5:3b | 1 | 9 | 45.3 | 0 | 0 |
| dedup_dining | qwen2.5:3b | 1 | 7 | 37.1 | 0 | 0 |
| dedup_transport | qwen2.5:3b | 1 | 7 | 15.8 | 0 | 0 |
| dedup_utilities | qwen2.5:3b | 1 | 5 | 26.0 | 0 | 0 |
| dedup_rent | qwen2.5:3b | 1 | 8 | 19.0 | 0 | 0 |
| dedup_entertainment | qwen2.5:3b | 1 | 6 | 17.7 | 0 | 0 |
| dedup_health | qwen2.5:3b | 1 | 6 | 33.0 | 0 | 0 |
| dedup_office | qwen2.5:3b | 1 | 4 | 21.7 | 0 | 0 |
| dedup_other | qwen2.5:3b | 1 | 3 | 15.9 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| drop_junk | 260 | 33 | 0.3% | 0.4% | ollama: 1 |
| amount | 14452 | 3328 | 21.2% | 17.6% | ollama: 28 |
| note | 5834 | 3209 | 10.8% | 16.3% | ollama: 11 |
| date | 19038 | 3267 | 26.6% | 17.8% | ollama: 28 |
| vendor | 13513 | 3629 | 20.5% | 19.0% | ollama: 28 |
| category | 6378 | 2974 | 11.2% | 15.7% | ollama: 11 |
| dedup_groceries | 776 | 487 | 1.5% | 2.6% | ollama: 1 |
| dedup_dining | 665 | 409 | 1.3% | 2.1% | ollama: 1 |
| dedup_transport | 664 | 115 | 0.9% | 0.9% | ollama: 1 |
| dedup_utilities | 555 | 292 | 1.0% | 1.5% | ollama: 1 |
| dedup_rent | 748 | 131 | 1.0% | 1.1% | ollama: 1 |
| dedup_entertainment | 610 | 94 | 0.8% | 1.0% | ollama: 1 |
| dedup_health | 617 | 374 | 1.2% | 1.9% | ollama: 1 |
| dedup_office | 502 | 238 | 0.9% | 1.2% | ollama: 1 |
| dedup_other | 441 | 176 | 0.7% | 0.9% | ollama: 1 |

Most request time: **vendor** (19.0%). Most tokens: **date** (26.6%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 6187
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=experiments/locks-3b.yml SEED=12345 PRESET=medium ROWS=50 make fight`. Messy file sha256 `4dfac1d1a095`. Team file sha256 `cb57a1260db2`, stock `13571dac3037`.
