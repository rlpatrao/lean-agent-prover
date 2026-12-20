/-- Multiplying out (a + b)(a + b) gives a*a + 2ab + b*b. -/
def Statement.expand_product : Prop :=
  ∀ a b : Nat, (a + b) * (a + b) = a * a + 2 * a * b + b * b
