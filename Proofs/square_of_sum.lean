import Statements.square_of_sum
import Proofs.expand_product

/-- Take any natural numbers a and b.
1. A square is a number times itself: (a + b)² = (a + b)(a + b).
2. By expand_product, that equals a·a + 2ab + b·b.
3. Writing a·a as a² and b·b as b² gives a² + 2ab + b². -/
theorem square_of_sum : Statement.square_of_sum := by
  unfold Statement.square_of_sum
  intro a b
  calc (a + b) ^ 2
      = (a + b) * (a + b) := Nat.pow_two (a + b)
    _ = a * a + 2 * a * b + b * b := expand_product a b
    _ = a ^ 2 + 2 * a * b + b ^ 2 := by rw [Nat.pow_two, Nat.pow_two]
