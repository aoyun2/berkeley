# STAT 20 Fall 2026 final review: R exercises.
# Questions, starter code and answers come from the Stat 20 Fall 2026 extras
# (https://stat20.berkeley.edu/fall-2026/extras/), licensed CC BY 4.0.
# Each exercise is one block. Check every block with:  Rscript tests.R ../solutions/solutions.R
# Blocks that share a setup run in the same environment, as on the course page.


##############################################################################
# Coding basics  (https://stat20.berkeley.edu/fall-2026/extras/coding-basics.html)
##############################################################################

# ==== coding-basics-1 [extra_coding_basics] ====
# Exercise 4
# Write one line of R code that computes the number of minutes in 3.5 hours.
3.5 * 60

# ==== coding-basics-2 [extra_coding_basics] ====
# Exercise 5
# Write one line of R code that computes the natural log of 100. Hint: the ln
# function takes the natural log (log base \(e\) )
log(100)

# ==== coding-basics-3 [extra_coding_basics] ====
# Exercise 6
# Now compute the log base 10 of 100. There are two solutions, try to guess
# and figure it out.
log10(100)

# ==== coding-basics-4 [extra_coding_basics] ====
# Exercise 13
# Write code that stores the value 1800 in an object named rent , then stores
# five times this value semester_rent .
rent <- 1800
semester_rent <- rent * 5

# ==== coding-basics-5 [extra_coding_basics] ====
# Exercise 23
# Write one line of code that simultaneously calculates the square root of
# each of these numbers: 16, 25, and 36.
sqrt(c(16, 25, 36))

# ==== coding-basics-6 [extra_coding_basics] ====
# Exercise 27
# Create a data frame called pets that has information about three different
# pets: a 4-year-old cat named Milo, a 2-year-old dog named Luna, and a
# 7-year-old cat named Nori. We’ve written some of it for you, just fill in
# the blanks. It may help think about what the final dataframe will look like.
pets <- data.frame(
  name = c("Milo", "Luna", "Nori"),
  age = c(4, 2, 7),
  species = c("cat", "dog", "cat")
)

# ==== coding-basics-7 [extra_coding_basics] ====
# Exercise 30
# Write code to create this data frame.
# Make city and weather character vectors and temperature numeric.
city <- c("Berkeley", "Oakland", "Richmond")
temperature <- c(64, 67, 63)
weather <- c("cloudy", "sunny", "foggy")

weather_df <- data.frame(city, temperature, weather)

# ==== coding-basics-8 [extra_coding_basics] ====
# Exercise 32
# Write code to create this data frame with an ordered factor for year .
students <- data.frame(
  name = c("Leia", "Luke", "Han", "Lando"),
  height = c(160, 170, 182, 178),
  year = factor(
    c("sophomore", "freshman", "senior", "junior"),
    levels = c("freshman", "sophomore", "junior", "senior"),
    ordered = TRUE
  )
)

# ==== coding-basics-9 [extra_coding_basics] ====
# Exercise 38
# Write two lines of code that store c(3, 6, 9) in values and then print the
# mean to the console.
values <- c(3, 6, 9)
mean(values)

# ==== coding-basics-10 [extra_coding_basics] ====
# Exercise 39
# Write two lines of code that store c(3, 6, 9) in values and store the mean
# in values_mean without printing the mean.
values <- c(3, 6, 9)
values_mean <- mean(values)

# ==== coding-basics-11 [extra_coding_basics] ====
# Programmers constantly write their own functions to perform repetitive tasks
# and generally make their work more readable.
# The examples below won’t seem very useful yet, but we wanted to expose it to
# the idea. You might find great use for them later.
# Here’s an example (trivial) function that adds two numbers. Read the cell,
# then run it, then we’ll explain.
spread <- function(x, y, z) {
  low = min(x, y, z)
  high = max(x, y, z)
  return(high - low)
}

# ==== coding-basics-12 [extra_coding_basics] ====
# total <- a + b defines a new variable as the sum of a and b
# return(total) says “this is my return value - send that back to whoever
# called me”
# } indicates the function is over.
# Below are a few other example function definitions:


# ==== coding-basics-13 [extra_coding_basics] ====
# Here we made the function a little more condensed. We put the math right
# inside the return statement. But the idea is the same.


# ==== coding-basics-14 [extra_coding_basics] ====
# This is a function that takes zero arguments! But we still have to write
# function() (empty parentheses) both in defining the function and in calling
# it later ( sayhi() )
# Exercise 42
# Write a function called spread that takes three arguments (all assumed to be
# numbers) and returns the difference between the largest and smallest number.
# The native R functions max and min may be helpful….
# To clarify, calling spread(3, 5, 7) should return 4


##############################################################################
# Summarization and coding  (https://stat20.berkeley.edu/fall-2026/extras/summarization_code.html)
##############################################################################

# ---- setup extra_summarization ----
library(tidyverse)

# ==== summarization-code-1 [extra_summarization] ====
# The msleep data frame comes with ggplot2 (and is loaded with the tidyverse
# ).
# 1. Meet the data. Open the help page for msleep . Identify the unit of
# observation—that is, what a single row represents—and briefly summarize the
# kinds of data recorded. Then inspect the data frame itself.


# ==== summarization-code-2 [extra_summarization] ====
# 2. One categorical variable. Make a basic bar plot of vore , which records
# eating behavior. Which category is most common among species with a recorded
# value? Note how missing values appear.


# ==== summarization-code-3 [extra_summarization] ====
# 3. One numerical variable. Make a histogram of sleep_total using a bin width
# of 2 hours. Describe its shape, center, and spread.


# ==== summarization-code-4 [extra_summarization] ====
# 4. Numerical by categorical. Use violin plots to compare the distribution of
# sleep_total across levels of vore . Put vore on the y-axis.


# ==== summarization-code-5 [extra_summarization] ====
# 6. Two categorical variables. Make a normalized bar plot with vore on the
# x-axis and conservation mapped to fill.


# ==== summarization-code-6 [extra_summarization] ====
# The diamonds data frame also comes with ggplot2 .
# 1. Meet the data. Open the help page for diamonds . Identify the unit of
# observation—what a single row represents—and summarize the kinds of
# measurements recorded. Then display the data frame itself.


# ==== summarization-code-7 [extra_summarization] ====
# 2. One categorical variable. Make a basic bar plot of clarity . Are the
# levels displayed in a meaningful order? Use the description of clarity on
# the dataset’s help page to help answer.


# ==== summarization-code-8 [extra_summarization] ====
# 3. One numerical variable. Make a density plot of price . Describe its
# modality and skew.


# ==== summarization-code-9 [extra_summarization] ====
# 4. Numerical by categorical. Use boxplots to compare price across levels of
# cut . Put cut on the y-axis.


# ==== summarization-code-10 [extra_summarization] ====
# 6. Two categorical variables. Make a normalized bar plot with color on the
# x-axis and cut mapped to fill. Explain what the chart conditions on.


# ==== summarization-code-11 [extra_summarization] ====
# ToothGrowth is a dataset built into R. The variable dose uses numbers, but
# those numbers identify three experimental dose groups. For plotting
# categories, use factor(dose) .
# 1. Meet the data. Open the help page for ToothGrowth . Identify the unit of
# observation—what a single row represents—and summarize the experiment and
# its variables. Inspect the data frame.


# ==== summarization-code-12 [extra_summarization] ====
# 2. One categorical variable. Make a basic bar plot of the dose groups. Map
# factor(dose) to the x-axis. How many observations are in each group?


# ==== summarization-code-13 [extra_summarization] ====
# 3. One numerical variable. Make a dot plot of tooth length len . Choose a
# reasonable binwidth , trying several values if needed.


# ==== summarization-code-14 [extra_summarization] ====
# 4. Numerical by categorical. Use violin plots to compare len across the
# three dose groups.


# ==== summarization-code-15 [extra_summarization] ====
# 6. Two categorical variables. Make a dodged bar plot comparing supp across
# dose groups. Then decide whether a normalized plot would lead to the same
# conclusion.


# ==== summarization-code-16 [extra_summarization] ====
# mtcars is built into R. Treat cyl and am as categorical by wrapping them in
# factor() when plotting. For am , 0 means automatic and 1 means manual.
# 1. Meet the data. Open the help page for mtcars . Identify the unit of
# observation—what a single row represents—and summarize the kinds of
# automobile characteristics recorded. Inspect the data.


# ==== summarization-code-17 [extra_summarization] ====
# 2. One categorical variable. Make a basic bar plot of the number of cars
# with 4, 6, and 8 cylinders.


# ==== summarization-code-18 [extra_summarization] ====
# 3. One numerical variable. Make a histogram of fuel economy mpg . Select a
# bin width that reveals the overall shape without too much noise.


# ==== summarization-code-19 [extra_summarization] ====
# 4. Numerical by categorical. Use boxplots to compare mpg across cylinder
# groups.


# ==== summarization-code-20 [extra_summarization] ====
# 6. Two categorical variables. Make a normalized bar plot with cylinder group
# on the x-axis and transmission type am mapped to fill.


# ==== summarization-code-21 [extra_summarization] ====
# CO2 is built into R. It contains repeated measurements: the same plant
# appears in multiple rows at different carbon dioxide concentrations.
# 1. Meet the data. Open the help page for CO2 . Identify the unit of
# observation—what a single row represents—and summarize the experiment and
# variables. Be more precise than saying that one row is “a plant.”


# ==== summarization-code-22 [extra_summarization] ====
# 2. One categorical variable. Make a basic bar plot of Treatment . What do
# the bar heights count, and why are they not counts of distinct plants?


# ==== summarization-code-23 [extra_summarization] ====
# 3. One numerical variable. Make a density plot of uptake . Describe its
# shape and approximate range.


# ==== summarization-code-24 [extra_summarization] ====
# 4. Numerical by categorical. Use violin plots to compare uptake between
# chilled and nonchilled treatments.


# ==== summarization-code-25 [extra_summarization] ====
# 6. Two categorical variables. Make a normalized bar plot with Type on the
# x-axis and Treatment mapped to fill. Remember what each row represents when
# interpreting the bar heights.


##############################################################################
# Data wrangling  (https://stat20.berkeley.edu/fall-2026/extras/data-wrangling.html)
##############################################################################

# ---- setup extra_data_wrangling ----
library(dplyr)
library(ggplot2)

# Prepare complete calendar years for the economics exercise.
economics = economics |>
    mutate(year = 1900L + as.POSIXlt(date)$year) |>
    group_by(year) |>
    filter(n() == 12) |>
    summarize(unemploy = mean(unemploy), .groups = "drop")

# Use January observations so each market has one price per year.
txhousing = ggplot2::txhousing |>
    filter(month == 1) |>
    select(city, year, median_price = median)
options(
  scipen = 999,
  width = 80,
  pillar.width = Inf,
  pillar.sigfig = 3,
  pillar.max_extra_cols = Inf,
  tibble.print_max = 4,
  tibble.print_min = 4
)

# ==== data-wrangling-1 [extra_data_wrangling] ====
# Rewrite these nested function calls as a single pipeline using |> .
numbers = c(4, 9, 16)
numbers |>
    mean() |>
    sqrt()

# ==== data-wrangling-2 [extra_data_wrangling] ====
# Rewrite the pipeline as nested function calls ( without using |> ).
numbers = c(2, 5, 8, 11)
round(sd(numbers), digits = 2)

# ==== data-wrangling-3 [extra_data_wrangling] ====
# Rewrite these nested function calls as a single pipeline using |> .
msleep |>
    filter(conservation == "en") |>
    select(name, sleep_total)

# ==== data-wrangling-4 [extra_data_wrangling] ====
# Rewrite this pipeline as nested function calls ( without using |> ).
arrange(filter(msleep, sleep_total > 10), desc(sleep_total))

# ==== data-wrangling-5 [extra_data_wrangling] ====
# Rewrite these nested function calls as a single pipeline using |> .
msleep |>
    mutate(sleep_minutes = sleep_total * 60) |>
    select(name, sleep_minutes)

# ==== data-wrangling-6 [extra_data_wrangling] ====
# Rewrite this pipeline as nested function calls ( without using |> ).
summarize(group_by(msleep, vore),
          mean_sleep = mean(sleep_total))

# ==== data-wrangling-7 [extra_data_wrangling] ====
# Rewrite these nested function calls as a single pipeline using |> .
msleep |>
    filter(vore == "herbi") |>
    mutate(sleep_minutes = sleep_total * 60) |>
    summarize(mean_minutes = mean(sleep_minutes))

