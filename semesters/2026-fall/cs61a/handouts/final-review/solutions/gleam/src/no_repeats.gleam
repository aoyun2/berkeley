// No Repeats
// Implement no_repeats, which takes a list of integers s and returns the
// distinct elements of s in the order they first appear: the first copy of
// each element is kept and the later copies are removed.
// Hint:
// At each non-empty list, keep the head element once and strip all later
// occurrences of it from the tail using list.filter before recursing.
import gleam/list

// no_repeats([5, 4, 5, 4, 2, 2]) == [5, 4, 2]
pub fn no_repeats(s: List(Int)) -> List(Int) {
  case s {
    [] -> []
    [first, ..rest] -> [first, ..no_repeats(list.filter(rest, fn(x) { x != first }))]
  }
}
