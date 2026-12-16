// Total Area
// A Shape is a Square, a Rect, or a Group of shapes, which may contain groups.
// Implement total_area, which returns the area of a shape; the area of a group
// is the sum of the areas of its shapes, and an empty group has area 0.
import gleam/list

pub type Shape {
  Square(side: Int)
  Rect(width: Int, height: Int)
  Group(List(Shape))
}

// total_area(Square(3)) == 9
// total_area(Group([Rect(2, 5), Group([Square(1), Square(2)])])) == 15
pub fn total_area(shape: Shape) -> Int {
  case shape {
    Square(side) -> side * side
    Rect(width, height) -> width * height
    Group(shapes) -> list.fold(shapes, 0, fn(acc, s) { acc + total_area(s) })
  }
}