# ==== data-wrangling-8 [extra_data_wrangling] ====
# Rewrite this pipeline as nested function calls ( without using |> ).
arrange(summarize(group_by(msleep, vore), n = n()),
        desc(n))

# ==== data-wrangling-9 [extra_data_wrangling] ====
# Rewrite these nested function calls as a single pipeline using |> .
msleep |>
    filter(vore != "insecti") |>
    group_by(vore) |>
    summarize(sd_sleep = sd(sleep_total)) |>
    arrange(desc(sd_sleep))

# ==== data-wrangling-10 [extra_data_wrangling] ====
# Rewrite this pipeline as nested function calls ( without using |> ).
arrange(summarize(group_by(mutate(filter(msleep, sleep_total < 10),
                                 bodywt_g = bodywt * 1000),
                          vore),
                  mean_bodywt_g = mean(bodywt_g)),
        desc(mean_bodywt_g))

# ==== data-wrangling-11 [extra_data_wrangling] ====
# Task: Add a bodywt_g column containing body weight in grams. The bodywt
# column is in kilograms. Keep all existing rows and columns. Replace the
# blank with one of: filter , select , mutate , summarize , arrange , or
# group_by .
# Preview of relevant columns of msleep :
msleep |>
    mutate(bodywt_g = bodywt * 1000)

# ==== data-wrangling-12 [extra_data_wrangling] ====
# Task: Return one row containing the mean daily sleep across all animals.
# Replace the blank with one of: filter , select , mutate , summarize ,
# arrange , or group_by .
# Preview of relevant columns of msleep :
msleep |>
    summarize(mean_sleep = mean(sleep_total))

# ==== data-wrangling-13 [extra_data_wrangling] ====
# Task: Keep only animals that weigh less than 1 kilogram and sleep more than
# 12 hours per day. Replace the blank with one of: filter , select , mutate ,
# summarize , arrange , or group_by .
# Preview of relevant columns of msleep :
msleep |>
    filter(bodywt < 1 & sleep_total > 12)

# ==== data-wrangling-14 [extra_data_wrangling] ====
# Task: Keep only animals whose diet is “carni” or “omni”. Replace the blank
# with one of: filter , select , mutate , summarize , arrange , or group_by .
# Preview of relevant columns of msleep :
msleep |>
    filter(vore %in% c("carni", "omni"))

# ==== data-wrangling-15 [extra_data_wrangling] ====
# Task: Remove the conservation column while keeping all other columns.
# Replace the blank with one of: filter , select , mutate , summarize ,
# arrange , or group_by .
# Preview of relevant columns of msleep :
msleep |>
    select(-conservation)

# ==== data-wrangling-16 [extra_data_wrangling] ====
# Task: Put the animals in order from greatest to least body weight. Replace
# the blank with one of: filter , select , mutate , summarize , arrange , or
# group_by .
# Preview of relevant columns of msleep :
msleep |>
    arrange(desc(bodywt))

# ==== data-wrangling-17 [extra_data_wrangling] ====
# Task: Keep only the name and diet columns, in that order. Replace the blank
# with one of: filter , select , mutate , summarize , arrange , or group_by .
# Preview of relevant columns of msleep :
msleep |>
    select(name, vore)

# ==== data-wrangling-18 [extra_data_wrangling] ====
# Task: Count the animals separately for each taxonomic order. Replace the
# blank with one of: filter , select , mutate , summarize , arrange , or
# group_by .
# Preview of relevant columns of msleep :
msleep |>
    group_by(order) |>
    summarize(n_animals = n())

# ==== data-wrangling-19 [extra_data_wrangling] ====
# Task: Keep only the herbivores, whose diet is recorded as “herbi”. Replace
# the blank with one of: filter , select , mutate , summarize , arrange , or
# group_by .
# Preview of relevant columns of msleep :
msleep |>
    filter(vore == "herbi")

# ==== data-wrangling-20 [extra_data_wrangling] ====
# Task: Add a column containing the fraction of a 24-hour day each animal
# spends asleep. Keep all existing rows and columns. Replace the blank with
# one of: filter , select , mutate , summarize , arrange , or group_by .
# Preview of relevant columns of msleep :
msleep |>
    mutate(sleep_fraction = sleep_total / 24)

# ==== data-wrangling-21 [extra_data_wrangling] ====
# Task: Keep the carnivores (“carni”), then put their names in alphabetical
# order. Replace the blank with one of: filter , select , mutate , summarize ,
# arrange , or group_by .
# Preview of relevant columns of msleep :
msleep |>
    filter(vore == "carni") |>
    arrange(name)

# ==== data-wrangling-22 [extra_data_wrangling] ====
# Task: Replace the values in sleep_total with minutes instead of hours,
# keeping all rows and other columns. Replace the blank with one of: filter ,
# select , mutate , summarize , arrange , or group_by .
# Preview of relevant columns of msleep :
msleep |>
    mutate(sleep_total = sleep_total * 60)

# ==== data-wrangling-23 [extra_data_wrangling] ====
# Task: Return one row per diet category, with the number of animals in that
# category. Replace the blank with one of: filter , select , mutate ,
# summarize , arrange , or group_by .
# Preview of relevant columns of msleep :
msleep |>
    group_by(vore) |>
    summarize(n_animals = n())

# ==== data-wrangling-24 [extra_data_wrangling] ====
# Task: Put the animals in order from least to most daily sleep. Replace the
# blank with one of: filter , select , mutate , summarize , arrange , or
# group_by .
# Preview of relevant columns of msleep :
msleep |>
    arrange(sleep_total)

# ==== data-wrangling-25 [extra_data_wrangling] ====
# Task: Calculate a separate mean daily sleep for each conservation status.
# Replace the blank with one of: filter , select , mutate , summarize ,
# arrange , or group_by .
# Preview of relevant columns of msleep :
msleep |>
    group_by(conservation) |>
    summarize(mean_sleep = mean(sleep_total))

# ==== data-wrangling-26 [extra_data_wrangling] ====
# Task: Return one row containing the largest daily sleep duration in the
# dataset. Replace the blank with one of: filter , select , mutate , summarize
# , arrange , or group_by .
# Preview of relevant columns of msleep :
msleep |>
    summarize(max_sleep = max(sleep_total))

# ==== data-wrangling-27 [extra_data_wrangling] ====
# Task: Keep only animals that sleep more than 10 hours per day. Replace the
# blank with one of: filter , select , mutate , summarize , arrange , or
# group_by .
# Preview of relevant columns of msleep :
msleep |>
    filter(sleep_total > 10)

# ==== data-wrangling-28 [extra_data_wrangling] ====
# Task: Calculate a separate mean daily sleep for each diet category. Replace
# the blank with one of: filter , select , mutate , summarize , arrange , or
# group_by .
# Preview of relevant columns of msleep :
msleep |>
    group_by(vore) |>
    summarize(mean_sleep = mean(sleep_total))

# ==== data-wrangling-29 [extra_data_wrangling] ====
# Task: Among animals sleeping more than 10 hours per day, keep only name and
# sleep_total. Replace the blank with one of: filter , select , mutate ,
# summarize , arrange , or group_by .
# Preview of relevant columns of msleep :
msleep |>
    filter(sleep_total > 10) |>
    select(name, sleep_total)

# ==== data-wrangling-30 [extra_data_wrangling] ====
# Task: Add a column giving daily sleep in minutes. Keep all existing rows and
# columns. Replace the blank with one of: filter , select , mutate , summarize
# , arrange , or group_by .
# Preview of relevant columns of msleep :
msleep |>
    mutate(sleep_minutes = sleep_total * 60)

# ==== data-wrangling-31 [extra_data_wrangling] ====
# Task: Keep diamonds that cost at most $800. Replace the blank inside
# filter() with the condition(s) that select these diamonds.
diamonds |>
    filter(price <= 800)

# ==== data-wrangling-32 [extra_data_wrangling] ====
# Task: Keep diamonds whose cut is not “Premium”. Replace the blank inside
# filter() with the condition(s) that select these diamonds.
diamonds |>
    filter(cut != "Premium")

# ==== data-wrangling-33 [extra_data_wrangling] ====
# Task: Keep diamonds weighing more than 1 carat. Replace the blank inside
# filter() with the condition(s) that select these diamonds.
diamonds |>
    filter(carat > 1)

# ==== data-wrangling-34 [extra_data_wrangling] ====
# Task: Keep diamonds whose clarity is “VS2”. Replace the blank inside
# filter() with the condition(s) that select these diamonds.
diamonds |>
    filter(clarity == "VS2")

# ==== data-wrangling-35 [extra_data_wrangling] ====
# Task: Keep diamonds whose length ( x )is at least 5 mm. Replace the blank
# inside filter() with the condition(s) that select these diamonds.
diamonds |>
    filter(x >= 5)

# ==== data-wrangling-36 [extra_data_wrangling] ====
# Task: Keep diamonds weighing less than 0.5 carats. Replace the blank inside
# filter() with the condition(s) that select these diamonds.
diamonds |>
    filter(carat < 0.5)

# ==== data-wrangling-37 [extra_data_wrangling] ====
# Task: Keep diamonds that weigh at least 2 carats or cost less than $500 (or
# both). Replace the blank inside filter() with the condition(s) that select
# these diamonds.
diamonds |>
    filter(carat >= 2 | price < 500)

# ==== data-wrangling-38 [extra_data_wrangling] ====
# Task: Keep diamonds whose cut is either “Ideal” or “Premium” and whose price
# is at most $1,500. Use %in% to specify the two cuts. Replace the blank
# inside filter() with the condition(s) that select these diamonds.
diamonds |>
    filter(cut %in% c("Ideal", "Premium") & price <= 1500)

# ==== data-wrangling-39 [extra_data_wrangling] ====
# Task: Keep diamonds whose cut is “Fair” or “Good”, with a price below $1,000
# in either case. Use both | and & in your condition. Replace the blank inside
# filter() with the condition(s) that select these diamonds.
diamonds |>
    filter((cut == "Fair" | cut == "Good") & price < 1000)

# ==== data-wrangling-40 [extra_data_wrangling] ====
# Task: Keep diamonds weighing more than 1 carat whose color is not “D”, “E”,
# or “F”. Use ! and %in% to exclude those colors. This one is tricky, you may
# have to tinker with the syntaxa bit to find what works. Replace the blank
# inside filter() with the condition(s) that select these diamonds.
diamonds |>
    filter(carat > 1 & !(color %in% c("D", "E", "F")))

# ==== data-wrangling-41 [extra_data_wrangling] ====
# The mpg dataset records fuel economy for different car models and
# configurations. cty and hwy are city and highway fuel economy in miles per
# gallon; higher values mean greater fuel efficiency. cyl is the number of
# “cylinders” (pistons) in the engine, and class is a broad category of
# vehicle type.
# Preview of relevant columns of mpg (first 4 rows):
# Task: In one pipeline, make a shortlist of fuel-efficient cars. Keep cars
# with highway fuel economy of at least 30 miles per gallon, and return only
# manufacturer , model , cty , and hwy columns, in that order. Sort them from
# most to least fuel efficient in highway driving.
mpg |>
    filter(hwy >= 30) |>
    select(manufacturer, model, cty, hwy) |>
    arrange(desc(hwy))

# ==== data-wrangling-42 [extra_data_wrangling] ====
# The starwars dataset has one row per character in the Star Wars film series.
# The characters in these films include humans among many other types of
# beings. species identifies the character’s species, height is in
# centimeters, mass is in kilograms. Some values may be missing ( NA ).
# Here are a few rows of starwars :
# Task: How do the heights and weights of Humans, Droids, and Wookiees
# compare? These are three of the species types in the Star Wars universe. We
# aren’t concerned with any other species. Write a single pipeline that
# produces a table with the average height, average mass, and total number of
# characters in each of these three species. Hint : use na.rm = TRUE when
# computing means.
starwars |>
    filter(species %in% c("Human", "Droid", "Wookiee")) |>
    group_by(species) |>
    summarize(mean_height_cm = mean(height, na.rm = TRUE),
              mean_mass_kg = mean(mass, na.rm = TRUE),
              n_characters = n())

