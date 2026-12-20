import Statements.square_of_sum
import Proofs.expand_product

theorem square_of_sum : Statement.square_of_sum := by
  unfold Statement.square_of_sum
  intro a b
  calc (a + b) ^ 2
      = (a + b) * (a + b) := Nat.pow_two (a + b)
    _ = a * a + 2 * a * b + b * b := expand_product a b
    _ = a ^ 2 + 2 * a * b + b ^ 2 := by rw [Nat.pow_two, Nat.pow_two]
