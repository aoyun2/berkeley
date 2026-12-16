// Largest Digit
// Implement largest_digit, which takes a non-negative integer n and returns
// its largest digit. Gleam has no loops, so the repetition is a recursive
// helper that carries the best digit found so far.
// In Gleam, n / 10 on integers drops the last digit and n % 10 is the last
// digit.
// largest_digit(3820) == 8
// largest_digit(7) == 7
// largest_digit(0) == 0
pub fn largest_digit(n: Int) -> Int {
  largest_from(n / 10, n % 10)
}

fn largest_from(n: Int, best: Int) -> Int {
  case n {
    0 -> best
    _ ->
      case n % 10 > best {
        True -> largest_from(n / 10, n % 10)
        False -> largest_from(n / 10, best)
      }
  }
}