# ==== data-wrangling-43 [extra_data_wrangling] ====
# The economics dataset contains yearly US economic measurements. Each row is
# one complete calendar year. year is an ordinary number, and unemploy is the
# average monthly number of unemployed people during that year, in thousands .
# This prepared dataset is already loaded.
# Preview of relevant columns of economics (first 4 rows):
# Task: Make line plot of the number of unemployed people in millions over
# time, starting in the year 2000. Give the axes readable labels.
economics |>
    filter(year >= 2000) |>
    mutate(unemployed_millions = unemploy / 1000) |>
    ggplot(aes(x = year, y = unemployed_millions)) +
    geom_line() +
    labs(x = "Year", y = "Average unemployed people (millions)")

# ==== data-wrangling-44 [extra_data_wrangling] ====
# The midwest dataset has one row per county (a county is a subdivision of a
# state). state is the state abbreviation (e.g., “OH” for Ohio), inmetro is 1
# for metropolitan counties and 0 otherwise, poptotal is the population, and
# percbelowpoverty is the percentage of people below the poverty line.
# Preview of relevant columns of midwest (first 4 rows):
# Task: Calculate the total number of counties, total population, and average
# county poverty rate for only metropolitan counties each state. This last
# quantity should give every county equal weight, which is not exactly correct
# approach but fine for this exercise.
midwest |>
    filter(inmetro == 1) |>
    mutate(pop_millions = poptotal / 1000000) |>
    group_by(state) |>
    summarize(n_counties = n(),
              total_pop_millions = sum(pop_millions),
              mean_county_poverty_pct = mean(percbelowpoverty))

# ==== data-wrangling-45 [extra_data_wrangling] ====
# For this exercise, txhousing contains data on median home price sales in
# cities in Texas over various years. median_price is the median home sale
# price in dollars that year.
# Preview of relevant columns of txhousing (first 4 rows):
# Task: How do home prices in “Austin”, “Dallas”, and “Houston” compare over
# time? Make a plot of the median sale prices in thousands of dollars for
# these three cities over the years. Use a separate colored line for each
# city. Create readable axis labels and add a sensible title.
txhousing |>
    filter(city %in% c("Austin", "Dallas", "Houston")) |>
    mutate(median_thousands = median_price / 1000) |>
    ggplot(aes(x = year, y = median_thousands, color = city)) +
    geom_line() +
    labs(x = "Year", y = "Median sale price (thousands of dollars)",
         color = "City",
         title = "Texas median home prices over time")

txhousing |>
    filter(city %in% c("Austin", "Dallas", "Houston")) |>
    ggplot(aes(x = year, y = median_price / 1000, color = city)) +
    geom_line() +
    labs(x = "Year", y = "Median sale price (thousands of dollars)",
         color = "City",
         title = "Texas median home prices over time")

##############################################################################
# Coding probability  (https://stat20.berkeley.edu/fall-2026/extras/coding-probability.html)
##############################################################################

# ---- setup extra_probability_r ----
library(dplyr)
library(ggplot2)
library(patchwork)

# ==== coding-probability-1 [extra_probability_r] ====
# You flip a fair coin 8 times. Compute the probability of getting exactly 3
# heads.
dbinom(3, size = 8, prob = 0.5)

# ==== coding-probability-2 [extra_probability_r] ====
# A basketball player makes each free throw with probability 0.7,
# independently. She takes 10 free throws. Compute the probability that she
# makes at most 6 of them.
pbinom(6, size = 10, prob = 0.7)

# ==== coding-probability-3 [extra_probability_r] ====
# You roll a fair die 12 times. Compute the probability of rolling at least 4
# sixes.
1 - pbinom(3, size = 12, prob = 1/6)

# ==== coding-probability-4 [extra_probability_r] ====
# Let \(X \sim Bin(20, 0.3)\) . Compute \(P(5 \le X \le 8)\) .
pbinom(8, size = 20, prob = 0.3) - pbinom(4, size = 20, prob = 0.3)

# ==== coding-probability-5 [extra_probability_r] ====
# Let \(X\) be the number of heads in 4 flips of a fair coin. In one line of
# code, compute \(P(X = x)\) for every possible value \(x = 0, 1, 2, 3, 4\) .
dbinom(0:4, size = 4, prob = 0.5)

# ==== coding-probability-6 [extra_probability_r] ====
# A bag holds 15 marbles, 5 of them red. You draw 4 marbles without
# replacement. Compute the probability that exactly 2 of them are red.
dhyper(2, m = 5, n = 10, k = 4)

# ==== coding-probability-7 [extra_probability_r] ====
# You’re dealt 5 cards from a well-shuffled standard 52-card deck. Compute the
# probability that your hand has at most 1 ace.
phyper(1, m = 4, n = 48, k = 5)

# ==== coding-probability-8 [extra_probability_r] ====
# A box holds 50 light bulbs, 6 of them defective. An inspector tests 8 bulbs,
# chosen without replacement. Compute the probability that the inspector finds
# at least one defective bulb.
1 - dhyper(0, m = 6, n = 44, k = 8)

# ==== coding-probability-9 [extra_probability_r] ====
# A bag holds 15 marbles, 5 of them red. Someone wants the probability of
# drawing exactly 2 red marbles in 4 draws without replacement, and writes:
# The code runs, but the answer is wrong. Fix it.
dhyper(2, m = 5, n = 10, k = 4)

# ==== coding-probability-10 [extra_probability_r] ====
# The player from Question 2 (70% free throws) shoots 10 free throws every day
# for a week. Write code (using an r.... function) to simulate how many she
# makes on each of the 7 days.
rbinom(7, size = 10, prob = 0.7)

# ==== coding-probability-11 [extra_probability_r] ====
# Use rhyper() to simulate the number of hearts in each of 6 different 5-card
# hands, each dealt from a full, well-shuffled deck.
rhyper(6, m = 13, n = 39, k = 5)

# ==== coding-probability-12 [extra_probability_r] ====
# A help desk gets an average of 3 emails per hour, and the number of emails
# in an hour follows a \(Poisson(3)\) distribution. Compute the probability
# that the help desk gets no emails in an hour, and then the probability that
# it gets at most 2.
dpois(0, lambda = 3)
ppois(2, lambda = 3)

# ==== coding-probability-13 [extra_probability_r] ====
# Use rep() to make a box (a vector) that holds 20 tickets marked "X" and 20
# tickets marked "O" .
c(rep("X", 20), rep("O", 20))

# ==== coding-probability-14 [extra_probability_r] ====
# Before you run them, predict what each of these lines will print. Then run
# them and check.
rep(1:3, times = 2)   # 1 2 3 1 2 3
rep(1:3, each = 2)    # 1 1 2 2 3 3

# ==== coding-probability-15 [extra_probability_r] ====
# Make a box of tickets that gives a 30% chance of drawing a 1 and a 70%
# chance of drawing a 0. Then draw 20 times from it, with replacement, and add
# up the draws.
box <- c(rep(1, 3), rep(0, 7))
sum(sample(box, size = 20, replace = TRUE))

# ==== coding-probability-16 [extra_probability_r] ====
# Use replicate() to repeat the experiment from Question 3 (20 draws from the
# 30% box, then a sum) 5 times.
replicate(5, sum(sample(box, size = 20, replace = TRUE)))

# ==== coding-probability-17 [extra_probability_r] ====
# Simulate rolling a fair die 12 times and counting the sixes, and repeat that
# 10,000 times. Use your simulation to estimate the probability of rolling at
# least 4 sixes. Then compare your estimate to the exact answer from pbinom()
# (Question 3 of the first section).
die <- 1:6
sixes <- replicate(10000, sum(sample(die, size = 12, replace = TRUE) == 6))
mean(sixes >= 4)

# ==== coding-probability-18 [extra_probability_r] ====
# Simulate the light bulb inspection from Question 8 of the first section: a
# box of 50 bulbs, 6 of them defective, and the inspector tests 8 without
# replacement. Repeat it 10,000 times, and estimate the probability that the
# inspector finds at least one defective bulb.
bulbs <- c(rep(1, 6), rep(0, 44))
defectives <- replicate(10000, sum(sample(bulbs, size = 8)))
mean(defectives >= 1)

# ==== coding-probability-19 [extra_probability_r] ====
# A roulette wheel has 18 red pockets and 20 that aren’t red. Each $1 bet on
# red wins $1 if the ball lands on red and loses $1 otherwise. Build a box for
# the net gain of one bet, then simulate the total net gain from 10 bets,
# repeated 10,000 times. Estimate the probability that you come out ahead (a
# total net gain above 0).
bet <- c(rep(1, 18), rep(-1, 20))
gains <- replicate(10000, sum(sample(bet, size = 10, replace = TRUE)))
mean(gains > 0)

# ==== coding-probability-20 [extra_probability_r] ====
# Use the r function to simulate 1,000 values of \(X\) . Put them in a data
# frame, and plot the empirical distribution: the proportion of the 1,000
# simulations that gave each value. Give the plot the title “Empirical” and a
# fill color of your choice, and save the plot as p_emp .
sims <- rbinom(1000, size = 10, prob = 0.3)

p_emp <- data.frame(x = sims) |>
    group_by(x) |>
    summarize(prop = n() / 1000) |>
    ggplot(aes(x = x, y = prop)) +
    geom_col(fill = "steelblue") +
    labs(title = "Empirical")

p_emp

# ==== coding-probability-21 [extra_probability_r] ====
# Use the d function to compute \(P(X = x)\) for \(x = 0, 1, \ldots, 10\) ,
# and plot the pmf. Give this plot the title “Theoretical” and a different
# fill color from p_emp , and save it as p_pmf . Then use patchwork to show
# p_emp and p_pmf side by side. How do they compare?
p_pmf <- data.frame(x = 0:10) |>
    mutate(pmf = dbinom(x, size = 10, prob = 0.3)) |>
    ggplot(aes(x = x, y = pmf)) +
    geom_col(fill = "darkorange") +
    labs(title = "Theoretical")

p_emp + p_pmf

# ==== coding-probability-22 [extra_probability_r] ====
# Use the p function to compute \(P(X \le x)\) for the same values, and plot
# the cdf. geom_step() draws a step function, which is just what a cdf looks
# like.
data.frame(x = 0:10) |>
    mutate(cdf = pbinom(x, size = 10, prob = 0.3)) |>
    ggplot(aes(x = x, y = cdf)) +
    geom_step()

# ==== coding-probability-23 [extra_probability_r] ====
# Use the r function to simulate 1,000 values of \(X\) . Put them in a data
# frame, and plot the empirical distribution: the proportion of the 1,000
# simulations that gave each value. Give the plot the title “Empirical” and a
# fill color of your choice, and save it as p_emp .
sims <- rhyper(1000, m = 13, n = 39, k = 5)

p_emp <- data.frame(x = sims) |>
    group_by(x) |>
    summarize(prop = n() / 1000) |>
    ggplot(aes(x = x, y = prop)) +
    geom_col(fill = "steelblue") +
    labs(title = "Empirical")

p_emp

# ==== coding-probability-24 [extra_probability_r] ====
# Use the d function to compute \(P(X = x)\) for \(x = 0, 1, \ldots, 5\) , and
# plot the pmf. Give this plot the title “Theoretical” and a different fill
# color from p_emp , and save it as p_pmf . Then use patchwork to show p_emp
# and p_pmf side by side. How do they compare?
p_pmf <- data.frame(x = 0:5) |>
    mutate(pmf = dhyper(x, m = 13, n = 39, k = 5)) |>
    ggplot(aes(x = x, y = pmf)) +
    geom_col(fill = "darkorange") +
    labs(title = "Theoretical")

p_emp + p_pmf

# ==== coding-probability-25 [extra_probability_r] ====
# Use the p function to compute \(P(X \le x)\) for the same values, and plot
# the cdf. geom_step() draws a step function, which is just what a cdf looks
# like.
data.frame(x = 0:5) |>
    mutate(cdf = phyper(x, m = 13, n = 39, k = 5)) |>
    ggplot(aes(x = x, y = cdf)) +
    geom_step()

# ==== coding-probability-26 [extra_probability_r] ====
# Use the r function to simulate 1,000 values of \(X\) . Put them in a data
# frame, and plot the empirical distribution: the proportion of the 1,000
# simulations that gave each value. Give the plot the title “Empirical” and a
# fill color of your choice, and save it as p_emp .
sims <- rpois(1000, lambda = 3)

p_emp <- data.frame(x = sims) |>
    group_by(x) |>
    summarize(prop = n() / 1000) |>
    ggplot(aes(x = x, y = prop)) +
    geom_col(fill = "steelblue") +
    labs(title = "Empirical")

p_emp

