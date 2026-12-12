// Remove Lets (Discussion 10, Q4): https://cs61a.org/fa26/discussions/disc10/
// A let can always be replaced by a call to an anonymous function: let y = 3
// followed by y * y has the same value as fn(y) { y * y }(3), since both
// evaluate y * y with y bound to 3.
// Implement remove_lets, which takes an expression e and returns an expression
// with the same value that contains no Let: each Let(name, value, body)
// becomes a Call of a one-parameter Lambda. A Let can appear anywhere an
// expression can, including inside the value or body of another Let.
// Hint:
// Var and LiteralInt contain no Let and are returned as they are. Every other
// variant has fields that are expressions, and remove_lets is applied to each
// of them; list.map handles the operands of a Call.
import gleam/list

pub type Expr {
  Var(String)
  LiteralInt(Int)
  Call(fn_expr: Expr, operands: List(Expr))
  Lambda(params: List(String), body: Expr)
  Let(name: String, value: Expr, body: Expr)
}

// remove_lets(Let("y", LiteralInt(3), Call(Var("*"), [Var("y"), Var("y")])))
//   == Call(Lambda(["y"], Call(Var("*"), [Var("y"), Var("y")])), [LiteralInt(3)])
pub fn remove_lets(e: Expr) -> Expr {
  case e {
    Var(_) | LiteralInt(_) -> e
    Call(f, operands) -> Call(remove_lets(f), list.map(operands, remove_lets))
    Lambda(params, body) -> Lambda(params, remove_lets(body))
    Let(name, value, body) -> Call(Lambda([name], remove_lets(body)), [remove_lets(value)])
  }
}
