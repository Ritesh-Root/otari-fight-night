# Fight card: Otari Fight Night

**route-3b-dropall** beat the stock team by **+67.9 points**: net repair 100.0% vs 32.1% on 50 rows (58 messy, 81 problems), preset `medium`. Generated 2026-11-30T06:32:45+00:00.

Net repair = (dirty cells fixed - clean cells broken) / dirty cells. An untouched file scores 0. Removing duplicates and junk earns nothing (the referee can do that); keeping them costs.

## Machine

- OS: Linux 7.0.0-1020-azure (x86_64)
- CPU: INTEL(R) XEON(R) PLATINUM 8573C
- RAM: 16 GB
- GPU: none detected
- Ollama 0.40.19, Otari 0.54.0 at http://localhost:8000

## Stock vs your team

| | stock | yours |
|---|---|---|
| Team file | `teams/stock.yml` | `experiments/route-3b-dropall.yml` |
| Models | `qwen2.5:3b` | `qwen2.5:3b` |
| Net repair | 32.1% | **100.0%** (+67.9) |
| Problems fixed | 51 / 81 | 81 / 81 |
| Clean cells broken | 25 | 0 |
| Cells exactly right (reference) | 79.2% | 100.0% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 3 | 0 |
| Rows a model lost or garbled (kept as-is) | 7 | 2 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 37 | 44 |
| Request seconds (including failures) | 978.1 | 2787.6 |
| Requests | 12 | 98 |
| Model weights loaded | 1.93 GB | 1.93 GB |
| Net repair per GB | 16.6 | 51.8 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 85.0%, vendor 29.4%, amount 84.6%, category 53.6%, note 100.0%

