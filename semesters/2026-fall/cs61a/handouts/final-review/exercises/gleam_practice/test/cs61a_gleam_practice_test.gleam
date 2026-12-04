import cs61a_gleam_practice.{
  Add, App, BinOp, Cell, Div, EAdd, EInt, ELet, EVar, Empty, Lam, Let, Mul,
  Num, Sub, Tree, VInt, Var, count_matching, eval_closure, eval_env, fib_stream,
  longest_filtered_increasing, map_stream, rename_var, take_stream, tree_count,
  tree_flatten, tree_fold, zip_add,
}
import gleam/dict
import gleam/list
import gleeunit

pub fn main() -> Nil {
  gleeunit.main()
}

pub fn g1_basic_and_ties_test() {
  assert longest_filtered_increasing([5, 1, 8, 2, 10, 9, 12], 4)
    == [5, 8, 10, 12]
  // Tie-breaking prefers earlier element when lengths are equal
  assert longest_filtered_increasing([3, 5, 4, 6], 4) == [5, 6]
  // Strictly increasing rejects duplicates
  assert longest_filtered_increasing([4, 4, 5, 5, 6], 4) == [4, 5, 6]
  // Skipping a large prefix yields a longer suffix
  assert longest_filtered_increasing([10, 2, 3, 4], 1) == [2, 3, 4]
  // Empty and all-filtered cases
  assert longest_filtered_increasing([], 0) == []
  assert longest_filtered_increasing([1, 2, 3], 5) == []
  // Negative numbers with negative threshold
  assert longest_filtered_increasing([-5, -2, -3, 0, -1, 4], -3) == [-2, 0, 4]
}

pub fn g2_count_matching_and_rename_test() {
  let e =
    Let(
      "x",
      BinOp(Add, Var("x"), Num(1)),
      BinOp(Mul, Var("x"), BinOp(Div, Var("y"), Num(2))),
    )
  // Count all Var nodes
  let is_var = fn(sub) {
    case sub {
      Var(_) -> True
      _ -> False
    }
  }
  assert count_matching(e, is_var) == 3

  // Count Div nodes specifically
  let is_div = fn(sub) {
    case sub {
      BinOp(Div, _, _) -> True
      _ -> False
    }
  }
  assert count_matching(e, is_div) == 1

  // Rename "x" -> "z": val_expr uses outer "x", body shadows "x"
  let renamed_x = rename_var(e, "x", "z")
  assert renamed_x
    == Let(
      "x",
      BinOp(Add, Var("z"), Num(1)),
      BinOp(Mul, Var("x"), BinOp(Div, Var("y"), Num(2))),
    )

  // Rename "y" -> "w": "y" is not shadowed by Let("x", ...)
  let renamed_y = rename_var(e, "y", "w")
  assert renamed_y
    == Let(
      "x",
      BinOp(Add, Var("x"), Num(1)),
      BinOp(Mul, Var("x"), BinOp(Div, Var("w"), Num(2))),
    )
}

