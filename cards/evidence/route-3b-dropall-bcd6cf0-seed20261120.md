# Fight card: Otari Fight Night

**route-3b-dropall** beat the stock team by **+51.1 points**: net repair 96.6% vs 45.5% on 50 rows (63 messy, 88 problems), preset `medium`. Generated 2026-11-30T06:00:29+00:00.

Net repair = (dirty cells fixed - clean cells broken) / dirty cells. An untouched file scores 0. Removing duplicates and junk earns nothing (the referee can do that); keeping them costs.

## Machine

- OS: Linux 7.0.0-1020-azure (x86_64)
- CPU: AMD EPYC 9V45 96-Core Processor
- RAM: 16 GB
- GPU: none detected
- Ollama 0.40.19, Otari 0.54.0 at http://localhost:8000

## Stock vs your team

| | stock | yours |
|---|---|---|
| Team file | `teams/stock.yml` | `experiments/route-3b-dropall.yml` |
| Models | `qwen2.5:3b` | `qwen2.5:3b` |
| Net repair | 45.5% | **96.6%** (+51.1) |
| Problems fixed | 56 / 88 | 85 / 88 |
| Clean cells broken | 16 | 0 |
| Cells exactly right (reference) | 81.9% | 98.8% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 3 | 0 |
| Rows a model lost or garbled (kept as-is) | 14 | 0 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 35 | 43 |
| Request seconds (including failures) | 470.8 | 1357.1 |
| Requests | 14 | 102 |
| Model weights loaded | 1.93 GB | 1.93 GB |
| Net repair per GB | 23.6 | 50.1 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 79.2%, vendor 47.6%, amount 94.4%, category 36.8%, note 50.0%

