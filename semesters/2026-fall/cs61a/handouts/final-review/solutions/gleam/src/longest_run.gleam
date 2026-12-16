// Longest Run
// Implement the helper run so that longest_run returns the length of the
// longest run of equal adjacent elements. run(s, last, current, best) gets the
// rest of the list, the previous element, the length of the run that ends at
// that element, and the longest run so far.
// For example, [1, 1, 2, 2, 2, 1] has runs of lengths 2, 3 and 1, so the
// answer is 3.
// Hint:
// Each new element either continues the current run (it equals last) or starts
// a new run of length 1. Update best whenever the current run grows past it.
// longest_run([1, 1, 2, 2, 2, 1]) == 3
// longest_run([5]) == 1
// longest_run([]) == 0
pub fn longest_run(s: List(a)) -> Int {
  case s {
    [] -> 0
    [first, ..rest] -> run(rest, first, 1, 1)
  }
}

fn run(s: List(a), last: a, current: Int, best: Int) -> Int {
  case s {
    [] -> best
    [x, ..rest] if x == last -> {
      let current = current + 1
      case current > best {
        True -> run(rest, x, current, current)
        False -> run(rest, x, current, best)
      }
    }
    [x, ..rest] -> run(rest, x, 1, best)
  }
}
