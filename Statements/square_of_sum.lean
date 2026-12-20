/-- The square of a sum: (a + b)^2 = a^2 + 2ab + b^2. -/
def Statement.square_of_sum : Prop :=
  ∀ a b : Nat, (a + b) ^ 2 = a ^ 2 + 2 * a * b + b ^ 2
