# STAT 20 Week 15 solutions (Observational Studies, Matching, Sensitivity, Impromptu Science)
library(tidyverse)
clinic_obs <- read_csv("data/clinic_observational.csv", show_col_types = FALSE)
mentorship <- read_csv("data/mentorship_match.csv", show_col_types = FALSE)
study_obs <- read_csv("data/study_habits_obs.csv", show_col_types = FALSE)

# --- w1a ---
clinic_naive <- mean(clinic_obs$recovery_score[clinic_obs$clinic_visit == 1]) -
  mean(clinic_obs$recovery_score[clinic_obs$clinic_visit == 0])
clinic_naive

clinic_strata <- clinic_obs |>
  group_by(severity, clinic_visit) |>
  summarize(n = n(), mean_rec = mean(recovery_score))
clinic_strata

clinic_cs <- clinic_obs |> filter(age <= 65)
cs_tab <- clinic_cs |>
  group_by(severity, clinic_visit) |>
  summarize(n = n(), mean_rec = mean(recovery_score))

d_mild <- cs_tab$mean_rec[2] - cs_tab$mean_rec[1]
d_mod  <- cs_tab$mean_rec[4] - cs_tab$mean_rec[3]
d_sev  <- cs_tab$mean_rec[6] - cs_tab$mean_rec[5]
nt_vec <- c(cs_tab$n[2], cs_tab$n[4], cs_tab$n[6])
clinic_cs_att <- sum(nt_vec * c(d_mild, d_mod, d_sev)) / sum(nt_vec)
clinic_cs_att

# --- w1b ---
calc_smd <- function(x_t, x_c) {
  (mean(x_t) - mean(x_c)) / sqrt(0.5 * (var(x_t) + var(x_c)))
}

smd_age <- calc_smd(clinic_obs$age[clinic_obs$clinic_visit == 1],
                    clinic_obs$age[clinic_obs$clinic_visit == 0])
severe_flag <- clinic_obs |>
  mutate(severe = ifelse(test = severity == "Severe", yes = 1, no = 0))
smd_severe <- calc_smd(severe_flag$severe[severe_flag$clinic_visit == 1],
                       severe_flag$severe[severe_flag$clinic_visit == 0])
c(smd_age = smd_age, smd_severe = smd_severe)

m_clinic_cs <- lm(recovery_score ~ clinic_visit + severity + age, data = clinic_cs)
coef(m_clinic_cs)

# --- w2a ---
ment_naive <- mean(mentorship$term_gpa[mentorship$mentorship == 1]) -
  mean(mentorship$term_gpa[mentorship$mentorship == 0])
ment_naive

smd_gpa_pre <- calc_smd(mentorship$prior_gpa[mentorship$mentorship == 1],
                        mentorship$prior_gpa[mentorship$mentorship == 0])
smd_fg_pre <- calc_smd(mentorship$first_gen[mentorship$mentorship == 1],
                       mentorship$first_gen[mentorship$mentorship == 0])
smd_units_pre <- calc_smd(mentorship$units_enrolled[mentorship$mentorship == 1],
                          mentorship$units_enrolled[mentorship$mentorship == 0])
c(gpa = smd_gpa_pre, first_gen = smd_fg_pre, units = smd_units_pre)

# --- w2b ---
treated_df <- mentorship |> filter(mentorship == 1) |> arrange(pair)
matched_c <- mentorship |> filter(mentorship == 0, !is.na(pair)) |> arrange(pair)

smd_gpa_post <- calc_smd(treated_df$prior_gpa, matched_c$prior_gpa)
smd_fg_post <- calc_smd(treated_df$first_gen, matched_c$first_gen)
smd_units_post <- calc_smd(treated_df$units_enrolled, matched_c$units_enrolled)
c(gpa = smd_gpa_post, first_gen = smd_fg_post, units = smd_units_post)

matched_att <- mean(treated_df$term_gpa - matched_c$term_gpa)
matched_att

# --- w3a ---
m_ment_pre <- lm(term_gpa ~ mentorship + prior_gpa + first_gen + units_enrolled, data = mentorship)
m_ment_post <- lm(term_gpa ~ mentorship + prior_gpa + first_gen + units_enrolled + office_hours, data = mentorship)
c(pre_only = coef(m_ment_pre)["mentorship"],
  with_post = coef(m_ment_post)["mentorship"])

# --- w3b ---
delta_p <- 0.25
gammas <- c(0, 0.4, 0.8, 1.2, 1.6)
att_adj <- matched_att - gammas * delta_p
gamma_star <- matched_att / delta_p
list(att_adj = att_adj, gamma_star = gamma_star)

# --- w4 ---
t_min <- min(study_obs$prior_score[study_obs$dropin_lab == 1])
t_max <- max(study_obs$prior_score[study_obs$dropin_lab == 1])
study_cs <- study_obs |> filter(prior_score >= t_min, prior_score <= t_max)
m_study_cs <- lm(final_score ~ dropin_lab + prior_score + job_hours, data = study_cs)
lab_est <- coef(m_study_cs)["dropin_lab"]
lab_est
