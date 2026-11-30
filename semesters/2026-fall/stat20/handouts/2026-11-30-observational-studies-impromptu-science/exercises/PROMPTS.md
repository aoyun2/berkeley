# Week 15 Prompts, Data Notes, and Self-Review Criteria

1. **Case Study 1 (`clinic_observational.csv`, simulated, n = 72):**
   - `Q1.1`: Why does the naive difference (`-3.11`) reverse inside every `severity` stratum (`Mild` `+6.31`, `Moderate` `+6.99`, `Severe` `+1.78` overall / `+5.19` on common support)?
   - `Q1.2`: Control ages span `25` to `63`, while six `Severe` treated patients span `73` to `81`. Which identification assumption fails above age `65`, and why must we trim or restrict claims to common support?
   - Code `w1a`, `w1b`: assign `clinic_naive`, `clinic_strata`, `clinic_cs`, `clinic_cs_att` (`+6.20`), `calc_smd`, `smd_age` (`+0.877`), `smd_severe` (`+0.579`), and `m_clinic_cs` (`clinic_visit` slope `+6.576`).

2. **Case Study 2 (`mentorship_match.csv`, simulated, n = 32: 12 treated, 20 control):**
   - `Q2.1`: Why does matching evaluate balance using `|SMD| < 0.1` and Love plots instead of two-sample $p$-values?
   - `Q2.2`: Before matching, `prior_gpa` (`SMD = -0.854`), `units_enrolled` (`SMD = -0.696`), and `first_gen` (`SMD = +0.332`) differ sharply across groups; after 1-to-1 matching without replacement inside `first_gen`, all three SMDs drop below `0.1` (`-0.003`, `-0.057`, `0.000`). Why does the matched ATT target the treated group instead of all 32 students?
   - Code `w2a`, `w2b`: compute `ment_naive` (`-0.047`), pre-matching SMDs, `matched_c` (12 unique matched controls), post-matching SMDs, and `matched_att` (`+0.3275`).

3. **Case Study 3 (`mentorship_match.csv`, Post-Treatment Traps & Sensitivity Analysis):**
   - `Q3.1`: Explain why adding `office_hours` (measured after enrollment) drops the estimated mentorship coefficient from `+0.326` to `+0.197`, and why post-treatment mediators and colliders must be excluded.
   - `Q3.2`: Interpret the sensitivity tipping point `gamma_star = 1.31` GPA points at prevalence gap `delta_p = 0.25`.
   - Code `w3a`, `w3b`: fit `m_ment_pre`, `m_ment_post`, and compute `att_adj` across `gammas` and `gamma_star`.

4. **Case Study 4 — Independent Transfer (`study_habits_obs.csv`, simulated, n = 50):**
   - Code `w4`: Estimate the effect of `dropin_lab` on `final_score` accounting for pre-treatment confounding (`prior_score`, `job_hours`) and common support (`prior_score` in `[50.1, 81.9]`), assigning the scalar result to `lab_est` (expected ~ `+4.2` to `+5.0`).
   - Self-review: Apply the four-question Impromptu Science framework: state the causal estimand, trace self-selection and the 8 high-scoring non-overlapping controls (`prior_score >= 90`), explain why the naive `-2.01` estimate fails, and name one unmeasured confounder that could still bias `lab_est`.
