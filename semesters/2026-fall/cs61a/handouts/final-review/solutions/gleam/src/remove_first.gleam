// Remove First
// Implement the missing cases of remove_first, which takes a list s and a
// value x and returns s without its first element equal to x. Later elements
// equal to x stay.
// remove_first([3, 4, 3, 4], 3) == [4, 3, 4]
// remove_first([1, 2], 9) == [1, 2]
pub fn remove_first(s: List(Int), x: Int) -> List(Int) {
  case s {
    [] -> []
    [first, ..rest] if first == x -> rest
    [first, ..rest] -> [first, ..remove_first(rest, x)]
  }
}
