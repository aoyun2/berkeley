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
