// Pair Up (Lab 8, Q3): https://cs61a.org/fa26/labs/lab08/
// Implement pair_up, which takes a list s and returns a list of lists that
// together contain the elements of s in order, where
// - every list except the last has exactly 2 elements,
// - the last list has 0 to 3 elements, and
// - if there is more than one list, the last list has 2 or 3 elements.
// For example, pair_up([3, 4, 5, 6, 7, 8, 9]) is [[3, 4], [5, 6], [7, 8, 9]]
// and pair_up([]) is [[]].
// Hint:
// A list of 3 or fewer elements becomes [s]. The pattern [first, second,
// third, fourth, ..rest] matches lists of at least 4; put [first, second] in
// front of the result for the remaining elements.
// pair_up([3, 4, 5, 6, 7, 8]) == [[3, 4], [5, 6], [7, 8]]
// pair_up([3, 4, 5, 6, 7, 8, 9]) == [[3, 4], [5, 6], [7, 8, 9]]
// pair_up([1, 2, 3]) == [[1, 2, 3]]
// pair_up([1]) == [[1]]
// pair_up([]) == [[]]
pub fn pair_up(s: List(a)) -> List(List(a)) {
  case s {
    [first, second, third, fourth, ..rest] ->
      [[first, second], ..pair_up([third, fourth, ..rest])]
    _ -> [s]
  }
}