pub fn g3_eval_env_test() {
  let env = dict.from_list([#("x", 10), #("y", 3)])

  // Normal arithmetic + shadowing Let without mutating outer env
  let expr1 =
    BinOp(
      Add,
      Let("x", Num(4), BinOp(Mul, Var("x"), Var("y"))),
      Var("x"),
    )
  // Inside Let: 4 * 3 = 12; outside Let: outer x = 10 -> 12 + 10 = 22
  assert eval_env(expr1, env) == Ok(22)

  // Let value expression reads outer x before shadowing
  let expr2 = Let("x", BinOp(Add, Var("x"), Num(5)), BinOp(Sub, Var("x"), Num(2)))
  assert eval_env(expr2, env) == Ok(13)

  // Division by zero
  let div_zero = BinOp(Div, Num(8), BinOp(Sub, Var("y"), Num(3)))
  assert eval_env(div_zero, env) == Error("division by zero")

  // Unbound variable
  let unbound = BinOp(Add, Var("x"), Var("missing"))
  assert eval_env(unbound, env) == Error("unbound variable: missing")

  // Left error short-circuits before evaluating right division by zero
  let left_err = BinOp(Add, Var("nope"), BinOp(Div, Num(1), Num(0)))
  assert eval_env(left_err, env) == Error("unbound variable: nope")
}

pub fn g4_tree_hof_test() {
  let t =
    Tree(10, [
      Tree(4, [Tree(1, []), Tree(7, [])]),
      Tree(20, []),
      Tree(6, [Tree(3, [])]),
    ])

  // tree_flatten pre-order
  assert tree_flatten(t) == [10, 4, 1, 7, 20, 6, 3]

  // tree_count with predicate
  assert tree_count(t, fn(x) { x >= 6 }) == 4
  assert tree_count(t, fn(x) { x % 2 == 0 }) == 4

  // tree_fold: compute height (leaf height = 1)
  let height =
    tree_fold(t, fn(_label, child_heights) {
      1 + list.fold(child_heights, 0, fn(acc, h) {
        case h > acc {
          True -> h
          False -> acc
        }
      })
    })
  assert height == 3

  // Generic Tree(String) check
  let st = Tree("root", [Tree("a", []), Tree("bb", [Tree("ccc", [])])])
  assert tree_flatten(st) == ["root", "a", "bb", "ccc"]
  assert tree_count(st, fn(s) { s == "a" || s == "ccc" }) == 2
}

pub fn g5_eval_closure_test() {
  let empty = dict.new()

  // Lexical scope check:
  // let x = 10 in let f = (lam y -> x + y) in let x = 99 in f(5) => 15 (not 104!)
  let lexical_expr =
    ELet(
      "x",
      EInt(10),
      ELet(
        "f",
        Lam("y", EAdd(EVar("x"), EVar("y"))),
        ELet("x", EInt(99), App(EVar("f"), EInt(5))),
      ),
    )
  assert eval_closure(lexical_expr, empty) == Ok(VInt(15))

  // Curried higher-order closure returning a closure:
  // let make_adder = lam a -> lam b -> a + b in (make_adder(7))(8) => 15
  let curried_expr =
    ELet(
      "make_adder",
      Lam("a", Lam("b", EAdd(EVar("a"), EVar("b")))),
      App(App(EVar("make_adder"), EInt(7)), EInt(8)),
    )
  assert eval_closure(curried_expr, empty) == Ok(VInt(15))

  // Error propagation: unbound var, non-int addition, non-function application
  assert eval_closure(EVar("missing"), empty) == Error("unbound variable: missing")
  assert eval_closure(EAdd(Lam("x", EVar("x")), EInt(1)), empty)
    == Error("expected int")
  assert eval_closure(App(EInt(42), EInt(1)), empty)
    == Error("cannot apply non-function")
}

pub fn g6_waitlist_stream_test() {
  // Finite stream + take_stream bounds
  let finite = Cell(10, fn() { Cell(20, fn() { Cell(30, fn() { Empty }) }) })
  assert take_stream(finite, 0) == []
  assert take_stream(finite, 2) == [10, 20]
  assert take_stream(finite, 5) == [10, 20, 30]
  assert take_stream(Empty, 3) == []

  // Infinite stream transformed lazily with map_stream
  let doubled_fibs = map_stream(fib_stream(), fn(x) { x * 2 })
  assert take_stream(doubled_fibs, 8) == [0, 2, 2, 4, 6, 10, 16, 26]

  // zip_add over streams of unequal length
  let s1 = Cell(1, fn() { Cell(2, fn() { Cell(3, fn() { Empty }) }) })
  let s2 = Cell(10, fn() { Cell(20, fn() { Empty }) })
  assert take_stream(zip_add(s1, s2), 5) == [11, 22]

  // Fibonacci stream first 10 terms
  assert take_stream(fib_stream(), 10) == [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
}
