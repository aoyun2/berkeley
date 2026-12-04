import gleam/dict.{type Dict}

pub type Operator {
  Add
  Sub
  Mul
  Div
}

pub type Expr {
  Num(Int)
  Var(String)
  BinOp(Operator, Expr, Expr)
  Let(String, Expr, Expr)
}

pub type Tree(a) {
  Tree(label: a, branches: List(Tree(a)))
}

pub type Expr2 {
  EInt(Int)
  EVar(String)
  EAdd(Expr2, Expr2)
  ELet(String, Expr2, Expr2)
  Lam(String, Expr2)
  App(Expr2, Expr2)
}

pub type Val {
  VInt(Int)
  VClosure(param: String, body: Expr2, env: Dict(String, Val))
}

pub type WaitList {
  Empty
  Cell(Int, fn() -> WaitList)
}

// G1: Return the longest strictly increasing subsequence of elements >= min_val.
// Break equal-length ties by preferring the earlier element.
pub fn longest_filtered_increasing(xs: List(Int), min_val: Int) -> List(Int) {
  let _ = #(xs, min_val)
  todo as "implement longest_filtered_increasing"
}

// G2a: Count how many subexpressions of expr (including expr itself) satisfy pred.
pub fn count_matching(expr: Expr, pred: fn(Expr) -> Bool) -> Int {
  let _ = #(expr, pred)
  todo as "implement count_matching"
}

// G2b: Rename free occurrences of old_name to new_name, respecting Let shadowing.
pub fn rename_var(expr: Expr, old_name: String, new_name: String) -> Expr {
  let _ = #(expr, old_name, new_name)
  todo as "implement rename_var"
}

// G3: Evaluate expr under immutable environment env.
// Return Error("unbound variable: " <> name) or Error("division by zero") on failure.
pub fn eval_env(expr: Expr, env: Dict(String, Int)) -> Result(Int, String) {
  let _ = #(expr, env)
  todo as "implement eval_env"
}

// G4a: Bottom-up fold over a generic immutable Tree(a).
pub fn tree_fold(tree: Tree(a), combine: fn(a, List(b)) -> b) -> b {
  let _ = #(tree, combine)
  todo as "implement tree_fold"
}

// G4b: Pre-order list of all labels in tree.
pub fn tree_flatten(tree: Tree(a)) -> List(a) {
  let _ = tree
  todo as "implement tree_flatten"
}

// G4c: Count nodes in tree whose label satisfies pred.
pub fn tree_count(tree: Tree(a), pred: fn(a) -> Bool) -> Int {
  let _ = #(tree, pred)
  todo as "implement tree_count"
}

// G5: Animator-style lexically scoped closure evaluator.
// Evaluate EInt, EVar, EAdd, ELet, Lam, App left-to-right via Result(Val, String).
pub fn eval_closure(expr: Expr2, env: Dict(String, Val)) -> Result(Val, String) {
  let _ = #(expr, env)
  todo as "implement eval_closure"
}

// G6a: Take at most k elements from a lazy WaitList stream (0 or fewer -> []).
pub fn take_stream(wl: WaitList, k: Int) -> List(Int) {
  let _ = #(wl, k)
  todo as "implement take_stream"
}

// G6b: Lazily map f over every element of WaitList wl.
pub fn map_stream(wl: WaitList, f: fn(Int) -> Int) -> WaitList {
  let _ = #(wl, f)
  todo as "implement map_stream"
}

// G6c: Lazily sum corresponding pairs from s and t, stopping at the shorter stream.
pub fn zip_add(s: WaitList, t: WaitList) -> WaitList {
  let _ = #(s, t)
  todo as "implement zip_add"
}

// G6d: Infinite Fibonacci WaitList stream: 0, 1, 1, 2, 3, 5, 8, ...
pub fn fib_stream() -> WaitList {
  todo as "implement fib_stream"
}