Repair rate per column, yours: date 100.0%, vendor 95.2%, amount 94.4%, category 100.0%, note 83.3%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 14 | 102 |
| Errors | 0 | 0 |
| Prompt tokens | 19845 | 56609 |
| Completion tokens | 6760 | 20135 |
| Avg gateway latency (ms) | 33600 | 13296 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| drop_junk | qwen2.5:3b | 6 | 6 | 14.5 | 0 | 0 |
| amount | qwen2.5:3b | 15 | 57 | 183.1 | 0 | 0 |
| date | qwen2.5:3b | 15 | 57 | 215.1 | 0 | 0 |
| vendor_whole_harvest_market | qwen2.5:3b | 1 | 2 | 10.3 | 0 | 0 |
| vendor_corner_grocer | qwen2.5:3b | 1 | 4 | 17.0 | 0 | 0 |
| vendor_fresh_fields | qwen2.5:3b | 1 | 1 | 6.5 | 0 | 0 |
| vendor_daily_pantry | qwen2.5:3b | 1 | 3 | 14.2 | 0 | 0 |
| vendor_blue_fork_bistro | qwen2.5:3b | 1 | 2 | 10.0 | 0 | 0 |
| vendor_taco_lane | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| vendor_noodle_house | qwen2.5:3b | 1 | 2 | 10.2 | 0 | 0 |
| vendor_sunrise_diner | qwen2.5:3b | 1 | 2 | 10.1 | 0 | 0 |
| vendor_metro_transit | qwen2.5:3b | 1 | 2 | 9.9 | 0 | 0 |
| vendor_city_cab_co | qwen2.5:3b | 1 | 2 | 10.8 | 0 | 0 |
| vendor_rapid_rail | qwen2.5:3b | 1 | 1 | 6.3 | 0 | 0 |
| vendor_blue_line_scooters | qwen2.5:3b | 1 | 3 | 13.6 | 0 | 0 |
| vendor_northside_power | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| vendor_clearwater_utility | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| vendor_fiber_net | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| vendor_metro_gas | qwen2.5:3b | 1 | 1 | 6.4 | 0 | 0 |
| vendor_maple_court_apartments | qwen2.5:3b | 1 | 4 | 17.9 | 0 | 0 |
| vendor_riverside_lofts | qwen2.5:3b | 1 | 1 | 6.8 | 0 | 0 |
| vendor_oak_street_property | qwen2.5:3b | 1 | 4 | 17.0 | 0 | 0 |
| vendor_starlight_cinema | qwen2.5:3b | 1 | 2 | 10.1 | 0 | 0 |
| vendor_vinyl_vault | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| vendor_game_den | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| vendor_riverside_theater | qwen2.5:3b | 1 | 3 | 14.0 | 0 | 0 |
| vendor_greenleaf_pharmacy | qwen2.5:3b | 1 | 2 | 9.6 | 0 | 0 |
| vendor_summit_dental | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| vendor_wellness_clinic | qwen2.5:3b | 1 | 5 | 19.9 | 0 | 0 |
| vendor_clear_vision_optics | qwen2.5:3b | 1 | 2 | 10.5 | 0 | 0 |
| vendor_paper_trail_supply | qwen2.5:3b | 1 | 1 | 6.4 | 0 | 0 |
| vendor_desk_depot | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| vendor_print_hub | qwen2.5:3b | 1 | 1 | 6.5 | 0 | 0 |
| vendor_cable_depot | qwen2.5:3b | 1 | 4 | 16.7 | 0 | 0 |
| vendor_fix | qwen2.5:3b | 2 | 3 | 17.2 | 0 | 0 |
| category_groceries | qwen2.5:3b | 2 | 10 | 39.1 | 0 | 0 |
| category_dining | qwen2.5:3b | 2 | 6 | 24.9 | 0 | 0 |
| category_transport | qwen2.5:3b | 2 | 8 | 30.6 | 0 | 0 |
| category_utilities | qwen2.5:3b | 1 | 1 | 6.8 | 0 | 0 |
| category_rent | qwen2.5:3b | 2 | 10 | 38.9 | 0 | 0 |
| category_entertainment | qwen2.5:3b | 2 | 6 | 25.3 | 0 | 0 |
| category_health | qwen2.5:3b | 2 | 9 | 35.1 | 0 | 0 |
| category_office | qwen2.5:3b | 2 | 7 | 27.2 | 0 | 0 |
| category_fix | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| note_blank | qwen2.5:3b | 5 | 21 | 73.3 | 0 | 0 |
| note_monthly | qwen2.5:3b | 1 | 1 | 6.7 | 0 | 0 |
| note_reimbursable | qwen2.5:3b | 1 | 5 | 21.1 | 0 | 0 |
| note_shared_with_roommate | qwen2.5:3b | 2 | 8 | 31.8 | 0 | 0 |
| note_receipt_attached | qwen2.5:3b | 1 | 5 | 20.5 | 0 | 0 |
| note_paid_by_card | qwen2.5:3b | 2 | 10 | 38.9 | 0 | 0 |
| note_auto_pay | qwen2.5:3b | 1 | 4 | 17.1 | 0 | 0 |
| note_gift | qwen2.5:3b | 1 | 3 | 13.1 | 0 | 0 |
| dedup | qwen2.5:3b | 12 | 57 | 216.3 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| drop_junk | 1210 | 196 | 1.8% | 1.1% | ollama: 6 |
| amount | 9351 | 2856 | 15.9% | 13.5% | ollama: 15 |
| date | 11792 | 3396 | 19.8% | 15.8% | ollama: 15 |
| vendor_whole_harvest_market | 451 | 118 | 0.7% | 0.8% | ollama: 1 |
| vendor_corner_grocer | 557 | 232 | 1.0% | 1.3% | ollama: 1 |
| vendor_fresh_fields | 376 | 61 | 0.6% | 0.5% | ollama: 1 |
| vendor_daily_pantry | 505 | 184 | 0.9% | 1.0% | ollama: 1 |
| vendor_blue_fork_bistro | 459 | 114 | 0.7% | 0.7% | ollama: 1 |
| vendor_taco_lane | 0 | 0 | 0.0% | 0.0% | n/a |
| vendor_noodle_house | 443 | 121 | 0.7% | 0.8% | ollama: 1 |
| vendor_sunrise_diner | 453 | 116 | 0.7% | 0.7% | ollama: 1 |
| vendor_metro_transit | 443 | 117 | 0.7% | 0.7% | ollama: 1 |
| vendor_city_cab_co | 442 | 135 | 0.8% | 0.8% | ollama: 1 |
| vendor_rapid_rail | 380 | 56 | 0.6% | 0.5% | ollama: 1 |
| vendor_blue_line_scooters | 515 | 176 | 0.9% | 1.0% | ollama: 1 |
| vendor_northside_power | 0 | 0 | 0.0% | 0.0% | n/a |
| vendor_clearwater_utility | 0 | 0 | 0.0% | 0.0% | n/a |
| vendor_fiber_net | 0 | 0 | 0.0% | 0.0% | n/a |
| vendor_metro_gas | 373 | 59 | 0.6% | 0.5% | ollama: 1 |
| vendor_maple_court_apartments | 586 | 242 | 1.1% | 1.3% | ollama: 1 |
| vendor_riverside_lofts | 405 | 60 | 0.6% | 0.5% | ollama: 1 |
| vendor_oak_street_property | 559 | 231 | 1.0% | 1.3% | ollama: 1 |
| vendor_starlight_cinema | 449 | 119 | 0.7% | 0.7% | ollama: 1 |
| vendor_vinyl_vault | 0 | 0 | 0.0% | 0.0% | n/a |
| vendor_game_den | 0 | 0 | 0.0% | 0.0% | n/a |
| vendor_riverside_theater | 515 | 182 | 0.9% | 1.0% | ollama: 1 |
| vendor_greenleaf_pharmacy | 450 | 105 | 0.7% | 0.7% | ollama: 1 |
| vendor_summit_dental | 0 | 0 | 0.0% | 0.0% | n/a |
| vendor_wellness_clinic | 618 | 272 | 1.2% | 1.5% | ollama: 1 |
| vendor_clear_vision_optics | 462 | 123 | 0.8% | 0.8% | ollama: 1 |
| vendor_paper_trail_supply | 389 | 56 | 0.6% | 0.5% | ollama: 1 |
| vendor_desk_depot | 0 | 0 | 0.0% | 0.0% | n/a |
| vendor_print_hub | 373 | 59 | 0.6% | 0.5% | ollama: 1 |
| vendor_cable_depot | 554 | 225 | 1.0% | 1.2% | ollama: 1 |
| vendor_fix | 915 | 238 | 1.5% | 1.3% | ollama: 2 |
| category_groceries | 1291 | 590 | 2.5% | 2.9% | ollama: 2 |
| category_dining | 1053 | 359 | 1.8% | 1.8% | ollama: 2 |
| category_transport | 1141 | 462 | 2.1% | 2.3% | ollama: 2 |
| category_utilities | 402 | 59 | 0.6% | 0.5% | ollama: 1 |
| category_rent | 1271 | 589 | 2.4% | 2.9% | ollama: 2 |
| category_entertainment | 1066 | 364 | 1.9% | 1.9% | ollama: 2 |
| category_health | 1206 | 527 | 2.3% | 2.6% | ollama: 2 |
| category_office | 1076 | 396 | 1.9% | 2.0% | ollama: 2 |
| category_fix | 0 | 0 | 0.0% | 0.0% | n/a |
| note_blank | 2567 | 1180 | 4.9% | 5.4% | ollama: 5 |
| note_monthly | 354 | 68 | 0.5% | 0.5% | ollama: 1 |
| note_reimbursable | 625 | 303 | 1.2% | 1.6% | ollama: 1 |
| note_shared_with_roommate | 1112 | 484 | 2.1% | 2.3% | ollama: 2 |
| note_receipt_attached | 597 | 293 | 1.2% | 1.5% | ollama: 1 |
| note_paid_by_card | 1225 | 594 | 2.4% | 2.9% | ollama: 2 |
| note_auto_pay | 540 | 237 | 1.0% | 1.3% | ollama: 1 |
| note_gift | 466 | 173 | 0.8% | 1.0% | ollama: 1 |
| dedup | 6592 | 3608 | 13.3% | 15.9% | ollama: 12 |

Most request time: **dedup** (15.9%). Most tokens: **date** (19.8%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 53226
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=experiments/route-3b-dropall.yml SEED=20261120 PRESET=medium ROWS=50 make fight`. Messy file sha256 `f244b6558da5`. Team file sha256 `3a16cc58a9f1`, stock `13571dac3037`.
