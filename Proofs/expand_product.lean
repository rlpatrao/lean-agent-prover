import Statements.expand_product

theorem expand_product : Statement.expand_product := by
  unfold Statement.expand_product
  intro a b
  calc (a + b) * (a + b)
      = a * (a + b) + b * (a + b) := Nat.add_mul a b (a + b)
    _ = (a * a + a * b) + (b * a + b * b) := by rw [Nat.mul_add, Nat.mul_add]
    _ = a * a + 2 * a * b + b * b := by
        rw [Nat.mul_comm b a, Nat.two_mul, Nat.add_mul]
        ac_rfl