# ==== coding-probability-27 [extra_probability_r] ====
# Use the d function to compute \(P(X = x)\) for \(x = 0, 1, \ldots, 10\) ,
# and plot the pmf. Give this plot the title “Theoretical” and a different
# fill color from p_emp , and save it as p_pmf . Then use patchwork to show
# p_emp and p_pmf side by side. How do they compare?
p_pmf <- data.frame(x = 0:10) |>
    mutate(pmf = dpois(x, lambda = 3)) |>
    ggplot(aes(x = x, y = pmf)) +
    geom_col(fill = "darkorange") +
    labs(title = "Theoretical")

p_emp + p_pmf

# ==== coding-probability-28 [extra_probability_r] ====
# Use the p function to compute \(P(X \le x)\) for the same values, and plot
# the cdf. geom_step() draws a step function, which is just what a cdf looks
# like.
data.frame(x = 0:10) |>
    mutate(cdf = ppois(x, lambda = 3)) |>
    ggplot(aes(x = x, y = cdf)) +
    geom_step()

##############################################################################
# Prediction case studies  (https://stat20.berkeley.edu/fall-2026/extras/prediction-case-studies.html)
##############################################################################

# ---- setup case_icecream ----
set.seed(20)
icecream <- tibble(
  temperature = round(runif(60, 55, 95)),
  sales = round(-150 + 6 * temperature + rnorm(60, 0, 25))
)
new_icecream <- tibble(temperature = c(62, 78, 91))

# ==== prediction-case-studies-1 [case_icecream] ====
# Q3 What would this model predict for a day with a high of 80°F? Round to 2
# decimal places, if needed.
-121 + 5.65 * 80

# ==== prediction-case-studies-2 [case_icecream] ====
# Q4 If classification, convert the target variable column to 1 or 0 (or
# equivalently, TRUE and FALSE). If regression, leave this blank.
# Hint: use mutate() , and possibly ifelse() (there’s more than one way to do
# this).


# ==== prediction-case-studies-3 [case_icecream] ====
# Q5 Write the code to fit this model to icecream . Store it as model .
model <- lm(sales ~ temperature, data = icecream)
model

# ==== prediction-case-studies-4 [case_icecream] ====
# Q6 Write the code to use this model to predict sales for each row in
# icecream . Store the predictions in a new column, sales_hat . (If this is a
# classification problem, these are predicted probabilities: don’t apply a
# decision threshold.)
icecream <- mutate(icecream, sales_hat = predict(model))

head(icecream)

# ==== prediction-case-studies-5 [case_icecream] ====
# Q7 Evaluate the model on icecream :
# If this is a regression problem, compute the MSE. If this is a
# classification problem, add a new column decision that is 1 if the
# prediction is above 0.5 and 0 otherwise. Then calculate MCR, Precision, and
# Recall.
summarize(icecream, MSE = mean((sales - sales_hat)^2))

# ==== prediction-case-studies-6 [case_icecream] ====
# Q8 The owner looks up the forecast highs for the next three days, stored in
# new_icecream :
# Write the code to have this model make predictions for new_icecream .
predict(model, newdata = new_icecream)

# ---- setup case_driving ----
set.seed(21)
driving <- tibble(practice_hours = round(runif(60, 2, 40))) |>
  mutate(result = ifelse(runif(60) < plogis(-3 + 0.15 * practice_hours), "pass", "fail"))
new_driving <- tibble(practice_hours = c(5, 18, 33))

# ==== prediction-case-studies-7 [case_driving] ====
# Q3 What would this model predict for a learner who practiced for 20 hours?
# Round to 2 decimal places, if needed.
1 / (1 + exp(-(-3.17 + 0.146 * 20)))

# ==== prediction-case-studies-8 [case_driving] ====
# Q4 If classification, convert the target variable column to 1 or 0 (or
# equivalently, TRUE and FALSE). If regression, leave this blank.
# Hint: use mutate() , and possibly ifelse() (there’s more than one way to do
# this).
driving <- mutate(driving, result = result == "pass")

# ==== prediction-case-studies-9 [case_driving] ====
# Q5 Write the code to fit this model to driving . Store it as model .
model <- glm(result ~ practice_hours, data = driving, family = "binomial")
model

# ==== prediction-case-studies-10 [case_driving] ====
# Q6 Write the code to use this model to predict result for each row in
# driving . Store the predictions in a new column, result_hat . (If this is a
# classification problem, these are predicted probabilities: don’t apply a
# decision threshold.)
driving <- mutate(driving, result_hat = predict(model, type = "response"))

head(driving)

# ==== prediction-case-studies-11 [case_driving] ====
# Q7 Evaluate the model on driving :
# If this is a regression problem, compute the MSE. If this is a
# classification problem, add a new column decision that is 1 if the
# prediction is above 0.5 and 0 otherwise. Then calculate MCR, Precision, and
# Recall.
driving <- mutate(driving, decision = ifelse(result_hat > 0.5, 1, 0))

# MCR: the fraction of rows where the decision is wrong
summarize(driving, MCR = mean(result != decision))

# Precision: of the rows where the decision is 1, the fraction that really are 1
driving |>
  filter(decision == 1) |>
  summarize(Precision = mean(result == 1))

# Recall: of the rows that really are 1, the fraction where the decision is 1
driving |>
  filter(result == 1) |>
  summarize(Recall = mean(decision == 1))

# ==== prediction-case-studies-12 [case_driving] ====
# Q8 Three learners have their road tests next week. Their practice hours are
# stored in new_driving :
# Write the code to have this model make predictions for new_driving .
predict(model, newdata = new_driving, type = "response")

# ---- setup case_cars ----
set.seed(22)
cars <- tibble(
  age = round(runif(60, 1, 15)),
  mileage = round(pmax(5, age * 12 + rnorm(60, 0, 20)))
) |>
  mutate(price = round(30 - 0.8 * age - 0.06 * mileage + rnorm(60, 0, 2), 1))
new_cars <- tibble(age = c(2, 7, 12), mileage = c(25, 90, 160))

# ==== prediction-case-studies-13 [case_cars] ====
# Q3 What would this model predict for a car that is 4 years old with 50
# (thousand) miles? Round to 2 decimal places, if needed.
29.4 - 0.968 * 4 - 0.0459 * 50

# ==== prediction-case-studies-14 [case_cars] ====
# Q4 If classification, convert the target variable column to 1 or 0 (or
# equivalently, TRUE and FALSE). If regression, leave this blank.
# Hint: use mutate() , and possibly ifelse() (there’s more than one way to do
# this).


# ==== prediction-case-studies-15 [case_cars] ====
# Q5 Write the code to fit this model to cars . Store it as model .
model <- lm(price ~ age + mileage, data = cars)
model

# ==== prediction-case-studies-16 [case_cars] ====
# Q6 Write the code to use this model to predict price for each row in cars .
# Store the predictions in a new column, price_hat . (If this is a
# classification problem, these are predicted probabilities: don’t apply a
# decision threshold.)
cars <- mutate(cars, price_hat = predict(model))

head(cars)

# ==== prediction-case-studies-17 [case_cars] ====
# Q7 Evaluate the model on cars :
# If this is a regression problem, compute the MSE. If this is a
# classification problem, add a new column decision that is 1 if the
# prediction is above 0.5 and 0 otherwise. Then calculate MCR, Precision, and
# Recall.
summarize(cars, MSE = mean((price - price_hat)^2))

# ==== prediction-case-studies-18 [case_cars] ====
# Q8 Three new sellers have just listed their cars, without a price. Their
# cars are stored in new_cars :
# Write the code to have this model make predictions for new_cars .
predict(model, newdata = new_cars)

# ---- setup case_gym ----
set.seed(23)
gym <- tibble(
  visits_per_month = round(runif(60, 0, 16)),
  months_member = round(runif(60, 1, 36))
) |>
  mutate(canceled = ifelse(runif(60) < plogis(3 - 0.4 * visits_per_month - 0.05 * months_member), "yes", "no"))
new_gym <- tibble(visits_per_month = c(1, 6, 12), months_member = c(3, 20, 8))

# ==== prediction-case-studies-19 [case_gym] ====
# Q3 What would this model predict for a member who visits 3 times a month and
# has been a member for 10 months? Round to 2 decimal places, if needed.
1 / (1 + exp(-(3.57 - 0.504 * 3 - 0.0616 * 10)))

# ==== prediction-case-studies-20 [case_gym] ====
# Q4 If classification, convert the target variable column to 1 or 0 (or
# equivalently, TRUE and FALSE). If regression, leave this blank.
# Hint: use mutate() , and possibly ifelse() (there’s more than one way to do
# this).
gym <- mutate(gym, canceled = canceled == "yes")

# ==== prediction-case-studies-21 [case_gym] ====
# Q5 Write the code to fit this model to gym . Store it as model .
model <- glm(canceled ~ visits_per_month + months_member, data = gym, family = "binomial")
model

# ==== prediction-case-studies-22 [case_gym] ====
# Q6 Write the code to use this model to predict canceled for each row in gym
# . Store the predictions in a new column, canceled_hat . (If this is a
# classification problem, these are predicted probabilities: don’t apply a
# decision threshold.)
gym <- mutate(gym, canceled_hat = predict(model, type = "response"))

head(gym)

# ==== prediction-case-studies-23 [case_gym] ====
# Q7 Evaluate the model on gym :
# If this is a regression problem, compute the MSE. If this is a
# classification problem, add a new column decision that is 1 if the
# prediction is above 0.5 and 0 otherwise. Then calculate MCR, Precision, and
# Recall.
gym <- mutate(gym, decision = ifelse(canceled_hat > 0.5, 1, 0))

# MCR: the fraction of rows where the decision is wrong
summarize(gym, MCR = mean(canceled != decision))

# Precision: of the rows where the decision is 1, the fraction that really are 1
gym |>
  filter(decision == 1) |>
  summarize(Precision = mean(canceled == 1))

# Recall: of the rows that really are 1, the fraction where the decision is 1
gym |>
  filter(canceled == 1) |>
  summarize(Recall = mean(decision == 1))

# ==== prediction-case-studies-24 [case_gym] ====
# Q8 Here are three current members, stored in new_gym :
# Write the code to have this model make predictions for new_gym .
predict(model, newdata = new_gym, type = "response")

# ---- setup case_rent ----
set.seed(24)
apartments <- tibble(
  sqft = round(runif(60, 350, 1200), -1),
  bedrooms = pmin(3, pmax(0, round(sqft / 400 + rnorm(60, 0, 0.5)))),
  miles_to_campus = round(runif(60, 0.2, 5), 1)
) |>
  mutate(rent = round(900 + 1.5 * sqft + 150 * bedrooms - 120 * miles_to_campus + rnorm(60, 0, 120), -1))
new_apartments <- tibble(sqft = c(500, 800, 1100), bedrooms = c(1, 2, 3), miles_to_campus = c(0.5, 2, 4))

# ==== prediction-case-studies-25 [case_rent] ====
# Q3 What would this model predict for a 700 square foot, 2-bedroom apartment
# 1.5 miles from campus? Round to 2 decimal places, if needed.
962 + 1.37 * 700 + 162 * 2 - 119 * 1.5

# ==== prediction-case-studies-26 [case_rent] ====
# Q4 If classification, convert the target variable column to 1 or 0 (or
# equivalently, TRUE and FALSE). If regression, leave this blank.
# Hint: use mutate() , and possibly ifelse() (there’s more than one way to do
# this).


# ==== prediction-case-studies-27 [case_rent] ====
# Q5 Write the code to fit this model to apartments . Store it as model .
model <- lm(rent ~ sqft + bedrooms + miles_to_campus, data = apartments)
model

# ==== prediction-case-studies-28 [case_rent] ====
# Q6 Write the code to use this model to predict rent for each row in
# apartments . Store the predictions in a new column, rent_hat . (If this is a
# classification problem, these are predicted probabilities: don’t apply a
# decision threshold.)
apartments <- mutate(apartments, rent_hat = predict(model))

head(apartments)

# ==== prediction-case-studies-29 [case_rent] ====
# Q7 Evaluate the model on apartments :
# If this is a regression problem, compute the MSE. If this is a
# classification problem, add a new column decision that is 1 if the
# prediction is above 0.5 and 0 otherwise. Then calculate MCR, Precision, and
# Recall.
summarize(apartments, MSE = mean((rent - rent_hat)^2))

# ==== prediction-case-studies-30 [case_rent] ====
# Q8 Three new listings just went up, without a rent posted. They are stored
# in new_apartments :
# Write the code to have this model make predictions for new_apartments .
predict(model, newdata = new_apartments)

