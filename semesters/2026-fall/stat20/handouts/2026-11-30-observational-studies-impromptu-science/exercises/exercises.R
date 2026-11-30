# STAT 20 Week 15 exercises (Observational Studies, Matching, Sensitivity, Impromptu Science)
library(tidyverse)
clinic_obs <- read_csv("data/clinic_observational.csv", show_col_types = FALSE)
mentorship <- read_csv("data/mentorship_match.csv", show_col_types = FALSE)
study_obs <- read_csv("data/study_habits_obs.csv", show_col_types = FALSE)

# --- w1a ---
# Compute naive difference clinic_naive (treated minus control), stratified summary clinic_strata,
# common-support subset clinic_cs (age <= 65), and common-support stratified ATT clinic_cs_att.
clinic_naive <- with(clinic_obs,
  mean(recovery_score[clinic_visit == 1]) - mean(recovery_score[clinic_visit == 0]))
clinic_naive

clinic_strata <- clinic_obs |>
  group_by(___, ___) |>
  summarize(n = n(), mean_rec = ___)
clinic_strata

clinic_cs <- clinic_obs |> filter(___)
cs_tab <- clinic_cs |>
  group_by(severity, clinic_visit) |>
  summarize(n = n(), mean_rec = mean(recovery_score))

# Treated-weighted average of within-stratum differences on common support:
# (Mild diff * nt_mild + Moderate diff * nt_mod + Severe diff * nt_sev) / sum(nt)
clinic_cs_att <- ___
clinic_cs_att

# --- w1b ---
# Write calc_smd(x_t, x_c) using pooled sample variance, compute pre-adjustment SMDs
# smd_age and smd_severe, and fit m_clinic_cs on clinic_cs (recovery_score ~ clinic_visit + severity + age).
calc_smd <- function(x_t, x_c) {
  ___
}

smd_age <- calc_smd(clinic_obs$age[clinic_obs$clinic_visit == 1],
                    clinic_obs$age[clinic_obs$clinic_visit == 0])
smd_severe <- calc_smd(as.numeric(clinic_obs$severity[clinic_obs$clinic_visit == 1] == "Severe"),
                       as.numeric(clinic_obs$severity[clinic_obs$clinic_visit == 0] == "Severe"))
c(smd_age = smd_age, smd_severe = smd_severe)

m_clinic_cs <- lm(___, data = clinic_cs)
coef(m_clinic_cs)

# --- w2a ---
# On mentorship, compute naive difference ment_naive and pre-matching SMDs:
# smd_gpa_pre, smd_fg_pre, smd_units_pre.
ment_naive <- with(mentorship,
  mean(term_gpa[mentorship == 1]) - mean(term_gpa[mentorship == 0]))
ment_naive

smd_gpa_pre <- calc_smd(mentorship$prior_gpa[mentorship$mentorship == 1],
                        mentorship$prior_gpa[mentorship$mentorship == 0])
smd_fg_pre <- ___
smd_units_pre <- ___
c(gpa = smd_gpa_pre, first_gen = smd_fg_pre, units = smd_units_pre)

# --- w2b ---
# Perform 1-to-1 nearest-neighbor matching without replacement on prior_gpa within first_gen.
# Save aligned control rows as matched_c, post-matching SMDs (smd_gpa_post, smd_fg_post, smd_units_post),
# and matched_att.
treated_df <- mentorship |> filter(mentorship == 1)
control_df <- mentorship |> filter(mentorship == 0)
used_ids <- character(0)
matched_c_ids <- character(nrow(treated_df))
for (i in seq_len(nrow(treated_df))) {
  cands <- control_df[control_df$first_gen == treated_df$first_gen[i] &
                        !(control_df$student_id %in% used_ids), ]
  best_idx <- which.min(___)
  matched_c_ids[i] <- cands$student_id[best_idx]
  used_ids <- c(used_ids, matched_c_ids[i])
}
matched_c <- control_df[match(matched_c_ids, control_df$student_id), ]

smd_gpa_post <- calc_smd(treated_df$prior_gpa, matched_c$prior_gpa)
smd_fg_post <- calc_smd(treated_df$first_gen, matched_c$first_gen)
smd_units_post <- calc_smd(treated_df$units_enrolled, matched_c$units_enrolled)
c(gpa = smd_gpa_post, first_gen = smd_fg_post, units = smd_units_post)

matched_att <- ___
matched_att

# --- w3a ---
# Post-treatment mediator trap: fit m_ment_pre (excluding office_hours) and
# m_ment_post (wrongly including post-treatment office_hours).
m_ment_pre <- lm(term_gpa ~ mentorship + prior_gpa + first_gen + units_enrolled, data = mentorship)
m_ment_post <- lm(___, data = mentorship)
c(pre_only = unname(coef(m_ment_pre)["mentorship"]),
  with_post = unname(coef(m_ment_post)["mentorship"]))

# --- w3b ---
# Omitted binary confounder sensitivity check with delta_p = 0.25 and gammas = c(0, 0.4, 0.8, 1.2, 1.6).
# Compute att_adj = matched_att - gammas * delta_p and tipping-point gamma_star.
delta_p <- 0.25
gammas <- c(0, 0.4, 0.8, 1.2, 1.6)
att_adj <- ___
gamma_star <- ___
list(att_adj = att_adj, gamma_star = gamma_star)

# --- w4 ---
# Independent transfer (study_obs: 50 simulated student records).
# Estimate the causal effect of dropin_lab on final_score accounting for pre-treatment confounding
# and common support, and assign your scalar result to lab_est.
lab_est <- ___
lab_est
