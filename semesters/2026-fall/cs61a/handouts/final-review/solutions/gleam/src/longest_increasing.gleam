// Longest Increasing Sublist (Homework 7, Q5): https://cs61a.org/fa26/hw/hw07/
// Implement longest_increasing, which takes a list of integers s and returns
// the longest sublist of s whose elements are strictly increasing. A sublist
// keeps the elements in their order in s but need not use adjacent elements.
// Assume the longest such sublist is unique.
// For example, longest_increasing([3, 1, 2]) is [1, 2], and
// longest_increasing([2, 2, 2]) is [2] because equal elements are not
// increasing.
// Hint:
// Either the first element is in the answer, and then only larger later
// elements can follow it (list.filter keeps those), or it is not. Compare the
// two candidates with list.length.
import gleam/list

// longest_increasing([1, 2, 3, 4, 9, 3, 4, 1, 10, 5]) == [1, 2, 3, 4, 9, 10]
// longest_increasing([3, 1, 2]) == [1, 2]
// longest_increasing([2, 2, 2]) == [2]
pub fn longest_increasing(s: List(Int)) -> List(Int) {
  case s {
    [] -> []
    [first, ..rest] -> {
      let with_first = [first, ..longest_increasing(list.filter(rest, fn(x) { x > first }))]
      let without_first = longest_increasing(rest)
      case list.length(with_first) >= list.length(without_first) {
        True -> with_first
        False -> without_first
      }
    }
  }
}
