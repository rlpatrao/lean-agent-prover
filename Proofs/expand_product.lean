import Statements.expand_product

/-- Take any natural numbers a and b.
1. Distribute the right factor: (a + b)(a + b) = a(a + b) + b(a + b).
2. Distribute again: this is (a·a + a·b) + (b·a + b·b).
3. Since b·a = a·b, the middle terms are a·b + a·b = 2ab, and regrouping gives a·a + 2ab + b·b. -/
theorem expand_product : Statement.expand_product := by
  unfold Statement.expand_product
  intro a b
  calc (a + b) * (a + b)
      = a * (a + b) + b * (a + b) := Nat.add_mul a b (a + b)
    _ = (a * a + a * b) + (b * a + b * b) := by rw [Nat.mul_add, Nat.mul_add]
    _ = a * a + 2 * a * b + b * b := by
        rw [Nat.mul_comm b a, Nat.two_mul, Nat.add_mul]
        ac_rfl