##############################################################################
# Prediction extra practice  (https://stat20.berkeley.edu/fall-2026/extras/prediction-extra-practice.html)
##############################################################################

# ---- setup case_fuel_base ----
set.seed(2026)
n <- 80
train <- tibble(
  X_1 = round(runif(n, 30, 110)),
  X_2 = round(runif(n, 1000, 2000), -1),
  X_3 = round(runif(n, -5, 30)),
  X_4 = round(runif(n, 20, 70))
) |>
  mutate(Y = round(0.005 * X_2 - 0.04 * X_3 + 0.007 * (X_1 - 70)^2 + rnorm(n, 0, 0.4), 1)) |>
  select(Y, X_1, X_2, X_3, X_4)
n <- 60
test <- tibble(
  X_1 = round(runif(n, 30, 110)),
  X_2 = round(runif(n, 1000, 2000), -1),
  X_3 = round(runif(n, -5, 30)),
  X_4 = round(runif(n, 20, 70))
) |>
  mutate(Y = round(0.005 * X_2 - 0.04 * X_3 + 0.007 * (X_1 - 70)^2 + rnorm(n, 0, 0.4), 1)) |>
  select(Y, X_1, X_2, X_3, X_4)

# ==== prediction-extra-practice-1 [case_fuel_base] ====
# Want to work in RStudio instead? Download the datasets, fuel_train.csv and
# fuel_test.csv , put them in your working directory, and load them with:
# Reminder: all datasets and libraries are already loaded for you.
# Q1 Write a pipeline to add two columns, Y_hat_mean and Y_hat_median , with
# the predictions of the two models, to both train and test .
# Hint: remember that the models are built using only the training set.
Y_bar <- train |> summarize(Y_bar = mean(Y)) |> pull(Y_bar)
Y_tilde <- train |> summarize(Y_tilde = median(Y)) |> pull(Y_tilde)

train <- train |>
  mutate(Y_hat_mean = Y_bar, Y_hat_median = Y_tilde)

# The test set gets the SAME numbers: the mean and median of the training set.
# (Using the test set's own mean would mean peeking at the answers.)
test <- test |>
  mutate(Y_hat_mean = Y_bar, Y_hat_median = Y_tilde)

head(train)
head(test)

# ==== prediction-extra-practice-2 [case_fuel_base] ====
# Q2 Visualize both datasets together with the predictions of the two models.
# Put Y on the vertical axis (there is no feature on the horizontal axis), and
# show the data as points and the two models as flat lines.
# Hint: ggplot(d, aes(x = "", y = Y)) + geom_jitter(width = 0.1, height = 0)
# draws the points of a dataset d on a vertical axis, and
# geom_hline(yintercept = ...) adds a flat line. With the patchwork package,
# p1 + p2 puts two plots p1 and p2 side by side.
p_train <- ggplot(train, aes(x = "", y = Y)) +
  geom_jitter(width = 0.1, height = 0) +
  geom_hline(yintercept = Y_bar, color = "blue", linewidth = 1) +
  geom_hline(yintercept = Y_tilde, color = "red", linewidth = 1, linetype = "dashed") +
  labs(x = NULL, y = "Y (L/100 km)", title = "train",
       subtitle = "blue: mean, red dashed: median")

p_test <- ggplot(test, aes(x = "", y = Y)) +
  geom_jitter(width = 0.1, height = 0) +
  geom_hline(yintercept = Y_bar, color = "blue", linewidth = 1) +
  geom_hline(yintercept = Y_tilde, color = "red", linewidth = 1, linetype = "dashed") +
  labs(x = NULL, y = "Y (L/100 km)", title = "test",
       subtitle = "blue: mean, red dashed: median")

p_train + p_test

# ==== prediction-extra-practice-3 [case_fuel_base] ====
# Q3 Write a pipeline to compute the MSE and RMSE of the two models, on both
# the training set and the test set.
# Hint: if you haven’t written a function before, you can just copy and paste
# the pipeline once for each dataset.
# Training set
train |>
  summarize(
    MSE_mean = mean((Y - Y_hat_mean)^2),
    MSE_median = mean((Y - Y_hat_median)^2)
  ) |>
  mutate(
    RMSE_mean = sqrt(MSE_mean),
    RMSE_median = sqrt(MSE_median)
  )

# Test set
test |>
  summarize(
    MSE_mean = mean((Y - Y_hat_mean)^2),
    MSE_median = mean((Y - Y_hat_median)^2)
  ) |>
  mutate(
    RMSE_mean = sqrt(MSE_mean),
    RMSE_median = sqrt(MSE_median)
  )

# ---- setup case_fuel_feat ----
set.seed(2026)
n <- 80
train <- tibble(
  X_1 = round(runif(n, 30, 110)),
  X_2 = round(runif(n, 1000, 2000), -1),
  X_3 = round(runif(n, -5, 30)),
  X_4 = round(runif(n, 20, 70))
) |>
  mutate(Y = round(0.005 * X_2 - 0.04 * X_3 + 0.007 * (X_1 - 70)^2 + rnorm(n, 0, 0.4), 1)) |>
  select(Y, X_1, X_2, X_3, X_4)
n <- 60
test <- tibble(
  X_1 = round(runif(n, 30, 110)),
  X_2 = round(runif(n, 1000, 2000), -1),
  X_3 = round(runif(n, -5, 30)),
  X_4 = round(runif(n, 20, 70))
) |>
  mutate(Y = round(0.005 * X_2 - 0.04 * X_3 + 0.007 * (X_1 - 70)^2 + rnorm(n, 0, 0.4), 1)) |>
  select(Y, X_1, X_2, X_3, X_4)

# ==== prediction-extra-practice-4 [case_fuel_feat] ====
# Want to work in RStudio instead? Download the datasets, fuel_train.csv and
# fuel_test.csv , put them in your working directory, and load them with:
# Reminder: all datasets and libraries are already loaded for you.
# Q1 If you could add only one feature to the model, which one would you add?
# Justify your answer with plots (and, if you like, numbers).
# Hint: make a scatterplot of Y against each of the four features, and look
# for the feature with the strongest linear association with Y . ggplot(train,
# aes(x = X_1, y = Y)) + geom_point() makes one scatterplot, and the function
# cor() (inside summarize() ) can help.
p1 <- ggplot(train, aes(x = X_1, y = Y)) + geom_point() + labs(y = "Y (L/100 km)")
p2 <- ggplot(train, aes(x = X_2, y = Y)) + geom_point() + labs(y = "Y (L/100 km)")
p3 <- ggplot(train, aes(x = X_3, y = Y)) + geom_point() + labs(y = "Y (L/100 km)")
p4 <- ggplot(train, aes(x = X_4, y = Y)) + geom_point() + labs(y = "Y (L/100 km)")

(p1 + p2) / (p3 + p4)

train |>
  summarize(
    r_X_1 = cor(Y, X_1),
    r_X_2 = cor(Y, X_2),
    r_X_3 = cor(Y, X_3),
    r_X_4 = cor(Y, X_4)
  )

# ==== prediction-extra-practice-5 [case_fuel_feat] ====
# Q2 Now suppose you are also allowed to transform one of the features before
# adding it to the model. Which feature would you choose and what
# transformation would you apply? Create the transformed feature, called X_1_t
# or similar, in both train and test .
train <- mutate(train, X_1_t = (X_1 - 70)^2)
test <- mutate(test, X_1_t = (X_1 - 70)^2)

ggplot(train, aes(x = X_1_t, y = Y)) +
  geom_point() +
  labs(y = "Y (L/100 km)")

train |> summarize(r_X_1_t = cor(Y, X_1_t))

# ==== prediction-extra-practice-6 [case_fuel_feat] ====
# Q3 Write code to fit one linear model for each feature: X_1 , X_2 , X_3 ,
# X_4 , and the transformed X_1_t (five models in total, each with a single
# feature). Compute the MSE, RMSE, and \(R^2\) of each model on both the
# training set and the test set.
# Use this definition: \(R^2 = 1 - \dfrac{\text{MSE of the model}}{\text{MSE
# of the baseline}}\) , where the baseline model predicts the training mean
# \(\bar{Y}\) , and both MSEs are computed on the same dataset. In words: the
# proportion of the baseline’s error that the model eliminates.
Y_bar <- train |> summarize(Y_bar = mean(Y)) |> pull(Y_bar)

model_1 <- lm(Y ~ X_1, data = train)
model_2 <- lm(Y ~ X_2, data = train)
model_3 <- lm(Y ~ X_3, data = train)
model_4 <- lm(Y ~ X_4, data = train)
model_1_t <- lm(Y ~ X_1_t, data = train)

# Stack the predictions of every model on both sets, then summarize each group
bind_rows(
  train |> mutate(set = "train", feature = "X_1", Y_hat = predict(model_1, newdata = train)),
  test |> mutate(set = "test", feature = "X_1", Y_hat = predict(model_1, newdata = test)),
  train |> mutate(set = "train", feature = "X_2", Y_hat = predict(model_2, newdata = train)),
  test |> mutate(set = "test", feature = "X_2", Y_hat = predict(model_2, newdata = test)),
  train |> mutate(set = "train", feature = "X_3", Y_hat = predict(model_3, newdata = train)),
  test |> mutate(set = "test", feature = "X_3", Y_hat = predict(model_3, newdata = test)),
  train |> mutate(set = "train", feature = "X_4", Y_hat = predict(model_4, newdata = train)),
  test |> mutate(set = "test", feature = "X_4", Y_hat = predict(model_4, newdata = test)),
  train |> mutate(set = "train", feature = "X_1_t", Y_hat = predict(model_1_t, newdata = train)),
  test |> mutate(set = "test", feature = "X_1_t", Y_hat = predict(model_1_t, newdata = test))
) |>
  group_by(feature, set) |>
  summarize(
    MSE = mean((Y - Y_hat)^2),
    RMSE = sqrt(MSE),
    R2 = 1 - MSE / mean((Y - Y_bar)^2),
    .groups = "drop"
  )

# ---- setup case_fuel_over ----
set.seed(2026)
n <- 80
train <- tibble(
  X_1 = round(runif(n, 30, 110)),
  X_2 = round(runif(n, 1000, 2000), -1),
  X_3 = round(runif(n, -5, 30)),
  X_4 = round(runif(n, 20, 70))
) |>
  mutate(Y = round(0.005 * X_2 - 0.04 * X_3 + 0.007 * (X_1 - 70)^2 + rnorm(n, 0, 0.4), 1)) |>
  select(Y, X_1, X_2, X_3, X_4)
n <- 60
test <- tibble(
  X_1 = round(runif(n, 30, 110)),
  X_2 = round(runif(n, 1000, 2000), -1),
  X_3 = round(runif(n, -5, 30)),
  X_4 = round(runif(n, 20, 70))
) |>
  mutate(Y = round(0.005 * X_2 - 0.04 * X_3 + 0.007 * (X_1 - 70)^2 + rnorm(n, 0, 0.4), 1)) |>
  select(Y, X_1, X_2, X_3, X_4)

# The transformed feature from part 3
train <- mutate(train, X_1_t = (X_1 - 70)^2)
test <- mutate(test, X_1_t = (X_1 - 70)^2)

# The baseline's training mean
Y_bar <- train |> summarize(Y_bar = mean(Y)) |> pull(Y_bar)

# ==== prediction-extra-practice-7 [case_fuel_over] ====
# We keep working with the fuel consumption data. For this case study, the
# transformed feature X_1_t from part 3 has already been added to train and
# test , so the features are X_1 , X_2 , X_3 , X_4 , and X_1_t . The training
# mean Y_bar has also been loaded for you.
# Want to work in RStudio instead? Download the datasets, fuel_train.csv and
# fuel_test.csv , put them in your working directory, and load them with:
# Reminder: all datasets and libraries are already loaded for you.
# Q1 Fit a linear model that uses all five features. Compute its metrics on
# the training and the test set. Is there overfitting yet?
model_all <- lm(Y ~ X_1 + X_2 + X_3 + X_4 + X_1_t, data = train)

bind_rows(
  train |> mutate(set = "train", Y_hat = predict(model_all, newdata = train)),
  test |> mutate(set = "test", Y_hat = predict(model_all, newdata = test))
) |>
  group_by(set) |>
  summarize(
    MSE = mean((Y - Y_hat)^2),
    RMSE = sqrt(MSE),
    R2 = 1 - MSE / mean((Y - Y_bar)^2)
  )

