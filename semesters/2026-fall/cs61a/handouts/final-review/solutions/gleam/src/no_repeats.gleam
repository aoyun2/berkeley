// No Repeats (Discussion 9, Q2): https://cs61a.org/fa26/discussions/disc09/
// Implement no_repeats, which takes a list of integers s and returns the
// distinct elements of s in the order they first appear: the first copy of
// each element is kept and the later copies are removed.
// Hint:
// list.filter(xs, keep) keeps the elements for which keep returns True. Keep
// the first element, remove its other copies from the rest with fn(x) { x !=
// first }, and recurse.
import gleam/list

// no_repeats([5, 4, 5, 4, 2, 2]) == [5, 4, 2]
pub fn no_repeats(s: List(Int)) -> List(Int) {
  case s {
    [] -> []
    [first, ..rest] -> [first, ..no_repeats(list.filter(rest, fn(x) { x != first }))]
  }
}
