// Is Sorted
// Implement is_sorted, which takes a list of integers and returns True when
// each element is at most the element after it. Lists with fewer than two
// elements are sorted.
// is_sorted([1, 2, 2, 5]) == True
// is_sorted([3, 1]) == False
// is_sorted([]) == True
pub fn is_sorted(s: List(Int)) -> Bool {
  case s {
    [a, b, ..rest] -> a <= b && is_sorted([b, ..rest])
    _ -> True
  }
}
