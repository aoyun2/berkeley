// Find Repeated (Discussion 9, Q3): https://cs61a.org/fa26/discussions/disc09/
// Implement find_repeated, which takes a list s and a positive integer n. It
// returns Ok(x) for the first item x to reach n appearances as the list is
// read from the front, or Error(Nil) if no item appears n times.
// For example, find_repeated([1, 2, 2, 1], 2) is Ok(2): the second 2 comes
// before the second 1.
// find_repeated is written for you; it calls the helper finder, whose argument
// counts records how many times each item has appeared so far. dict.get(d,
// key) returns Ok(value) or Error(Nil), and dict.insert(d, key, value) returns
// a new dictionary.
// Hint:
// For [x, ..rest], look up x in counts (0 if absent) and add 1. If that count
// is n, return Ok(x); otherwise continue on rest with the updated counts.
import gleam/dict.{type Dict}

// find_repeated([1, 2, 2, 1], 2) == Ok(2)
// find_repeated([1, 2, 3], 2) == Error(Nil)
pub fn find_repeated(s: List(a), n: Int) -> Result(a, Nil) {
  finder(s, n, dict.new())
}

pub fn finder(s: List(a), n: Int, counts: Dict(a, Int)) -> Result(a, Nil) {
  case s {
    [] -> Error(Nil)
    [first, ..rest] -> {
      let count = case dict.get(counts, first) {
        Ok(k) -> k + 1
        Error(Nil) -> 1
      }
      case count >= n {
        True -> Ok(first)
        False -> finder(rest, n, dict.insert(counts, first, count))
      }
    }
  }
}
