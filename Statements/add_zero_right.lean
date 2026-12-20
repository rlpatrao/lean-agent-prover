/-- Warm-up: adding zero to any natural number leaves it unchanged. -/
def Statement.add_zero_right : Prop :=
  ∀ n : Nat, n + 0 = n
