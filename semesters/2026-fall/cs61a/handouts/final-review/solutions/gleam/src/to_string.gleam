// Expression to String (Homework 8, Q1): https://cs61a.org/fa26/hw/hw08/
// An Expr is a variable, a number, or a Binary expression with an operator and
// two operands. Implement to_string, which returns an expression as text.
// Every Binary is written in parentheses with one space on each side of the
// operator, even where the parentheses are not needed: Binary(Mul, Var("x"),
// Binary(Add, N(2), N(3))) becomes "(x * (2 + 3))".
// Hint:
// int.to_string converts an Int to a String, <> joins strings, and symbol
// gives the text of each operator.
import gleam/int

pub type Operator {
  Add
  Sub
  Mul
  Div
}

pub type Expr {
  Var(String)
  N(Int)
  Binary(Operator, Expr, Expr)
}

pub fn symbol(operator: Operator) -> String {
  case operator {
    Add -> "+"
    Sub -> "-"
    Mul -> "*"
    Div -> "/"
  }
}

pub fn calculate(operator: Operator, a: Int, b: Int) -> Int {
  case operator {
    Add -> a + b
    Sub -> a - b
    Mul -> a * b
    Div -> a / b
  }
}

// to_string(Binary(Mul, Var("x"), Binary(Add, N(2), N(3)))) == "(x * (2 + 3))"
// to_string(Binary(Add, Binary(Add, N(1), N(2)), Binary(Add, N(3), N(4)))) == "((1 + 2) + (3 + 4))"
pub fn to_string(expr: Expr) -> String {
  case expr {
    Var(name) -> name
    N(n) -> int.to_string(n)
    Binary(operator, left, right) ->
      "(" <> to_string(left) <> " " <> symbol(operator) <> " " <> to_string(right) <> ")"
  }
}
