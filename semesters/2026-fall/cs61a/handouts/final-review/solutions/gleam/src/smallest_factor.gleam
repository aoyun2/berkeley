// Smallest Factor (Homework 7, Q2): https://cs61a.org/fa26/hw/hw07/
// Implement smallest_factor, which takes an integer n greater than 1 and
// returns the smallest factor of n that is greater than 1. Search upward from
// 2 until a number divides n.
// For example, smallest_factor(51) is 3, smallest_factor(49) is 7, and
// smallest_factor(13) is 13.
// Gleam has no named functions inside other functions, and an anonymous
// function cannot call itself, so a recursive helper must be defined outside
// smallest_factor.
// Hint:
// n % k == 0 when k evenly divides n. A helper that takes the candidate factor
// k can try k and then k + 1.
// smallest_factor(51) == 3
// smallest_factor(49) == 7
// smallest_factor(13) == 13
pub fn smallest_factor(n: Int) -> Int {
  factor_from(n, 2)
}

fn factor_from(n: Int, k: Int) -> Int {
  case n % k == 0 {
    True -> k
    False -> factor_from(n, k + 1)
  }
}
