// Repeat (Discussion 8, Q4): https://cs61a.org/fa26/discussions/disc08/
// Implement repeat, which takes a function f from Int to Int and a non-
// negative integer n. It returns a function that takes x and applies f to it n
// times in a row. Applying it zero times leaves x unchanged.
// For example, with square defined as fn(x) { x * x }, repeat(square, 2)(5) is
// 625.
// Hint:
// Inside the returned function of x, when n is positive, repeat(f, n - 1)
// gives a function that applies f one fewer time; apply it, then apply f once
// more.
// let square = fn(x) { x * x }
// repeat(square, 2)(5) == 625
// repeat(square, 3)(3) == 6561
// repeat(square, 1)(7) == 49
// repeat(square, 0)(7) == 7
pub fn repeat(f: fn(Int) -> Int, n: Int) -> fn(Int) -> Int {
  case n {
    0 -> fn(x) { x }
    _ -> fn(x) { repeat(f, n - 1)(f(x)) }
  }
}
