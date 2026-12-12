// Pairs (Homework 7, Q4): https://cs61a.org/fa26/hw/hw07/
// Implement pairs, which takes a list s and returns whether it is made up of
// adjacent pairs of equal elements: the elements at positions 0 and 1 are
// equal, those at 2 and 3 are equal, and so on. An empty list qualifies; a
// list of odd length does not.
// Hint:
// Use a case on the list: [] matches the empty list, [_] a list of one
// element, and [a, b, ..rest] a list of at least two.
// pairs([1, 1, 5, 5, 3, 3]) == True
// pairs([5, 5, 5, 5]) == True
// pairs([1, 2, 1, 2]) == False
// pairs([1, 2, 2, 3, 3, 1]) == False
// pairs([1, 1, 2]) == False
// pairs([]) == True
pub fn pairs(s: List(a)) -> Bool {
  case s {
    [] -> True
    [_] -> False
    [a, b, ..tail] -> a == b && pairs(tail)
  }
}
