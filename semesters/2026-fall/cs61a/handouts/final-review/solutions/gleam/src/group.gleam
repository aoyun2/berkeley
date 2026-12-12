// Group (Discussion 12, Q2): https://cs61a.org/fa26/discussions/disc12/
// Implement group, which takes a list s and a positive integer n and splits s
// into consecutive lists of n elements, except that the last list may be
// shorter. For example, group([1, 2, 3, 4, 5, 6, 7, 8], 3) is [[1, 2, 3], [4,
// 5, 6], [7, 8]].
// Also implement the helper take, which returns a tuple of the first n
// elements of s (or all of s, if it is shorter) and the remaining elements. A
// tuple is written #(a, b) and can be taken apart with let #(first, rest) =
// take(s, n).
// Hint:
// group: take the first group, then put it in front of the groups of what is
// left. take: taking 0 elements takes nothing; otherwise take n - 1 elements
// from the rest of the list and put the first element in front of them.
// take([1, 2, 3, 4, 5], 2) == #([1, 2], [3, 4, 5])
pub fn take(s: List(a), n: Int) -> #(List(a), List(a)) {
  case s, n {
    [], _ | _, 0 -> #([], s)
    [first, ..rest], _ -> {
      let #(front, back) = take(rest, n - 1)
      #([first, ..front], back)
    }
  }
}

// group([1, 2, 3, 4, 5, 6, 7, 8], 3) == [[1, 2, 3], [4, 5, 6], [7, 8]]
// group([1, 2], 3) == [[1, 2]]
// group([], 3) == []
pub fn group(s: List(a), n: Int) -> List(List(a)) {
  case s {
    [] -> []
    _ -> {
      let #(front, back) = take(s, n)
      [front, ..group(back, n)]
    }
  }
}