Repair rate per column, yours: date 100.0%, vendor 100.0%, amount 100.0%, category 100.0%, note 100.0%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 12 | 98 |
| Errors | 0 | 0 |
| Prompt tokens | 17577 | 54462 |
| Completion tokens | 6643 | 19438 |
| Avg gateway latency (ms) | 81500 | 28434 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| drop_junk | qwen2.5:3b | 3 | 3 | 19.1 | 0 | 0 |
| amount | qwen2.5:3b | 14 | 55 | 439.3 | 0 | 0 |
| date | qwen2.5:3b | 14 | 55 | 448.6 | 0 | 0 |
| vendor_whole_harvest_market | qwen2.5:3b | 1 | 3 | 26.8 | 0 | 0 |
| vendor_corner_grocer | qwen2.5:3b | 1 | 3 | 26.0 | 0 | 0 |
| vendor_fresh_fields | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| vendor_daily_pantry | qwen2.5:3b | 1 | 4 | 33.4 | 0 | 0 |
| vendor_blue_fork_bistro | qwen2.5:3b | 1 | 2 | 18.9 | 0 | 0 |
| vendor_taco_lane | qwen2.5:3b | 1 | 3 | 25.9 | 0 | 0 |
| vendor_noodle_house | qwen2.5:3b | 1 | 1 | 10.9 | 0 | 0 |
| vendor_sunrise_diner | qwen2.5:3b | 1 | 1 | 11.5 | 0 | 0 |
| vendor_metro_transit | qwen2.5:3b | 1 | 3 | 19.1 | 0 | 0 |
| vendor_city_cab_co | qwen2.5:3b | 1 | 3 | 26.9 | 0 | 0 |
| vendor_rapid_rail | qwen2.5:3b | 1 | 1 | 11.9 | 0 | 0 |
| vendor_blue_line_scooters | qwen2.5:3b | 1 | 1 | 11.6 | 0 | 0 |
| vendor_northside_power | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| vendor_clearwater_utility | qwen2.5:3b | 1 | 3 | 26.7 | 0 | 0 |
| vendor_fiber_net | qwen2.5:3b | 1 | 1 | 11.2 | 0 | 0 |
| vendor_metro_gas | qwen2.5:3b | 1 | 1 | 12.1 | 0 | 0 |
| vendor_maple_court_apartments | qwen2.5:3b | 1 | 3 | 27.9 | 0 | 0 |
| vendor_riverside_lofts | qwen2.5:3b | 1 | 4 | 36.2 | 0 | 0 |
| vendor_oak_street_property | qwen2.5:3b | 1 | 1 | 11.7 | 0 | 0 |
| vendor_starlight_cinema | qwen2.5:3b | 1 | 2 | 18.9 | 0 | 0 |
| vendor_vinyl_vault | qwen2.5:3b | 1 | 2 | 18.5 | 0 | 0 |
| vendor_game_den | qwen2.5:3b | 1 | 2 | 18.1 | 0 | 0 |
| vendor_riverside_theater | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| vendor_greenleaf_pharmacy | qwen2.5:3b | 1 | 2 | 19.1 | 0 | 0 |
| vendor_summit_dental | qwen2.5:3b | 1 | 2 | 19.0 | 0 | 0 |
| vendor_wellness_clinic | qwen2.5:3b | 1 | 2 | 18.9 | 0 | 0 |
| vendor_clear_vision_optics | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| vendor_paper_trail_supply | qwen2.5:3b | 1 | 2 | 18.8 | 0 | 0 |
| vendor_desk_depot | qwen2.5:3b | 1 | 1 | 11.2 | 0 | 0 |
| vendor_print_hub | qwen2.5:3b | 1 | 1 | 11.7 | 0 | 0 |
| vendor_cable_depot | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| vendor_fix | qwen2.5:3b | 1 | 1 | 12.9 | 0 | 0 |
| category_groceries | qwen2.5:3b | 3 | 11 | 83.4 | 0 | 0 |
| category_dining | qwen2.5:3b | 2 | 7 | 57.9 | 0 | 0 |
| category_transport | qwen2.5:3b | 2 | 8 | 65.7 | 0 | 0 |
| category_utilities | qwen2.5:3b | 1 | 5 | 41.9 | 0 | 0 |
| category_rent | qwen2.5:3b | 2 | 8 | 69.4 | 0 | 0 |
| category_entertainment | qwen2.5:3b | 2 | 6 | 51.5 | 0 | 0 |
| category_health | qwen2.5:3b | 2 | 6 | 51.8 | 0 | 0 |
| category_office | qwen2.5:3b | 1 | 4 | 35.5 | 0 | 0 |
| category_fix | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| note_blank | qwen2.5:3b | 5 | 25 | 190.3 | 0 | 0 |
| note_monthly | qwen2.5:3b | 1 | 4 | 33.8 | 0 | 0 |
| note_reimbursable | qwen2.5:3b | 1 | 3 | 28.1 | 0 | 0 |
| note_shared_with_roommate | qwen2.5:3b | 1 | 4 | 34.6 | 0 | 0 |
| note_receipt_attached | qwen2.5:3b | 1 | 3 | 27.0 | 0 | 0 |
| note_paid_by_card | qwen2.5:3b | 2 | 7 | 62.3 | 0 | 0 |
| note_auto_pay | qwen2.5:3b | 2 | 6 | 51.5 | 0 | 0 |
| note_gift | qwen2.5:3b | 1 | 3 | 26.6 | 0 | 0 |
| dedup | qwen2.5:3b | 11 | 55 | 453.8 | 2 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| drop_junk | 602 | 129 | 1.0% | 0.7% | ollama: 3 |
| amount | 8796 | 3209 | 16.2% | 15.8% | ollama: 14 |
| date | 11091 | 3240 | 19.4% | 16.1% | ollama: 14 |
| vendor_whole_harvest_market | 510 | 174 | 0.9% | 1.0% | ollama: 1 |
| vendor_corner_grocer | 499 | 169 | 0.9% | 0.9% | ollama: 1 |
| vendor_fresh_fields | 0 | 0 | 0.0% | 0.0% | n/a |
| vendor_daily_pantry | 551 | 227 | 1.1% | 1.2% | ollama: 1 |
| vendor_blue_fork_bistro | 459 | 117 | 0.8% | 0.7% | ollama: 1 |
| vendor_taco_lane | 493 | 168 | 0.9% | 0.9% | ollama: 1 |
| vendor_noodle_house | 384 | 57 | 0.6% | 0.4% | ollama: 1 |
| vendor_sunrise_diner | 396 | 58 | 0.6% | 0.4% | ollama: 1 |
| vendor_metro_transit | 489 | 115 | 0.8% | 0.7% | ollama: 1 |
| vendor_city_cab_co | 500 | 177 | 0.9% | 1.0% | ollama: 1 |
| vendor_rapid_rail | 381 | 66 | 0.6% | 0.4% | ollama: 1 |
| vendor_blue_line_scooters | 398 | 58 | 0.6% | 0.4% | ollama: 1 |
| vendor_northside_power | 0 | 0 | 0.0% | 0.0% | n/a |
| vendor_clearwater_utility | 507 | 175 | 0.9% | 1.0% | ollama: 1 |
| vendor_fiber_net | 382 | 59 | 0.6% | 0.4% | ollama: 1 |
| vendor_metro_gas | 372 | 67 | 0.6% | 0.4% | ollama: 1 |
| vendor_maple_court_apartments | 527 | 184 | 1.0% | 1.0% | ollama: 1 |
| vendor_riverside_lofts | 589 | 243 | 1.1% | 1.3% | ollama: 1 |
| vendor_oak_street_property | 395 | 64 | 0.6% | 0.4% | ollama: 1 |
| vendor_starlight_cinema | 446 | 118 | 0.8% | 0.7% | ollama: 1 |
| vendor_vinyl_vault | 437 | 113 | 0.7% | 0.7% | ollama: 1 |
| vendor_game_den | 422 | 112 | 0.7% | 0.6% | ollama: 1 |
| vendor_riverside_theater | 0 | 0 | 0.0% | 0.0% | n/a |
| vendor_greenleaf_pharmacy | 449 | 119 | 0.8% | 0.7% | ollama: 1 |
| vendor_summit_dental | 444 | 117 | 0.8% | 0.7% | ollama: 1 |
| vendor_wellness_clinic | 447 | 118 | 0.8% | 0.7% | ollama: 1 |
| vendor_clear_vision_optics | 0 | 0 | 0.0% | 0.0% | n/a |
| vendor_paper_trail_supply | 447 | 116 | 0.8% | 0.7% | ollama: 1 |
| vendor_desk_depot | 378 | 59 | 0.6% | 0.4% | ollama: 1 |
| vendor_print_hub | 376 | 62 | 0.6% | 0.4% | ollama: 1 |
| vendor_cable_depot | 0 | 0 | 0.0% | 0.0% | n/a |
| vendor_fix | 432 | 68 | 0.7% | 0.5% | ollama: 1 |
| category_groceries | 1683 | 580 | 3.1% | 3.0% | ollama: 3 |
| category_dining | 1103 | 397 | 2.0% | 2.1% | ollama: 2 |
| category_transport | 1135 | 457 | 2.2% | 2.4% | ollama: 2 |
| category_utilities | 629 | 287 | 1.2% | 1.5% | ollama: 1 |
| category_rent | 1168 | 487 | 2.2% | 2.5% | ollama: 2 |
| category_entertainment | 1043 | 353 | 1.9% | 1.8% | ollama: 2 |
| category_health | 1035 | 350 | 1.9% | 1.9% | ollama: 2 |
| category_office | 572 | 233 | 1.1% | 1.3% | ollama: 1 |
| category_fix | 0 | 0 | 0.0% | 0.0% | n/a |
| note_blank | 2782 | 1398 | 5.7% | 6.8% | ollama: 5 |
| note_monthly | 523 | 231 | 1.0% | 1.2% | ollama: 1 |
| note_reimbursable | 511 | 187 | 0.9% | 1.0% | ollama: 1 |
| note_shared_with_roommate | 548 | 234 | 1.1% | 1.2% | ollama: 1 |
| note_receipt_attached | 481 | 177 | 0.9% | 1.0% | ollama: 1 |
| note_paid_by_card | 1054 | 438 | 2.0% | 2.2% | ollama: 2 |
| note_auto_pay | 959 | 358 | 1.8% | 1.8% | ollama: 2 |
| note_gift | 469 | 176 | 0.9% | 1.0% | ollama: 1 |
| dedup | 6168 | 3337 | 12.9% | 16.3% | ollama: 11 |

Most request time: **dedup** (16.3%). Most tokens: **date** (19.4%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 53226
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=experiments/route-3b-dropall.yml SEED=12345 PRESET=medium ROWS=50 make fight`. Messy file sha256 `4dfac1d1a095`. Team file sha256 `3a16cc58a9f1`, stock `13571dac3037`.
