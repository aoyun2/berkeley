// Scale a Shape
// Implement scale, which takes a Shape and a positive integer k and returns a
// new shape of the same structure with every side length multiplied by k.
// Groups keep their shapes in the same order.
import gleam/list

pub type Shape {
  Square(side: Int)
  Rect(width: Int, height: Int)
  Group(List(Shape))
}

// scale(Square(3), 2) == Square(6)
// scale(Group([Rect(1, 2), Square(5)]), 3) == Group([Rect(3, 6), Square(15)])
pub fn scale(shape: Shape, k: Int) -> Shape {
  case shape {
    Square(side) -> Square(side * k)
    Rect(width, height) -> Rect(width * k, height * k)
    Group(shapes) -> Group(list.map(shapes, fn(s) { scale(s, k) }))
  }
}