# ==== prediction-extra-practice-8 [case_fuel_over] ====
# Q3 Replace that feature by a polynomial of itself, in the linear model with
# the other four features, and keep increasing the degree of the polynomial.
# Record the RMSE on the training and the test set for each degree, until you
# see clear signs of overfitting.
# Hint: lm(Y ~ X_1 + X_2 + X_3 + X_1_t + poly(X_4, 5), data = train) uses a
# polynomial of degree 5 in X_4 . Try degrees like 1, 2, 3, 5, 7, 9, 11, 13,
# 15, 20. A line plot of the RMSE against the degree makes the pattern easy to
# see.
model_d1 <- lm(Y ~ X_1 + X_2 + X_3 + X_1_t + poly(X_4, 1), data = train)
model_d3 <- lm(Y ~ X_1 + X_2 + X_3 + X_1_t + poly(X_4, 3), data = train)
model_d5 <- lm(Y ~ X_1 + X_2 + X_3 + X_1_t + poly(X_4, 5), data = train)
model_d10 <- lm(Y ~ X_1 + X_2 + X_3 + X_1_t + poly(X_4, 10), data = train)
model_d15 <- lm(Y ~ X_1 + X_2 + X_3 + X_1_t + poly(X_4, 15), data = train)
model_d20 <- lm(Y ~ X_1 + X_2 + X_3 + X_1_t + poly(X_4, 20), data = train)

overfit_X_4 <- bind_rows(
  train |> mutate(set = "train", degree = 1, Y_hat = predict(model_d1, newdata = train)),
  test |> mutate(set = "test", degree = 1, Y_hat = predict(model_d1, newdata = test)),
  train |> mutate(set = "train", degree = 3, Y_hat = predict(model_d3, newdata = train)),
  test |> mutate(set = "test", degree = 3, Y_hat = predict(model_d3, newdata = test)),
  train |> mutate(set = "train", degree = 5, Y_hat = predict(model_d5, newdata = train)),
  test |> mutate(set = "test", degree = 5, Y_hat = predict(model_d5, newdata = test)),
  train |> mutate(set = "train", degree = 10, Y_hat = predict(model_d10, newdata = train)),
  test |> mutate(set = "test", degree = 10, Y_hat = predict(model_d10, newdata = test)),
  train |> mutate(set = "train", degree = 15, Y_hat = predict(model_d15, newdata = train)),
  test |> mutate(set = "test", degree = 15, Y_hat = predict(model_d15, newdata = test)),
  train |> mutate(set = "train", degree = 20, Y_hat = predict(model_d20, newdata = train)),
  test |> mutate(set = "test", degree = 20, Y_hat = predict(model_d20, newdata = test))
) |>
  group_by(set, degree) |>
  summarize(
    MSE = mean((Y - Y_hat)^2),
    RMSE = sqrt(MSE),
    R2 = 1 - MSE / mean((Y - Y_bar)^2),
    .groups = "drop"
  )

overfit_X_4 |> select(set, degree, RMSE, R2)

# (log scale on the vertical axis, because the test RMSE can explode)
p_X_4 <- ggplot(overfit_X_4, aes(x = degree, y = RMSE, color = set)) +
  geom_line() +
  geom_point() +
  scale_y_log10() +
  labs(title = "X_4")

p_X_4

# ==== prediction-extra-practice-9 [case_fuel_over] ====
# Q4 (Bonus) Repeat Q3 with a different feature, for example X_2 , the feature
# that is most strongly (linearly) associated with Y . Does it overfit more
# slowly than the feature you chose in Q3? Was your intuition from Q2 right?
model_X_2_d1 <- lm(Y ~ X_1 + X_3 + X_4 + X_1_t + poly(X_2, 1), data = train)
model_X_2_d3 <- lm(Y ~ X_1 + X_3 + X_4 + X_1_t + poly(X_2, 3), data = train)
model_X_2_d5 <- lm(Y ~ X_1 + X_3 + X_4 + X_1_t + poly(X_2, 5), data = train)
model_X_2_d10 <- lm(Y ~ X_1 + X_3 + X_4 + X_1_t + poly(X_2, 10), data = train)
model_X_2_d15 <- lm(Y ~ X_1 + X_3 + X_4 + X_1_t + poly(X_2, 15), data = train)
model_X_2_d20 <- lm(Y ~ X_1 + X_3 + X_4 + X_1_t + poly(X_2, 20), data = train)

overfit_X_2 <- bind_rows(
  train |> mutate(set = "train", degree = 1, Y_hat = predict(model_X_2_d1, newdata = train)),
  test |> mutate(set = "test", degree = 1, Y_hat = predict(model_X_2_d1, newdata = test)),
  train |> mutate(set = "train", degree = 3, Y_hat = predict(model_X_2_d3, newdata = train)),
  test |> mutate(set = "test", degree = 3, Y_hat = predict(model_X_2_d3, newdata = test)),
  train |> mutate(set = "train", degree = 5, Y_hat = predict(model_X_2_d5, newdata = train)),
  test |> mutate(set = "test", degree = 5, Y_hat = predict(model_X_2_d5, newdata = test)),
  train |> mutate(set = "train", degree = 10, Y_hat = predict(model_X_2_d10, newdata = train)),
  test |> mutate(set = "test", degree = 10, Y_hat = predict(model_X_2_d10, newdata = test)),
  train |> mutate(set = "train", degree = 15, Y_hat = predict(model_X_2_d15, newdata = train)),
  test |> mutate(set = "test", degree = 15, Y_hat = predict(model_X_2_d15, newdata = test)),
  train |> mutate(set = "train", degree = 20, Y_hat = predict(model_X_2_d20, newdata = train)),
  test |> mutate(set = "test", degree = 20, Y_hat = predict(model_X_2_d20, newdata = test))
) |>
  group_by(set, degree) |>
  summarize(
    MSE = mean((Y - Y_hat)^2),
    RMSE = sqrt(MSE),
    .groups = "drop"
  )

p_X_2 <- ggplot(overfit_X_2, aes(x = degree, y = RMSE, color = set)) +
  geom_line() +
  geom_point() +
  scale_y_log10() +
  labs(title = "X_2")

p_X_4 + p_X_2

# ---- setup case_parts_base ----
set.seed(2027)
n <- 150
train <- tibble(
  X_1 = round(runif(n, 150, 210)),
  X_2 = round(runif(n, 20, 60)),
  X_3 = round(runif(n, 20, 80)),
  X_4 = round(runif(n, 20, 60))
) |>
  mutate(Y = rbinom(n, 1, plogis(-4.2 + 0.01 * (X_1 - 180)^2 + 0.08 * (X_2 - 40) + 0.01 * (X_3 - 50)))) |>
  select(Y, X_1, X_2, X_3, X_4)
n <- 500
test <- tibble(
  X_1 = round(runif(n, 150, 210)),
  X_2 = round(runif(n, 20, 60)),
  X_3 = round(runif(n, 20, 80)),
  X_4 = round(runif(n, 20, 60))
) |>
  mutate(Y = rbinom(n, 1, plogis(-4.2 + 0.01 * (X_1 - 180)^2 + 0.08 * (X_2 - 40) + 0.01 * (X_3 - 50)))) |>
  select(Y, X_1, X_2, X_3, X_4)

# ==== prediction-extra-practice-10 [case_parts_base] ====
# Now we use a much larger dataset: a training set train with 150 parts and a
# test set test with 500 parts, with the same variables as above.
# Again we only use the baseline model: the estimated probability is the
# proportion of defective parts in the training set, and the decision is 1 if
# this probability is above 0.5, and 0 otherwise.
# Want to work in RStudio instead? (Part B) Download the datasets,
# parts_train.csv and parts_test.csv , put them in your working directory, and
# load them with:
# Q6 Write a pipeline to add two columns, p_hat and Y_hat , to both train and
# test .
# The proportion of defective parts in the TRAINING set
prop_1 <- train |> summarize(prop_1 = mean(Y)) |> pull(prop_1)

train <- train |>
  mutate(p_hat = prop_1, Y_hat = ifelse(p_hat > 0.5, 1, 0))

# The test set gets the same prediction, computed from the training set
test <- test |>
  mutate(p_hat = prop_1, Y_hat = ifelse(p_hat > 0.5, 1, 0))

head(train)

# ==== prediction-extra-practice-11 [case_parts_base] ====
# Q7 Visualize both datasets with the model’s predictions: Y on the vertical
# axis, the predicted probability as a flat line, and the decision threshold
# as another flat line.
# Hint: since Y only takes the values 0 and 1, use ggplot(d, aes(x = "", y =
# Y)) + geom_jitter(width = 0.3, height = 0) so the points don’t sit on top of
# each other, and geom_hline(yintercept = ...) for the flat lines.
p_train <- ggplot(train, aes(x = "", y = Y)) +
  geom_jitter(width = 0.3, height = 0) +
  geom_hline(yintercept = prop_1, color = "blue", linewidth = 1) +
  geom_hline(yintercept = 0.5, color = "gray40", linewidth = 1, linetype = "dashed") +
  labs(x = NULL, y = "Y (1 = defective)", title = "train",
       subtitle = "blue: predicted probability, gray dashed: threshold")

p_test <- ggplot(test, aes(x = "", y = Y)) +
  geom_jitter(width = 0.3, height = 0) +
  geom_hline(yintercept = prop_1, color = "blue", linewidth = 1) +
  geom_hline(yintercept = 0.5, color = "gray40", linewidth = 1, linetype = "dashed") +
  labs(x = NULL, y = "Y (1 = defective)", title = "test",
       subtitle = "blue: predicted probability, gray dashed: threshold")

p_train + p_test

# ==== prediction-extra-practice-12 [case_parts_base] ====
# Q8 Write a pipeline to compute the MCR, precision, and recall of this model
# on both the training set and the test set.
# Training set
train |>
  summarize(
    TP = sum(Y == 1 & Y_hat == 1),
    FP = sum(Y == 0 & Y_hat == 1),
    TN = sum(Y == 0 & Y_hat == 0),
    FN = sum(Y == 1 & Y_hat == 0)
  ) |>
  mutate(
    MCR = (FP + FN) / (TP + FP + TN + FN),
    Precision = TP / (TP + FP),
    Recall = TP / (TP + FN)
  )

# Test set
test |>
  summarize(
    TP = sum(Y == 1 & Y_hat == 1),
    FP = sum(Y == 0 & Y_hat == 1),
    TN = sum(Y == 0 & Y_hat == 0),
    FN = sum(Y == 1 & Y_hat == 0)
  ) |>
  mutate(
    MCR = (FP + FN) / (TP + FP + TN + FN),
    Precision = TP / (TP + FP),
    Recall = TP / (TP + FN)
  )

# ---- setup case_parts_feat ----
set.seed(2027)
n <- 150
train <- tibble(
  X_1 = round(runif(n, 150, 210)),
  X_2 = round(runif(n, 20, 60)),
  X_3 = round(runif(n, 20, 80)),
  X_4 = round(runif(n, 20, 60))
) |>
  mutate(Y = rbinom(n, 1, plogis(-4.2 + 0.01 * (X_1 - 180)^2 + 0.08 * (X_2 - 40) + 0.01 * (X_3 - 50)))) |>
  select(Y, X_1, X_2, X_3, X_4)
n <- 500
test <- tibble(
  X_1 = round(runif(n, 150, 210)),
  X_2 = round(runif(n, 20, 60)),
  X_3 = round(runif(n, 20, 80)),
  X_4 = round(runif(n, 20, 60))
) |>
  mutate(Y = rbinom(n, 1, plogis(-4.2 + 0.01 * (X_1 - 180)^2 + 0.08 * (X_2 - 40) + 0.01 * (X_3 - 50)))) |>
  select(Y, X_1, X_2, X_3, X_4)

# ==== prediction-extra-practice-13 [case_parts_feat] ====
# Want to work in RStudio instead? Download the datasets, parts_train.csv and
# parts_test.csv , put them in your working directory, and load them with:
# Reminder: all datasets and libraries are already loaded for you.
# Q1 If you could add only one feature to the model, which one would you add?
# Justify your answer with plots.
# Hint: for a binary target, compare the distribution of each feature between
# the defective parts and the fine parts, for example with histograms in two
# colors, one for each value of Y , in dodged position: ggplot(train, aes(x =
# X_1, fill = factor(Y))) + geom_histogram(position = "dodge", bins = 12) .
# The feature whose distribution shifts* the most between the two groups has
# the strongest linear association with Y .*
p1 <- ggplot(train, aes(x = X_1, fill = factor(Y))) +
  geom_histogram(position = "dodge", bins = 12) +
  labs(fill = "Y (1 = defective)")
