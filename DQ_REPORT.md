# Data Quality Report

## Scope and method

- Source: `staff.csv` (296 data rows; file line numbers start at 2), `units.csv`, specification `DATA_DICTIONARY.md`.
- Date basis: as-of `2026-09-01`; stale `updated_at` means strictly earlier than `2024-09-01`.
- Score per metric: `100 × (N − unique rows with at least one violation in that metric) / N`, where `N=296`.
- Target threshold: zero violating rows. The dictionary defines formats and date cutoff but no overall score threshold; zero is this report's operational target, not an ISO-mandated grade.
- Empty required fields and placeholders are Completeness findings. Empty optional fields are allowed; non-empty placeholders are Completeness findings. These values are excluded from format/reference checks to avoid double counting.

## Metric summary

| Metric | Definition / fields | Violating rows | Score | Target / rating |
|---|---|---:|---:|---|
| Uniqueness | Exact full-row duplicate; `staff_id` reused for different surname/firstname | 10 | 96.6% | 0 / Remediation needed |
| Completeness | Required fields missing or placeholder; placeholder in optional fields | 17 | 94.3% | 0 / Remediation needed |
| Validity | ID, email, phone, room, date formats; hire date <= as-of | 14 | 95.3% | 0 / Remediation needed |
| Consistency | Cyrillic name characters, extra spaces, controlled job-title/education lists | 18 | 93.9% | 0 / Remediation needed |
| Accuracy | Exact `unit_id → unit_name` reference match | 5 | 98.3% | 0 / Remediation needed |
| Timeliness | `updated_at < 2024-09-01` | 8 | 97.3% | 0 / Remediation needed |

## Rule findings and remediation

| Rule | Count | Example / affected file rows | Where to fix | Reason |
|---|---:|---|---|---|
| U1 — exact duplicate full row | 6 | 104, 165, 227, 242, 275, 292 | Source system or import/export pipeline | Same entity row is duplicated |
| U2 — staff ID assigned to different names | 4 | 117, 144, 238, 241 | Staff master record / source system | An identifier must not represent multiple people |
| C1 — required field missing/placeholder; optional placeholder | 17 | 29, 53, 56, 66, 69, 85, 91, 94, 105, 141, 143, 152, 160, 199, 219, 233, 259 | Source form/export; portal required-field and placeholder validation | Required data is absent; optional blanks remain allowed |
| V2 — email format | 9 | 20, 72, 97, 113, 125, 151, 163, 243, 270 | Portal validation / source email field | One email must follow `local@domain.tld` |
| V5 — date format or impossible date | 3 | 58, 147, 295 | Source date input / export normalization | Dates must be real `YYYY-MM-DD` dates |
| V6 — hire date after as-of | 2 | 46, 274 | HR source record | Hire date cannot be after `2026-09-01` |
| C2 — extra whitespace in names | 7 | 38, 55, 100, 102, 172, 218, 288 | Entry form / source name normalization | Spec prohibits leading, trailing, and repeated internal spaces |
| C3 — Latin or disallowed characters in names | 6 | 14, 74, 99, 118, 186, 262 | Entry form / source record | Names must contain Cyrillic letters and optional hyphen only |
| C4 — job title outside controlled list | 0 | None | Dropdown/master list preventive control | All supplied values match the controlled list |
| C5 — education outside controlled list | 5 | 76, 122, 130, 182, 225 | Dropdown/master list / source record | Education must be exactly one of the three dictionary values |
| A1 — unit ID absent from reference | 0 | None | Reference-table constraint preventive control | All supplied unit IDs exist in `units.csv` |
| A2 — unit name mismatches reference | 5 | 36, 121, 149, 194, 231 | Source unit mapping / export join | Unit name must exactly match the ID's reference value |
| T1 — update older than cutoff | 8 | 16, 21, 30, 191, 192, 256, 261, 282 | Source update workflow | Refresh stale records at their authoritative source |

## Interpretation and limitations

Corrections should be made at the source system where possible, then propagated to exports and portals. Do not repair the supplied `staff.csv` or `units.csv` in place; this exercise detects defects rather than changing the fixture. The report counts rows, not individual rule hits, in each metric score. The full command output is `results/check_staff.txt`.

## K-anonymity and disclosure risk

For quasi-identifiers `(unit_id, job_title, education)`, the 296 rows produce 142 distinct combinations. There are 61 rows whose combination occurs once (`k=1`). Example singleton: file row 5 has `(U08, Менежер, Магистр)`; the combination `(U10, Ахлах мэргэжилтэн, Магистр)` occurs 5 times. Removing names and email addresses alone does not remove linkage risk. Generalize or suppress rare unit/title/education combinations and re-evaluate the groups before any disclosure; this calculation does not prove anonymity against other datasets.

## AI comparison

The current review compares the dictionary-derived U2, C1, V2, A2, and T1 rules against the implementation. All five produced zero findings in the first ten rows, so no issue can be inferred from that sample alone. Rule recommendations, differences, model metadata, and the lack of an earlier raw transcript are recorded in `prompts/ajil5.md`.
