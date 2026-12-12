// Evaluate (Homework 8, Q2): https://cs61a.org/fa26/hw/hw08/
// Implement eval, which takes an Expr and a dictionary bindings from variable
// names to integers. It returns Ok of the value of the expression, or
// Error(NameNotFound(name)) if the expression uses a variable that is not in
// bindings.
// The Binary case is started for you: it evaluates both operands and matches
// the two results, and an error in either one becomes the result. Fill in the
// case where both succeed using calculate, and handle numbers and variables.
// Hint:
// dict.get(bindings, name) returns Ok(value) for a bound name and Error(Nil)
// otherwise.
import gleam/dict.{type Dict}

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

pub type EvalError {
  NameNotFound(String)
  WrongArgumentCount(want: Int, got: Int)
}

// let bindings = dict.from_list([#("x", 3)])
// eval(Binary(Mul, Var("x"), Binary(Add, N(2), N(3))), bindings) == Ok(15)
// eval(Binary(Add, Var("x"), Var("y")), bindings) == Error(NameNotFound("y"))
pub fn eval(expr: Expr, bindings: Dict(String, Int)) -> Result(Int, EvalError) {
  case expr {
    N(n) -> Ok(n)
    Var(name) ->
      case dict.get(bindings, name) {
        Ok(value) -> Ok(value)
        Error(Nil) -> Error(NameNotFound(name))
      }
    Binary(operator, left, right) ->
      case eval(left, bindings), eval(right, bindings) {
        Ok(a), Ok(b) -> Ok(calculate(operator, a, b))
        Error(e), _ -> Error(e)
        _, Error(e) -> Error(e)
      }
  }
}