p2 <- ggplot(train, aes(x = X_2, fill = factor(Y))) +
  geom_histogram(position = "dodge", bins = 12) +
  labs(fill = "Y (1 = defective)")
p3 <- ggplot(train, aes(x = X_3, fill = factor(Y))) +
  geom_histogram(position = "dodge", bins = 12) +
  labs(fill = "Y (1 = defective)")
p4 <- ggplot(train, aes(x = X_4, fill = factor(Y))) +
  geom_histogram(position = "dodge", bins = 12) +
  labs(fill = "Y (1 = defective)")

(p1 + p2) / (p3 + p4) + plot_layout(guides = "collect")

# ==== prediction-extra-practice-14 [case_parts_feat] ====
# Q2 Write code to fit one logistic regression model for each feature ( X_1 ,
# X_2 , X_3 , X_4 ; four models in total, each with a single feature). Compute
# the MCR, precision, and recall of each model on both the training set and
# the test set, using the usual decision threshold of 0.5.
# Hint: glm(Y ~ X_2, data = train, family = "binomial") fits a logistic
# regression, and predict(model, newdata = test, type = "response") gives
# predicted probabilities.
model_1 <- glm(Y ~ X_1, data = train, family = "binomial")
model_2 <- glm(Y ~ X_2, data = train, family = "binomial")
model_3 <- glm(Y ~ X_3, data = train, family = "binomial")
model_4 <- glm(Y ~ X_4, data = train, family = "binomial")

# Stack the predicted probabilities of every model on both sets, then summarize each group
bind_rows(
  train |> mutate(set = "train", feature = "X_1", Y_hat = predict(model_1, newdata = train, type = "response")),
  test |> mutate(set = "test", feature = "X_1", Y_hat = predict(model_1, newdata = test, type = "response")),
  train |> mutate(set = "train", feature = "X_2", Y_hat = predict(model_2, newdata = train, type = "response")),
  test |> mutate(set = "test", feature = "X_2", Y_hat = predict(model_2, newdata = test, type = "response")),
  train |> mutate(set = "train", feature = "X_3", Y_hat = predict(model_3, newdata = train, type = "response")),
  test |> mutate(set = "test", feature = "X_3", Y_hat = predict(model_3, newdata = test, type = "response")),
  train |> mutate(set = "train", feature = "X_4", Y_hat = predict(model_4, newdata = train, type = "response")),
  test |> mutate(set = "test", feature = "X_4", Y_hat = predict(model_4, newdata = test, type = "response"))
) |>
  mutate(decision = ifelse(Y_hat > 0.5, 1, 0)) |>
  group_by(feature, set) |>
  summarize(
    TP = sum(Y == 1 & decision == 1),
    FP = sum(Y == 0 & decision == 1),
    TN = sum(Y == 0 & decision == 0),
    FN = sum(Y == 1 & decision == 0),
    .groups = "drop"
  ) |>
  mutate(
    MCR = (FP + FN) / (TP + FP + TN + FN),
    Precision = TP / (TP + FP),
    Recall = TP / (TP + FN)
  ) |>
  select(feature, set, MCR, Precision, Recall)

# ==== prediction-extra-practice-15 [case_parts_feat] ====
# The decision threshold
# For the rest of this case study, use the model with only X_2 :
model_X_2 <- glm(Y ~ X_2, data = train, family = "binomial")
test_hat <- mutate(test, Y_hat = predict(model_X_2, newdata = test, type = "response"))

threshold_results <- bind_rows(
  test_hat |> mutate(threshold = 0.1),
  test_hat |> mutate(threshold = 0.2),
  test_hat |> mutate(threshold = 0.3),
  test_hat |> mutate(threshold = 0.4),
  test_hat |> mutate(threshold = 0.5),
  test_hat |> mutate(threshold = 0.6),
  test_hat |> mutate(threshold = 0.7),
  test_hat |> mutate(threshold = 0.8),
  test_hat |> mutate(threshold = 0.9)
) |>
  mutate(decision = ifelse(Y_hat > threshold, 1, 0)) |>
  group_by(threshold) |>
  summarize(
    TP = sum(Y == 1 & decision == 1),
    FP = sum(Y == 0 & decision == 1),
    TN = sum(Y == 0 & decision == 0),
    FN = sum(Y == 1 & decision == 0)
  ) |>
  mutate(
    MCR = (FP + FN) / (TP + FP + TN + FN),
    Precision = TP / (TP + FP),
    Recall = TP / (TP + FN)
  )

threshold_results |> select(threshold, MCR, Precision, Recall)

ggplot(threshold_results, aes(x = threshold)) +
  geom_line(aes(y = MCR, color = "MCR"), linewidth = 1) +
  geom_line(aes(y = Precision, color = "Precision"), linewidth = 1) +
  geom_line(aes(y = Recall, color = "Recall"), linewidth = 1) +
  scale_color_manual(values = c("MCR" = "black", "Precision" = "blue", "Recall" = "red")) +
  labs(y = NULL, color = NULL)

# ==== prediction-extra-practice-16 [case_parts_feat] ====
# Q6 Compute the MCR, precision, and recall of this model on test_hat for
# thresholds from 0.1 to 0.9, in steps of 0.1.
# Hint: mutate(decision = ifelse(Y_hat > 0.3, 1, 0)) makes the decisions for
# one threshold, and you can repeat the pipeline for each threshold. Or stack
# copies of test_hat with bind_rows() , each with its own threshold column,
# and use group_by(threshold) .
model_X_2 <- glm(Y ~ X_2, data = train, family = "binomial")
test_hat <- mutate(test, Y_hat = predict(model_X_2, newdata = test, type = "response"))

threshold_results <- bind_rows(
  test_hat |> mutate(threshold = 0.1),
  test_hat |> mutate(threshold = 0.2),
  test_hat |> mutate(threshold = 0.3),
  test_hat |> mutate(threshold = 0.4),
  test_hat |> mutate(threshold = 0.5),
  test_hat |> mutate(threshold = 0.6),
  test_hat |> mutate(threshold = 0.7),
  test_hat |> mutate(threshold = 0.8),
  test_hat |> mutate(threshold = 0.9)
) |>
  mutate(decision = ifelse(Y_hat > threshold, 1, 0)) |>
  group_by(threshold) |>
  summarize(
    TP = sum(Y == 1 & decision == 1),
    FP = sum(Y == 0 & decision == 1),
    TN = sum(Y == 0 & decision == 0),
    FN = sum(Y == 1 & decision == 0)
  ) |>
  mutate(
    MCR = (FP + FN) / (TP + FP + TN + FN),
    Precision = TP / (TP + FP),
    Recall = TP / (TP + FN)
  )

threshold_results |> select(threshold, MCR, Precision, Recall)

ggplot(threshold_results, aes(x = threshold)) +
  geom_line(aes(y = MCR, color = "MCR"), linewidth = 1) +
  geom_line(aes(y = Precision, color = "Precision"), linewidth = 1) +
  geom_line(aes(y = Recall, color = "Recall"), linewidth = 1) +
  scale_color_manual(values = c("MCR" = "black", "Precision" = "blue", "Recall" = "red")) +
  labs(y = NULL, color = NULL)

# ---- setup case_parts_over ----
set.seed(2027)
n <- 150
train <- tibble(
  X_1 = round(runif(n, 150, 210)),
  X_2 = round(runif(n, 20, 60)),
  X_3 = round(runif(n, 20, 80)),
  X_4 = round(runif(n, 20, 60))
) |>
  mutate(Y = rbinom(n, 1, plogis(-4.2 + 0.01 * (X_1 - 180)^2 + 0.08 * (X_2 - 40) + 0.01 * (X_3 - 50)))) |>
  select(Y, X_1, X_2, X_3, X_4)
n <- 500
test <- tibble(
  X_1 = round(runif(n, 150, 210)),
  X_2 = round(runif(n, 20, 60)),
  X_3 = round(runif(n, 20, 80)),
  X_4 = round(runif(n, 20, 60))
) |>
  mutate(Y = rbinom(n, 1, plogis(-4.2 + 0.01 * (X_1 - 180)^2 + 0.08 * (X_2 - 40) + 0.01 * (X_3 - 50)))) |>
  select(Y, X_1, X_2, X_3, X_4)

# ==== prediction-extra-practice-17 [case_parts_over] ====
# We keep working with the defective parts data, with the features X_1 , X_2 ,
# X_3 , and X_4 .
# Want to work in RStudio instead? Download the datasets, parts_train.csv and
# parts_test.csv , put them in your working directory, and load them with:
# Reminder: all datasets and libraries are already loaded for you.
# Q1 Fit a logistic regression that uses all four features. Compute its MCR,
# precision, and recall on the training and test sets (threshold 0.5). Is
# there overfitting yet?
model_all <- glm(Y ~ X_1 + X_2 + X_3 + X_4, data = train, family = "binomial")

bind_rows(
  train |> mutate(set = "train", Y_hat = predict(model_all, newdata = train, type = "response")),
  test |> mutate(set = "test", Y_hat = predict(model_all, newdata = test, type = "response"))
) |>
  mutate(decision = ifelse(Y_hat > 0.5, 1, 0)) |>
  group_by(set) |>
  summarize(
    TP = sum(Y == 1 & decision == 1),
    FP = sum(Y == 0 & decision == 1),
    TN = sum(Y == 0 & decision == 0),
    FN = sum(Y == 1 & decision == 0)
  ) |>
  mutate(
    MCR = (FP + FN) / (TP + FP + TN + FN),
    Precision = TP / (TP + FP),
    Recall = TP / (TP + FN)
  ) |>
  select(set, MCR, Precision, Recall)

# ==== prediction-extra-practice-18 [case_parts_over] ====
# Q3 Replace that feature by a polynomial of itself in the logistic regression
# (keeping the other three features), and keep increasing the degree. Record
# the MCR on the training and test sets for each degree, until you see clear
# signs of overfitting.
# Hint: glm(Y ~ X_1 + X_2 + X_3 + poly(X_4, 5), data = train, family =
# "binomial") uses a polynomial of degree 5 in X_4 . Try degrees like 1, 2, 3,
# 5, 7, 9, 11, 13, 15. At high degrees glm() may print warnings such as
# “fitted probabilities numerically 0 or 1 occurred”: that is itself a symptom
# of a model that has become too flexible.
model_d1 <- glm(Y ~ X_1 + X_2 + X_3 + poly(X_4, 1), data = train, family = "binomial")
model_d3 <- glm(Y ~ X_1 + X_2 + X_3 + poly(X_4, 3), data = train, family = "binomial")
model_d5 <- glm(Y ~ X_1 + X_2 + X_3 + poly(X_4, 5), data = train, family = "binomial")
model_d10 <- glm(Y ~ X_1 + X_2 + X_3 + poly(X_4, 10), data = train, family = "binomial")
model_d15 <- glm(Y ~ X_1 + X_2 + X_3 + poly(X_4, 15), data = train, family = "binomial")

overfit_X_4 <- bind_rows(
  train |> mutate(set = "train", degree = 1, Y_hat = predict(model_d1, newdata = train, type = "response")),
  test |> mutate(set = "test", degree = 1, Y_hat = predict(model_d1, newdata = test, type = "response")),
  train |> mutate(set = "train", degree = 3, Y_hat = predict(model_d3, newdata = train, type = "response")),
  test |> mutate(set = "test", degree = 3, Y_hat = predict(model_d3, newdata = test, type = "response")),
  train |> mutate(set = "train", degree = 5, Y_hat = predict(model_d5, newdata = train, type = "response")),
  test |> mutate(set = "test", degree = 5, Y_hat = predict(model_d5, newdata = test, type = "response")),
  train |> mutate(set = "train", degree = 10, Y_hat = predict(model_d10, newdata = train, type = "response")),
  test |> mutate(set = "test", degree = 10, Y_hat = predict(model_d10, newdata = test, type = "response")),
  train |> mutate(set = "train", degree = 15, Y_hat = predict(model_d15, newdata = train, type = "response")),
  test |> mutate(set = "test", degree = 15, Y_hat = predict(model_d15, newdata = test, type = "response"))
) |>
  mutate(decision = ifelse(Y_hat > 0.5, 1, 0)) |>
  group_by(set, degree) |>
  summarize(
    TP = sum(Y == 1 & decision == 1),
    FP = sum(Y == 0 & decision == 1),
    TN = sum(Y == 0 & decision == 0),
    FN = sum(Y == 1 & decision == 0),
    .groups = "drop"
  ) |>
  mutate(
    MCR = (FP + FN) / (TP + FP + TN + FN),
    Precision = TP / (TP + FP),
    Recall = TP / (TP + FN)
  )

