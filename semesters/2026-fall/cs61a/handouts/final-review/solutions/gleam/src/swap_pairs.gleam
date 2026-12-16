// Swap Pairs
// Implement swap_pairs, which takes a list and returns a list with the first
// and second elements swapped, the third and fourth swapped, and so on. A last
// element without a partner stays at the end.
// swap_pairs([1, 2, 3, 4, 5]) == [2, 1, 4, 3, 5]
// swap_pairs([7]) == [7]
pub fn swap_pairs(s: List(a)) -> List(a) {
  case s {
    [a, b, ..rest] -> [b, a, ..swap_pairs(rest)]
    _ -> s
  }
}
