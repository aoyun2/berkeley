# Grader for the Stat 20 final-review R exercises.
# The browser page (WebR) and the offline tests.R both load this file, so a
# check means the same thing in both places. Students never see or call it.
#
# .grade(stu, sol, setup, fixtures, targets, tol, check) runs the student code
# and the reference solution in fresh environments built from `setup`, then
# compares every object named in `targets`. Each fixture is extra R code run
# after the setup that changes the data; the comparison is repeated on it, so
# typing the numbers in instead of computing them fails. `check` is extra R
# code evaluated with the student's objects in scope and the reference
# environment as `ref`; it returns a character vector of problems. .grade
# returns a character vector: empty means every check passed.

.new_env <- function(setup, fixture = "") {
  env <- new.env(parent = globalenv())
  for (code in setup) if (nzchar(code)) eval(parse(text = code), envir = env)
  if (length(fixture) && nzchar(fixture)) eval(parse(text = fixture), envir = env)
  env
}

.quiet_run <- function(code, env) {
  tryCatch({
    utils::capture.output(suppressWarnings(suppressMessages(
      eval(parse(text = code), envir = env))))
    NULL
  }, error = function(e) conditionMessage(e))
}

.show <- function(x) {
  if (is.data.frame(x)) return(paste0("a table with ", nrow(x), " rows"))
  if (is.factor(x)) x <- as.character(x)
  if (is.numeric(x)) x <- signif(as.vector(x), 4)
  if (length(x) > 6) return(paste0(paste(head(x, 6), collapse = ", "), ", ..."))
  if (is.character(x)) return(paste0('"', x, '"', collapse = ", "))
  paste(x, collapse = ", ")
}

.close <- function(a, b, tol) {
  if (length(a) != length(b)) return(FALSE)
  if (any(is.na(a) != is.na(b))) return(FALSE)
  ok <- !is.na(b)
  all(abs(a[ok] - b[ok]) <= tol + 1e-8 * abs(b[ok]))
}

.compare <- function(s, r, nm, tol) {
  if (inherits(r, c("lm", "glm"))) {
    if (!inherits(s, class(r)[1])) return(sprintf("`%s` should be a model fitted with %s().", nm, class(r)[1]))
    cs <- coef(s); cr <- coef(r)
    if (!setequal(names(cs), names(cr)))
      return(sprintf("`%s` should have the coefficients %s; yours has %s.", nm,
                     paste(names(cr), collapse = ", "), paste(names(cs), collapse = ", ")))
    if (!.close(cs[names(cr)], cr, max(tol, 1e-6)))
      return(sprintf("`%s` has the right terms but different coefficients: check the data and the formula.", nm))
    return(NULL)
  }
  if (is.data.frame(r)) {
    if (!is.data.frame(s)) return(sprintf("`%s` should be a table (a data frame).", nm))
    s <- as.data.frame(s); r <- as.data.frame(r)
    miss <- setdiff(names(r), names(s))
    if (length(miss)) return(sprintf("`%s` should have the column%s %s.", nm,
                                     if (length(miss) > 1) "s" else "", paste(miss, collapse = ", ")))
    if (nrow(s) != nrow(r)) return(sprintf("`%s` should have %d row%s; yours has %d.", nm, nrow(r),
                                           if (nrow(r) == 1) "" else "s", nrow(s)))
    for (col in names(r)) {
      a <- s[[col]]; b <- r[[col]]
      if (is.numeric(b) || is.logical(b)) {
        if (!(is.numeric(a) || is.logical(a)) || !.close(as.double(a), as.double(b), tol))
          return(sprintf("Column `%s` of `%s` should be %s; yours is %s.", col, nm, .show(b), .show(a)))
      } else if (!identical(as.character(a), as.character(b))) {
        return(sprintf("Column `%s` of `%s` should be %s (in this order); yours is %s.", col, nm, .show(b), .show(a)))
      }
    }
    return(NULL)
  }
  if (is.numeric(r) || is.logical(r)) {
    if (!(is.numeric(s) || is.logical(s))) return(sprintf("`%s` should be a number; yours is %s.", nm, class(s)[1]))
    if (!.close(as.double(as.vector(s)), as.double(as.vector(r)), tol))
      return(sprintf("`%s` should be %s; yours is %s.", nm, .show(r), .show(s)))
    return(NULL)
  }
  if (is.character(r) || is.factor(r)) {
    if (!identical(as.character(s), as.character(r)))
      return(sprintf("`%s` should be %s; yours is %s.", nm, .show(r), .show(s)))
    return(NULL)
  }
  NULL
}

# Plot helpers for `check` code.
.geoms <- function(p) unname(vapply(p$layers, function(l) class(l$geom)[1], ""))
.aes_of <- function(p, a) {
  maps <- c(list(p$mapping), lapply(p$layers, function(l) l$mapping))
  for (m in maps) if (!is.null(m[[a]])) return(rlang::as_label(m[[a]]))
  NA_character_
}

.grade <- function(stu, sol, setup, fixtures, targets, tol, check) {
  runs <- c("", fixtures[nzchar(fixtures)])
  for (i in seq_along(runs)) {
    where <- if (i == 1) "" else "On a second dataset with the same columns and different values: "
    se <- .new_env(setup, runs[i])
    re <- .new_env(setup, runs[i])
    err <- .quiet_run(stu, se)
    if (!is.null(err)) return(paste0(where, "your code stopped with an error: ", err))
    rerr <- .quiet_run(sol, re)
    if (!is.null(rerr)) return(paste0("The reference solution failed (please report this): ", rerr))
    msgs <- character(0)
    for (nm in targets[nzchar(targets)]) {
      if (!exists(nm, envir = se, inherits = FALSE)) {
        msgs <- c(msgs, sprintf("Create an object named `%s`.", nm))
        next
      }
      m <- .compare(get(nm, envir = se), get(nm, envir = re), nm, tol)
      if (!is.null(m)) msgs <- c(msgs, paste0(where, m))
    }
    if (!length(msgs) && nzchar(check)) {
      ce <- new.env(parent = se)
      assign("ref", re, envir = ce)
      out <- tryCatch(eval(parse(text = check), envir = ce),
                      error = function(e) paste0("Check could not inspect your objects: ", conditionMessage(e)))
      out <- as.character(out[nzchar(out)])
      if (length(out)) msgs <- c(msgs, paste0(where, out))
    }
    if (length(msgs)) return(msgs)
  }
  character(0)
}
