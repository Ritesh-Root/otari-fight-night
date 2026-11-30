# Evidence cards (not the submission)

The submitted cards are `../seed-*.md`: `team.yml` at sha `c17cc91a9169`, all passing `check-card`.
These are the earlier and ablation fights that SUBMISSION.md section 2 cites. Names are
`<team>-<commit>-seed<N>`; each card's own header and stage table say exactly which team file it
ran. All ran with `ROWS=50 PRESET=medium` on GitHub Actions runners (4 vCPU, 16 GB, CPU only).

| Name | What it shows |
|---|---|
| `route-1.5b-cbdb8c8` vs `route-3b-cbdb8c8` | Same routed team, only the model tag differs: 1.5B vs 3B. |
| `route-3b-cbdb8c8` → `route-3b-9b73cf2-b2` → `../seed-*` (bcd6cf0) | The probe-driven prompt fixes, in order. |
| `route-3b-9b73cf2-b2` vs `route-3b-9b73cf2-b4` | Amount and date at batch 2 vs batch 4. |
| `locks-3b-bcd6cf0` | One lookup stage per column instead of the vendor, category and note routes (it also differs in batch sizes; see SUBMISSION.md). |
| `route-3b-dropall-bcd6cf0` | The dedup alternative we did not submit: every row `drop: true`. |
