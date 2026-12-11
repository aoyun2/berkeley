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

pub type FieldRow {
  FieldRow(names: List(String), values: List(Int))
}

pub fn longest_filtered_increasing(xs: List(Int), min_val: Int) -> List(Int) {
  let _ = #(xs, min_val)
  todo as "implement longest_filtered_increasing"
}

pub fn count_matching(expr: Expr, pred: fn(Expr) -> Bool) -> Int {
  let _ = #(expr, pred)
  todo as "implement count_matching"
}

pub fn rename_var(expr: Expr, old_name: String, new_name: String) -> Expr {
  let _ = #(expr, old_name, new_name)
  todo as "implement rename_var"
}

pub fn eval_env(expr: Expr, env: Dict(String, Int)) -> Result(Int, String) {
  let _ = #(expr, env)
  todo as "implement eval_env"
}

pub fn tree_fold(tree: Tree(a), combine: fn(a, List(b)) -> b) -> b {
  let _ = #(tree, combine)
  todo as "implement tree_fold"
}

pub fn tree_flatten(tree: Tree(a)) -> List(a) {
  let _ = tree
  todo as "implement tree_flatten"
}

pub fn tree_count(tree: Tree(a), pred: fn(a) -> Bool) -> Int {
  let _ = #(tree, pred)
  todo as "implement tree_count"
}

pub fn eval_closure(expr: Expr2, env: Dict(String, Val)) -> Result(Val, String) {
  let _ = #(expr, env)
  todo as "implement eval_closure"
}

pub fn set_field(row: FieldRow, key: String, value: Int) -> Result(FieldRow, String) {
  let _ = #(row, key, value)
  todo as "G6"
}