overfit_X_4 |> select(set, degree, MCR, Precision, Recall)

p_X_4 <- ggplot(overfit_X_4, aes(x = degree, y = MCR, color = set)) +
  geom_line() +
  geom_point() +
  labs(title = "X_4")

p_X_4

# ==== prediction-extra-practice-19 [case_parts_over] ====
# Q4 (Bonus) Repeat with a different feature, for example X_2 . Does it
# overfit more slowly? Was your intuition from Q2 right?
model_X_2_d1 <- glm(Y ~ X_1 + X_3 + X_4 + poly(X_2, 1), data = train, family = "binomial")
model_X_2_d3 <- glm(Y ~ X_1 + X_3 + X_4 + poly(X_2, 3), data = train, family = "binomial")
model_X_2_d5 <- glm(Y ~ X_1 + X_3 + X_4 + poly(X_2, 5), data = train, family = "binomial")
model_X_2_d10 <- glm(Y ~ X_1 + X_3 + X_4 + poly(X_2, 10), data = train, family = "binomial")
model_X_2_d15 <- glm(Y ~ X_1 + X_3 + X_4 + poly(X_2, 15), data = train, family = "binomial")

overfit_X_2 <- bind_rows(
  train |> mutate(set = "train", degree = 1, Y_hat = predict(model_X_2_d1, newdata = train, type = "response")),
  test |> mutate(set = "test", degree = 1, Y_hat = predict(model_X_2_d1, newdata = test, type = "response")),
  train |> mutate(set = "train", degree = 3, Y_hat = predict(model_X_2_d3, newdata = train, type = "response")),
  test |> mutate(set = "test", degree = 3, Y_hat = predict(model_X_2_d3, newdata = test, type = "response")),
  train |> mutate(set = "train", degree = 5, Y_hat = predict(model_X_2_d5, newdata = train, type = "response")),
  test |> mutate(set = "test", degree = 5, Y_hat = predict(model_X_2_d5, newdata = test, type = "response")),
  train |> mutate(set = "train", degree = 10, Y_hat = predict(model_X_2_d10, newdata = train, type = "response")),
  test |> mutate(set = "test", degree = 10, Y_hat = predict(model_X_2_d10, newdata = test, type = "response")),
  train |> mutate(set = "train", degree = 15, Y_hat = predict(model_X_2_d15, newdata = train, type = "response")),
  test |> mutate(set = "test", degree = 15, Y_hat = predict(model_X_2_d15, newdata = test, type = "response"))
) |>
  mutate(decision = ifelse(Y_hat > 0.5, 1, 0)) |>
  group_by(set, degree) |>
  summarize(MCR = mean(Y != decision), .groups = "drop")

p_X_2 <- ggplot(overfit_X_2, aes(x = degree, y = MCR, color = set)) +
  geom_line() +
  geom_point() +
  labs(title = "X_2")

p_X_4 + p_X_2

##############################################################################
# Causation extra practice  (https://stat20.berkeley.edu/fall-2026/extras/causation-extra-practice.html)
##############################################################################

# ---- setup causation-extra-practice:global ----
library(dplyr)
library(ggplot2)
students <- tibble(
  name = c("Ana", "Ben", "Cleo", "Dev", "Eli", "Fay", "Gus", "Hana"),
  D = c(1, 1, 1, 1, 0, 0, 0, 0),
  GPA = c(3.0, 3.4, 3.6, 3.2, 3.1, 3.5, 2.9, 3.3),
  first_year = c(1, 0, 0, 1, 0, 0, 0, 1),
  Y = c(78, 85, 90, 80, 74, 84, 70, 79)
)

# ==== causation-extra-practice-1 [causation-extra-practice:global] ====
# This is the same data as in “Covariate balance by hand”, stored in a
# dataframe called students , with columns name , D , GPA , first_year , and Y
# . Use code to check your pen-and-paper answers.
# All libraries and datasets have already been loaded for you.
# Q1 Write a pipeline that computes the average exam score Y of the treated
# and of the controls. Use it to compute the estimate of the ATE.
students |>
  group_by(D) |>
  summarize(mean_Y = mean(Y))

# ==== causation-extra-practice-2 [causation-extra-practice:global] ====
# Q2 Visualize the exam scores of the two groups.
# Hint: ggplot(students, aes(x = factor(D), y = Y)) + geom_jitter(width = 0.1,
# height = 0) puts the treated and the controls side by side.
ggplot(students, aes(x = factor(D), y = Y)) +
  geom_jitter(width = 0.1, height = 0) +
  labs(x = "D (1 = meditated)", y = "Y (exam score, %)")

# ==== causation-extra-practice-3 [causation-extra-practice:global] ====
# Q3 Write a pipeline that computes the mean and the variance of GPA and of
# first_year in each group. Use the output to compute the two SMDs with a
# calculator, and check them against your pen-and-paper answers.
students |>
  group_by(D) |>
  summarize(
    mean_GPA = mean(GPA),
    var_GPA = var(GPA),
    mean_first_year = mean(first_year),
    var_first_year = var(first_year)
  )

##############################################################################
# Finals R drills  (Finals practice sheet)
##############################################################################

# ---- setup finals_r_drills ----
library(dplyr)
library(ggplot2)
options(scipen = 999, width = 80)
commuters_df <- tibble(
  badge_id = 5001:5006,
  mode = c("Bus", "Bus", "Bike", "Bus", "Bike", "Bus"),
  commute_min = c(32, 24, 18, 28, 22, 36)
)
penguins_small <- tibble(
  species = c("Adelie", "Chinstrap", "Gentoo", "Adelie", "Gentoo", "Chinstrap"),
  year = c(2008, 2008, 2007, 2007, 2008, 2007),
  body_mass_g = c(3700, 3500, 5000, 3900, NA, 3800),
  bill_length_mm = c(39.1, 46.5, 46.1, 38.9, 48.7, 50.0),
  height = c(18, 17, 15, 19, 16, 17)
)
set.seed(20)
null_dist_coffee <- tibble(stat = rbinom(1000, size = 50, prob = 0.80) / 50)
null_dist_trial <- tibble(stat = rnorm(1000, mean = 0, sd = 0.08))
study <- tibble(
  treat = c(rep(TRUE, 6), rep(FALSE, 6)),
  gpa = c(3.2, 3.5, 3.8, 3.1, 3.6, 3.4, 3.0, 3.3, 3.7, 2.9, 3.5, 3.2),
  units = c(15, 16, 14, 13, 17, 15, 14, 16, 13, 15, 16, 14),
  standing = factor(rep(c("Frosh", "Soph", "Junior"), 4))
)
ad_train <- tibble(
  ad_k = c(2, 4, 6, 3, 5, 7, 2, 5, 8, 3, 6, 4),
  region = factor(rep(c("East", "North", "West"), each = 4)),
  sales = c(12, 18, 25, 15, 22, 27, 16, 23, 31, 14, 24, 19),
  converted = c(0, 1, 1, 0, 0, 1, 0, 1, 1, 0, 0, 1)
)
ad_test <- tibble(ad_k = c(4, 6), region = factor(c("East", "North"), levels = c("East", "North", "West")))

# ==== finals-r-drills-1 [finals_r_drills] ====
# This broken pipeline has four errors: commuters_df |> select(mode == Bus) |>
# summarize(avg = mean("commute_min")) |> group_by(mode). Fill the three
# blanks so it keeps "Bus" rows, groups by mode, computes avg =
# mean(commute_min), and pulls avg.
commuters_df |>
  filter(mode == "Bus") |>
  group_by(mode) |>
  summarize(avg = mean(commute_min)) |>
  pull(avg)

# ==== finals-r-drills-2 [finals_r_drills] ====
# Rewrite penguins_small |> group_by(species) |> summarize(med_mass =
# median(body_mass_g, na.rm = TRUE)) as a non-piped nested call, sort
# alphabetically by species, and also sort penguins_small ascending by year
# then descending by height.
med_tbl <- arrange(
  summarize(group_by(penguins_small, species), med_mass = median(body_mass_g, na.rm = TRUE)),
  species
)
sorted_tbl <- arrange(penguins_small, year, desc(height))
cat(med_tbl$med_mass, "|", head(sorted_tbl$height, 3), "\n")

# ==== finals-r-drills-3 [finals_r_drills] ====
# Fix the recycling filter species == c("Adelie", "Gentoo"), the quoted mean
# mean("bill_length_mm"), and the constant color bug so points are plotted in
# real blue rather than mapped inside aes().
ans <- penguins_small |>
  filter(species %in% c("Adelie", "Gentoo")) |>
  summarize(avg = mean(bill_length_mm, na.rm = TRUE))
p <- ggplot(penguins_small, aes(x = bill_length_mm, y = body_mass_g)) +
  geom_point(color = "blue")
cat(round(ans$avg, 2), p$layers[[1]]$aes_params$colour, "\n")

# ==== finals-r-drills-4 [finals_r_drills] ====
# Keeping set.seed(20), fill the four blanks: (1) single product of two fair
# \(4\)-sided dice, (2) single sum of two fair \(6\)-sided dice, (3) count of
# resolved calls in \(25\) independent trials with a \(75\%\) resolution rate
# using the 4-ticket box c(0, 1, 1, 1), and (4) exact \(P(X\ge 2)\) for
# \(X\sim\mathrm{Binomial}(5, 0.20)\) using pbinom().
set.seed(20)
d4_prod <- prod(sample(1:4, size = 2, replace = TRUE))
d6_sum  <- sum(sample(1:6, size = 2, replace = TRUE))
calls25 <- sum(sample(c(0, 1, 1, 1), size = 25, replace = TRUE))
p_ge_2  <- 1 - pbinom(1, size = 5, prob = 0.20)
cat(d4_prod, d6_sum, calls25, round(p_ge_2, 5), "\n")

# ==== finals-r-drills-5 [finals_r_drills] ====
# Fill the two blanks: (1) \(P(4\text{ defective})\) when \(6\) laptops are
# drawn without replacement from \(30\) laptops containing \(12\) defective
# units, and (2) \(P(\text{first defect on the }4\text{th test})\) when parts
# fail independently with rate \(p=0.25\).
p_hyp  <- dhyper(x = 4, m = 12, n = 18, k = 6)
p_geom <- dgeom(x = 3, prob = 0.25)
cat(round(p_hyp, 6), round(p_geom, 6), "\n")

# ==== finals-r-drills-6 [finals_r_drills] ====
# Compute the two-sided \(p\)-value (twice the smaller one-sided tail, capped
# at \(1\)) using summarize(p_val = ...) on case (1) null_dist_coffee centered
# at \(0.80\) with obs_stat = 0.68, and case (2) null_dist_trial centered at
# \(0\) with obs_diff = 0.14.
p_coffee <- null_dist_coffee |> summarize(p_val = min(1, 2 * mean(stat <= 0.68))) |> pull(p_val)
p_trial  <- null_dist_trial  |> summarize(p_val = min(1, 2 * mean(stat >= 0.14))) |> pull(p_val)
cat(round(p_coffee, 4), round(p_trial, 4), "\n")

# ==== finals-r-drills-7 [finals_r_drills] ====
# Construct the numeric predictor matrix X on study from predictors gpa,
# units, and 3-level factor standing ("Frosh", "Soph", "Junior"), dropping the
# intercept column of \(1\)s for Match(..., Weight = 1).
X <- model.matrix(~ gpa + units + standing, data = study)[, -1]
cat(ncol(X), paste(colnames(X), collapse = ","), "\n")

# ==== finals-r-drills-8 [finals_r_drills] ====
# Fit (1) m1 predicting sales from ad_k interacting with region on ad_train,
# (2) logistic model m2 predicting converted from ad_k + region, and (3)
# predicted probabilities on ad_test.
m1 <- lm(sales ~ ad_k * region, data = ad_train)
m2 <- glm(converted ~ ad_k + region, data = ad_train, family = "binomial")
p_hat <- predict(m2, newdata = ad_test, type = "response")
cat(length(coef(m1)), paste(round(p_hat, 4), collapse = ","), "\n")
