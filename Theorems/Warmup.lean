/-
Warm-up: the smallest possible machine-checked facts.
-/

theorem two_plus_two : 2 + 2 = 4 := by
  rfl

theorem add_zero_right (n : Nat) : n + 0 = n := by
  rfl
