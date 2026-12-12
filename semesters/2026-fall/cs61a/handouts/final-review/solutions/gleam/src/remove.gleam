// Remove (Lab 8, Q2): https://cs61a.org/fa26/labs/lab08/
// Implement remove, which takes a list of integers s and an integer x and
// returns the elements of s that are not equal to x, in their original order.
// Hint:
// A case pattern can have a guard: [first, ..rest] if first == x matches a
// non-empty list whose first element is x.
// remove([3, 4, 3, 4, 4, 3], 3) == [4, 4, 4]
// remove([3, 4, 3, 4, 4, 3], 4) == [3, 3, 3]
// remove([1, 3, 2], 42) == [1, 3, 2]
pub fn remove(s: List(Int), x: Int) -> List(Int) {
  case s {
    [] -> []
    [first, ..rest] if first == x -> remove(rest, x)
    [first, ..rest] -> [first, ..remove(rest, x)]
  }
}
