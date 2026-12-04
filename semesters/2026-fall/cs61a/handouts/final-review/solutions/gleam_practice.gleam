import gleam/dict.{type Dict}
import gleam/list
import gleam/option.{type Option, None, Some}
import gleam/result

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

// G1: Recursive list selection with guards (Q6-style)
pub fn longest_filtered_increasing(xs: List(Int), min_val: Int) -> List(Int) {
  longest_helper(xs, None, min_val)
}

fn longest_helper(
  xs: List(Int),
  prev: Option(Int),
  min_val: Int,
) -> List(Int) {
  case xs {
    [] -> []
    [first, ..rest] if first < min_val -> longest_helper(rest, prev, min_val)
    [first, ..rest] -> {
      let skip = longest_helper(rest, prev, min_val)
      let can_take = case prev {
        None -> True
        Some(p) -> first > p
      }
      case can_take {
        False -> skip
        True -> {
          let take = [first, ..longest_helper(rest, Some(first), min_val)]
          case list.length(take) >= list.length(skip) {
            True -> take
            False -> skip
          }
        }
      }
    }
  }
}

// G2: Expr / Operator ADT traversal with HOF predicate & shadow-safe guard (Q7-style)
pub fn count_matching(expr: Expr, pred: fn(Expr) -> Bool) -> Int {
  let here = case pred(expr) {
    True -> 1
    False -> 0
  }
  let children = case expr {
    Num(_) | Var(_) -> 0
    BinOp(_, left, right) ->
      count_matching(left, pred) + count_matching(right, pred)
    Let(_, val_expr, body) ->
      count_matching(val_expr, pred) + count_matching(body, pred)
  }
  here + children
}

pub fn rename_var(expr: Expr, old_name: String, new_name: String) -> Expr {
  case expr {
    Num(_) -> expr
    Var(name) if name == old_name -> Var(new_name)
    Var(_) -> expr
    BinOp(op, left, right) ->
      BinOp(
        op,
        rename_var(left, old_name, new_name),
        rename_var(right, old_name, new_name),
      )
    Let(bound, val_expr, body) -> {
      let new_val = rename_var(val_expr, old_name, new_name)
      let new_body = case bound == old_name {
        True -> body
        False -> rename_var(body, old_name, new_name)
      }
      Let(bound, new_val, new_body)
    }
  }
}

// G3: Recursive evaluator with Dict(String, Int) environment and Result(Int, String)
pub fn eval_env(expr: Expr, env: Dict(String, Int)) -> Result(Int, String) {
  case expr {
    Num(n) -> Ok(n)
    Var(name) ->
      dict.get(env, name)
      |> result.replace_error("unbound variable: " <> name)
    BinOp(op, left, right) -> {
      use l <- result.try(eval_env(left, env))
      use r <- result.try(eval_env(right, env))
      case op {
        Add -> Ok(l + r)
        Sub -> Ok(l - r)
        Mul -> Ok(l * r)
        Div ->
          case r == 0 {
            True -> Error("division by zero")
            False -> Ok(l / r)
          }
      }
    }
    Let(name, val_expr, body) -> {
      use val <- result.try(eval_env(val_expr, env))
      eval_env(body, dict.insert(env, name, val))
    }
  }
}

// G4: Generic immutable Tree(a) higher-order fold, flatten, and property count
pub fn tree_fold(tree: Tree(a), combine: fn(a, List(b)) -> b) -> b {
  let branch_results = list.map(tree.branches, fn(b) { tree_fold(b, combine) })
  combine(tree.label, branch_results)
}

pub fn tree_flatten(tree: Tree(a)) -> List(a) {
  tree_fold(tree, fn(label, child_lists) {
    [label, ..list.flatten(child_lists)]
  })
}

pub fn tree_count(tree: Tree(a), pred: fn(a) -> Bool) -> Int {
  tree_fold(tree, fn(label, child_counts) {
    let here = case pred(label) {
      True -> 1
      False -> 0
    }
    here + list.fold(child_counts, 0, fn(acc, c) { acc + c })
  })
}

// G5: Animator-style lexically scoped closure evaluator
pub fn eval_closure(expr: Expr2, env: Dict(String, Val)) -> Result(Val, String) {
  case expr {
    EInt(n) -> Ok(VInt(n))
    EVar(name) ->
      dict.get(env, name)
      |> result.replace_error("unbound variable: " <> name)
    EAdd(left, right) -> {
      use lv <- result.try(eval_closure(left, env))
      use rv <- result.try(eval_closure(right, env))
      case lv, rv {
        VInt(a), VInt(b) -> Ok(VInt(a + b))
        _, _ -> Error("expected int")
      }
    }
    ELet(name, val_expr, body) -> {
      use val <- result.try(eval_closure(val_expr, env))
      eval_closure(body, dict.insert(env, name, val))
    }
    Lam(param, body) -> Ok(VClosure(param, body, env))
    App(fn_expr, arg_expr) -> {
      use fn_val <- result.try(eval_closure(fn_expr, env))
      use arg_val <- result.try(eval_closure(arg_expr, env))
      case fn_val {
        VClosure(param, body, closure_env) ->
          eval_closure(body, dict.insert(closure_env, param, arg_val))
        VInt(_) -> Error("cannot apply non-function")
      }
    }
  }
}

// G6: Lazy thunked stream WaitList (fa23-final / sp16-final convention)
pub fn take_stream(wl: WaitList, k: Int) -> List(Int) {
  case k <= 0, wl {
    True, _ | _, Empty -> []
    False, Cell(first, rest) -> [first, ..take_stream(rest(), k - 1)]
  }
}

pub fn map_stream(wl: WaitList, f: fn(Int) -> Int) -> WaitList {
  case wl {
    Empty -> Empty
    Cell(first, rest) -> Cell(f(first), fn() { map_stream(rest(), f) })
  }
}

pub fn zip_add(s: WaitList, t: WaitList) -> WaitList {
  case s, t {
    Cell(a, ra), Cell(b, rb) -> Cell(a + b, fn() { zip_add(ra(), rb()) })
    _, _ -> Empty
  }
}

pub fn fib_stream() -> WaitList {
  Cell(0, fn() {
    Cell(1, fn() {
      let s = fib_stream()
      case s {
        Empty -> Empty
        Cell(_, rest) -> zip_add(s, rest())
      }
    })
  })
}
