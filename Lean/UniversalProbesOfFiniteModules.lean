module

public import Mathlib.Analysis.Calculus.Deriv.Mul
public import Mathlib.Analysis.Calculus.Deriv.Pow
public import Mathlib.Analysis.SpecialFunctions.Pow.Real
public import Mathlib.Analysis.MeanInequalities
public import Mathlib.MeasureTheory.Integral.IntervalIntegral.FundThmCalculus
public import Mathlib.Topology.Order.IntermediateValue
public import Mathlib.Tactic

/-!
# Directional inequalities for universal probes

The pointwise Hölder–Minkowski estimate, the crossing-point integral and
minimizer, and a finite weighted cone sum for Proposition 3.2.

These analytic statements do not formalize the Hankel-rank argument, passage
from cone sums to the simplex, or Theorem 1.1.

Ported from Stage 5 and the derivative gluing lemma in Stage 4 of the Paper 20 file
`papers/20-Prime-Reuse-Elliptic-Multiplication-and-Universal-Probes/lean/PrimeReuseAndUniversalProbes.lean`
at Math commit `a7ef298ec248cd73f2edac9e68a9d484d7ca4ff7`.
-/

public section

noncomputable section

namespace UniversalProbesOfFiniteModules

open Real Finset BigOperators

/-- The universal probe constant `c_{r,a,b} = (1 + (a / b)^{1/(r - 1)})^{1 - r}`. -/
def c_probe (r : ℕ) (a b : ℝ) : ℝ :=
  (1 + (a / b) ^ (1 / ((r : ℝ) - 1))) ^ (-((r : ℝ) - 1))

/-- **Theorem 5.1 (Universal Gorenstein Quotient Fraction `2^{1 - r}`, E7 §1).**
At `a = b = 1`, `c_{r,1,1} = 2^{1 - r}` for every embedding dimension `r ≥ 2`. -/
theorem universal_gorenstein_fraction {r : ℕ} (_hr : 2 ≤ r) :
    c_probe r 1 1 = (2 : ℝ) ^ (1 - (r : ℝ)) := by
  unfold c_probe
  simp only [div_one, Real.one_rpow]
  norm_num

lemma c_probe_pos {r : ℕ} (_hr : 2 ≤ r) {a b : ℝ} (ha : 0 < a) (hb : 0 < b) :
    0 < c_probe r a b := by
  unfold c_probe
  have hbase : 0 < 1 + (a / b) ^ (1 / ((r : ℝ) - 1)) := by
    have : 0 < (a / b) ^ (1 / ((r : ℝ) - 1)) := Real.rpow_pos_of_pos (div_pos ha hb) _
    linarith
  exact Real.rpow_pos_of_pos hbase _

/-- Pointwise directional Hölder–Minkowski inequality (Paper 16, Proposition 3.2).
For every `r ≥ 2`, `a ≥ 1`, `b > 0`, nonnegative radial lengths `D : Fin a → ℝ`, and every `v ≥ 0`:
`c_{r,a,b} · ∑_{i=1}^a D_i^r ≤ b v^r + ∑_{i=1}^a (D_i - v)_+^r`. -/
theorem directional_holder_lower_bound {r a : ℕ} (hr : 2 ≤ r) (ha : 1 ≤ a) {b : ℝ} (hb : 0 < b)
    (D : Fin a → ℝ) (hD : ∀ i, 0 ≤ D i) {v : ℝ} (hv : 0 ≤ v) :
    c_probe r (a : ℝ) b * ∑ i : Fin a, (D i) ^ r ≤
      b * v ^ r + ∑ i : Fin a, (max (D i - v) 0) ^ r := by
  have hr_pos : (0 : ℝ) < r := by exact_mod_cast (by omega : 0 < r)
  have hr_ge1 : (1 : ℝ) ≤ r := by exact_mod_cast (by omega : 1 ≤ r)
  have hm_pos : (0 : ℝ) < (r : ℝ) - 1 := by
    have : (2 : ℝ) ≤ r := by exact_mod_cast hr
    linarith
  have ha_pos : (0 : ℝ) < a := by exact_mod_cast ha
  -- Step 1: Minkowski's inequality in `ℓ^r(Fin a)` via `D i ≤ max (D i - v) 0 + v`.
  have hD_le : ∀ i : Fin a, D i ≤ max (D i - v) 0 + v := fun i => by
    by_cases h : D i - v ≤ 0
    · rw [max_eq_right h]; linarith
    · rw [max_eq_left (le_of_not_ge h)]; linarith
  have hmink : (∑ i : Fin a, (D i) ^ r) ^ (1 / (r : ℝ)) ≤
      (∑ i : Fin a, (max (D i - v) 0) ^ r) ^ (1 / (r : ℝ)) + (a : ℝ) ^ (1 / (r : ℝ)) * v := by
    have h1 : (∑ i : Fin a, (D i) ^ r) ^ (1 / (r : ℝ)) ≤
        (∑ i : Fin a, (max (D i - v) 0 + v) ^ r) ^ (1 / (r : ℝ)) := by
      refine Real.rpow_le_rpow (Finset.sum_nonneg fun i _ => pow_nonneg (hD i) r) ?_ (by positivity)
      exact Finset.sum_le_sum fun i _ => pow_le_pow_left₀ (hD i) (hD_le i) r
    have h2 := Real.Lp_add_le (Finset.univ : Finset (Fin a))
      (fun i => max (D i - v) 0) (fun _ => v) hr_ge1
    have h2a : ∑ i : Fin a, |max (D i - v) 0 + v| ^ (r : ℝ) =
        ∑ i : Fin a, (max (D i - v) 0 + v) ^ r := by
      refine Finset.sum_congr rfl fun i _ => ?_
      rw [abs_of_nonneg (add_nonneg (le_max_right _ _) hv), Real.rpow_natCast]
    have h2b : ∑ i : Fin a, |max (D i - v) 0| ^ (r : ℝ) =
        ∑ i : Fin a, (max (D i - v) 0) ^ r := by
      refine Finset.sum_congr rfl fun i _ => ?_
      rw [abs_of_nonneg (le_max_right _ _), Real.rpow_natCast]
    have h2c : (∑ _i : Fin a, |v| ^ (r : ℝ)) ^ (1 / (r : ℝ)) = (a : ℝ) ^ (1 / (r : ℝ)) * v := by
      simp only [abs_of_nonneg hv, Real.rpow_natCast, Finset.sum_const, Finset.card_univ,
        Fintype.card_fin, nsmul_eq_mul]
      rw [Real.mul_rpow (le_of_lt ha_pos) (pow_nonneg hv r), ← Real.rpow_natCast v r,
        ← Real.rpow_mul hv, mul_one_div_cancel (ne_of_gt hr_pos), Real.rpow_one]
    rw [h2a, h2b, h2c] at h2
    exact h1.trans h2
  -- Step 2: 2-term Hölder inequality with conjugate exponents `p = r` and `q = r / (r - 1)`.
  set S_rem : ℝ := ∑ i : Fin a, (max (D i - v) 0) ^ r
  have hS_rem_nonneg : 0 ≤ S_rem := Finset.sum_nonneg fun i _ => pow_nonneg (le_max_right _ _) r
  set q : ℝ := (r : ℝ) / ((r : ℝ) - 1)
  have hpq : (r : ℝ).HolderConjugate q := by
    rw [Real.holderConjugate_iff]
    refine ⟨by exact_mod_cast (by omega : 1 < r), ?_⟩
    dsimp only [q]
    field_simp [ne_of_gt hr_pos, ne_of_gt hm_pos]
    ring
  let f2 : Fin 2 → ℝ := ![S_rem ^ (1 / (r : ℝ)), (b * v ^ r) ^ (1 / (r : ℝ))]
  let g2 : Fin 2 → ℝ := ![(1 : ℝ), (a / b) ^ (1 / (r : ℝ))]
  have hhold := Real.inner_le_Lp_mul_Lq (Finset.univ : Finset (Fin 2)) f2 g2 hpq
  have hLHS_hold : ∑ i : Fin 2, f2 i * g2 i = S_rem ^ (1 / (r : ℝ)) + (a : ℝ) ^ (1 / (r : ℝ)) * v := by
    rw [Fin.sum_univ_two]
    dsimp only [f2, g2, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.head_cons]
    rw [mul_one, ← Real.mul_rpow (mul_nonneg (le_of_lt hb) (pow_nonneg hv r)) (le_of_lt (div_pos ha_pos hb))]
    have hmul : b * v ^ r * (a / b) = a * v ^ r := by field_simp [ne_of_gt hb]
    rw [hmul, Real.mul_rpow (le_of_lt ha_pos) (pow_nonneg hv r), ← Real.rpow_natCast v r,
      ← Real.rpow_mul hv, mul_one_div_cancel (ne_of_gt hr_pos), Real.rpow_one]
  have hRHS1 : (∑ i : Fin 2, |f2 i| ^ (r : ℝ)) ^ (1 / (r : ℝ)) = (S_rem + b * v ^ r) ^ (1 / (r : ℝ)) := by
    rw [Fin.sum_univ_two]
    dsimp only [f2, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.head_cons]
    have hf0 : 0 ≤ S_rem ^ (1 / (r : ℝ)) := Real.rpow_nonneg hS_rem_nonneg _
    have hf1 : 0 ≤ (b * v ^ r) ^ (1 / (r : ℝ)) := Real.rpow_nonneg (mul_nonneg (le_of_lt hb) (pow_nonneg hv r)) _
    rw [abs_of_nonneg hf0, abs_of_nonneg hf1, ← Real.rpow_mul hS_rem_nonneg,
      ← Real.rpow_mul (mul_nonneg (le_of_lt hb) (pow_nonneg hv r)),
      one_div_mul_cancel (ne_of_gt hr_pos), Real.rpow_one, Real.rpow_one]
  have hRHS2 : (∑ i : Fin 2, |g2 i| ^ q) ^ (1 / q) =
      (1 + ((a : ℝ) / b) ^ (1 / ((r : ℝ) - 1))) ^ (((r : ℝ) - 1) / (r : ℝ)) := by
    rw [Fin.sum_univ_two]
    dsimp only [g2, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.head_cons]
    have hg1 : 0 ≤ ((a : ℝ) / b) ^ (1 / (r : ℝ)) := Real.rpow_nonneg (le_of_lt (div_pos ha_pos hb)) _
    rw [abs_of_nonneg (by norm_num : (0 : ℝ) ≤ 1), Real.one_rpow, abs_of_nonneg hg1,
      ← Real.rpow_mul (le_of_lt (div_pos ha_pos hb))]
    have hexp1 : 1 / (r : ℝ) * q = 1 / ((r : ℝ) - 1) := by
      dsimp only [q]; field_simp [ne_of_gt hr_pos, ne_of_gt hm_pos]
    have hexp2 : 1 / q = ((r : ℝ) - 1) / (r : ℝ) := by
      dsimp only [q]; field_simp [ne_of_gt hr_pos, ne_of_gt hm_pos]
    rw [hexp1, hexp2]
  rw [hLHS_hold, hRHS1, hRHS2] at hhold
  have hcomb : (∑ i : Fin a, (D i) ^ r) ^ (1 / (r : ℝ)) ≤
      (S_rem + b * v ^ r) ^ (1 / (r : ℝ)) * (1 + ((a : ℝ) / b) ^ (1 / ((r : ℝ) - 1))) ^ (((r : ℝ) - 1) / (r : ℝ)) :=
    hmink.trans hhold
  -- Step 3: Raise both sides to the `r`-th power and multiply by `c_probe r a b`!
  have hpow_r := Real.rpow_le_rpow (Real.rpow_nonneg (Finset.sum_nonneg fun i _ => pow_nonneg (hD i) r) _)
    hcomb (le_of_lt hr_pos)
  have hbase_pos : 0 < 1 + ((a : ℝ) / b) ^ (1 / ((r : ℝ) - 1)) := by
    have : 0 < ((a : ℝ) / b) ^ (1 / ((r : ℝ) - 1)) := Real.rpow_pos_of_pos (div_pos ha_pos hb) _
    linarith
  rw [← Real.rpow_mul (Finset.sum_nonneg fun i _ => pow_nonneg (hD i) r),
    one_div_mul_cancel (ne_of_gt hr_pos), Real.rpow_one,
    Real.mul_rpow (Real.rpow_nonneg (add_nonneg hS_rem_nonneg (mul_nonneg (le_of_lt hb) (pow_nonneg hv r))) _)
      (Real.rpow_nonneg (le_of_lt hbase_pos) _),
    ← Real.rpow_mul (add_nonneg hS_rem_nonneg (mul_nonneg (le_of_lt hb) (pow_nonneg hv r))),
    one_div_mul_cancel (ne_of_gt hr_pos), Real.rpow_one,
    ← Real.rpow_mul (le_of_lt hbase_pos),
    div_mul_cancel₀ _ (ne_of_gt hr_pos)] at hpow_r
  have hc_mul : c_probe r (a : ℝ) b * (1 + ((a : ℝ) / b) ^ (1 / ((r : ℝ) - 1))) ^ ((r : ℝ) - 1) = 1 := by
    unfold c_probe
    rw [Real.rpow_neg (le_of_lt hbase_pos), inv_mul_cancel₀ (ne_of_gt (Real.rpow_pos_of_pos hbase_pos _))]
  have hfinal := mul_le_mul_of_nonneg_left hpow_r (le_of_lt (c_probe_pos hr ha_pos hb))
  calc c_probe r (a : ℝ) b * ∑ i : Fin a, (D i) ^ r
      ≤ c_probe r (a : ℝ) b * ((S_rem + b * v ^ r) * (1 + ((a : ℝ) / b) ^ (1 / ((r : ℝ) - 1))) ^ ((r : ℝ) - 1)) := hfinal
    _ = (S_rem + b * v ^ r) * (c_probe r (a : ℝ) b * (1 + ((a : ℝ) / b) ^ (1 / ((r : ℝ) - 1))) ^ ((r : ℝ) - 1)) := by ring
    _ = b * v ^ r + S_rem := by rw [hc_mul]; ring

/-- A nonnegative crossing point is unique: the probe term is strictly increasing
and the sum of positive-part powers is nonincreasing. -/
theorem crossing_point_unique {r a : ℕ} (hr : 2 ≤ r) {b : ℝ} (hb : 0 < b)
    (D : Fin a → ℝ) {x y : ℝ} (hx : 0 ≤ x) (hy : 0 ≤ y)
    (hex : b * x ^ (r - 1) = ∑ i : Fin a, (max (D i - x) 0) ^ (r - 1))
    (hey : b * y ^ (r - 1) = ∑ i : Fin a, (max (D i - y) 0) ^ (r - 1)) :
    x = y := by
  have hm : r - 1 ≠ 0 := by omega
  have φ_strict (u v : ℝ) (hu : 0 ≤ u) (huv : u < v) :
      b * u ^ (r - 1) - (∑ i : Fin a, (max (D i - u) 0) ^ (r - 1)) <
        b * v ^ (r - 1) - (∑ i : Fin a, (max (D i - v) 0) ^ (r - 1)) := by
    have hp := mul_lt_mul_of_pos_left (pow_lt_pow_left₀ huv hu hm) hb
    have hsum : (∑ i : Fin a, (max (D i - v) 0) ^ (r - 1)) ≤
        ∑ i : Fin a, (max (D i - u) 0) ^ (r - 1) :=
      Finset.sum_le_sum fun i _ =>
        pow_le_pow_left₀ (le_max_right _ _) (max_le_max_right 0 (by linarith)) _
    linarith
  rcases lt_trichotomy x y with hxy | hxy | hyx
  · have h := φ_strict x y hx hxy
    linarith
  · exact hxy
  · have h := φ_strict y x hy hyx
    linarith

/-- Gluing left (`Iic x`) and right (`Ici x`) derivatives into a two-sided `HasDerivAt`. -/
private lemma hasDerivAt_of_left_right {f : ℝ → ℝ} {f' x : ℝ}
    (hL : HasDerivWithinAt f f' (Set.Iic x) x)
    (hR : HasDerivWithinAt f f' (Set.Ici x) x) :
    HasDerivAt f f' x := by
  have hsup : nhdsWithin x (Set.Iic x) ⊔ nhdsWithin x (Set.Ici x) = nhds x := by
    rw [← nhdsWithin_union, Set.Iic_union_Ici, nhdsWithin_univ]
  rw [hasDerivAt_iff_isLittleO, ← hsup]
  rw [hasDerivWithinAt_iff_isLittleO] at hL hR
  exact hL.sup hR

/-- Cone-wise crossing integral and minimizer (Paper 16, Proposition 3.2).
For `r ≥ 2`, `a ≥ 1`, `b > 0`, and nonnegative radial lengths `D : Fin a → ℝ`, there exists a
crossing point `v* ≥ 0` satisfying `b (v*)^{r - 1} = ∑_{i=1}^a (D_i - v*)_+^{r - 1}`,
and for every cutoff `M ≥ max v* (max_i D_i)` (with `M ≥ 0`):
1. `∫_0^M min(∑ (D_i - v)_+^{r-1}, b v^{r-1}) dv = (b (v*)^r + ∑ (D_i - v*)_+^r) / r`;
2. `v*` minimizes `(b v^r + ∑ (D_i - v)_+^r) / r` globally over all `v ≥ 0`. -/
theorem cone_crossing_integral_eq_min {r a : ℕ} (hr : 2 ≤ r) (ha : 1 ≤ a) {b : ℝ} (hb : 0 < b)
    (D : Fin a → ℝ) (hD : ∀ i, 0 ≤ D i) :
    ∃ v_star : ℝ, 0 ≤ v_star ∧
      b * v_star ^ (r - 1) = ∑ i : Fin a, (max (D i - v_star) 0) ^ (r - 1) ∧
      (∀ v ≥ 0, (b * v_star ^ r + ∑ i : Fin a, (max (D i - v_star) 0) ^ r) / (r : ℝ) ≤
        (b * v ^ r + ∑ i : Fin a, (max (D i - v) 0) ^ r) / (r : ℝ)) ∧
      (∀ M : ℝ, v_star ≤ M → (∀ i, D i ≤ M) →
        ∫ v in (0 : ℝ)..M, min (∑ i : Fin a, (max (D i - v) 0) ^ (r - 1)) (b * v ^ (r - 1)) =
        (b * v_star ^ r + ∑ i : Fin a, (max (D i - v_star) 0) ^ r) / (r : ℝ)) := by
  have hm_pos : 1 ≤ r - 1 := by omega
  have hr_pos : (0 : ℝ) < r := by exact_mod_cast (by omega : 0 < r)
  set Dmax : ℝ := Finset.univ.sup' ⟨⟨0, ha⟩, Finset.mem_univ _⟩ D
  have hDmax_ge : ∀ i : Fin a, D i ≤ Dmax := fun i => Finset.le_sup' D (Finset.mem_univ i)
  have hDmax_nonneg : 0 ≤ Dmax := le_trans (hD ⟨0, ha⟩) (hDmax_ge ⟨0, ha⟩)
  -- Define `φ(v) = b v^{r-1} - ∑ (D_i - v)_+^{r-1}`: continuous, `φ(0) ≤ 0`, `φ(Dmax) ≥ 0`.
  let φ : ℝ → ℝ := fun v => b * v ^ (r - 1) - ∑ i : Fin a, (max (D i - v) 0) ^ (r - 1)
  have hcont_sum : Continuous (fun v => ∑ i : Fin a, (max (D i - v) 0) ^ (r - 1)) := by
    refine Finset.induction_on (Finset.univ : Finset (Fin a)) ?_ ?_
    · simpa using continuous_const
    · intro i s his ihs
      have hfn : (fun v => ∑ j ∈ insert i s, (max (D j - v) 0) ^ (r - 1)) =
          fun v => (max (D i - v) 0) ^ (r - 1) + ∑ j ∈ s, (max (D j - v) 0) ^ (r - 1) := by
        ext v; exact Finset.sum_insert his
      rw [hfn]
      exact (((continuous_const.sub continuous_id).max continuous_const).pow (r - 1)).add ihs
  have hφ_cont : Continuous φ :=
    (continuous_const.mul (continuous_pow (r - 1))).sub hcont_sum
  have hφ0 : φ 0 ≤ 0 := by
    dsimp only [φ]
    rw [zero_pow (by omega : r - 1 ≠ 0), mul_zero, zero_sub]
    exact neg_nonpos.mpr (Finset.sum_nonneg fun i _ => pow_nonneg (le_max_right _ _) _)
  have hφM : 0 ≤ φ Dmax := by
    dsimp only [φ]
    have hsum0 : ∑ i : Fin a, (max (D i - Dmax) 0) ^ (r - 1) = 0 := by
      refine Finset.sum_eq_zero fun i _ => ?_
      rw [max_eq_right (sub_nonpos.mpr (hDmax_ge i)), zero_pow (by omega : r - 1 ≠ 0)]
    rw [hsum0, sub_zero]
    exact mul_nonneg (le_of_lt hb) (pow_nonneg hDmax_nonneg _)
  have hivt := intermediate_value_Icc hDmax_nonneg hφ_cont.continuousOn ⟨hφ0, hφM⟩
  obtain ⟨v_star, hv_mem, hv_zero⟩ := hivt
  have hv_nonneg : 0 ≤ v_star := hv_mem.1
  have hcross : b * v_star ^ (r - 1) = ∑ i : Fin a, (max (D i - v_star) 0) ^ (r - 1) :=
    sub_eq_zero.mp hv_zero
  -- Derivative of `Φ(v) = (b v^r + ∑ (D_i - v)_+^r) / r` is `φ(v)` everywhere on `ℝ`!
  have hderiv_pospart : ∀ (c v : ℝ),
      HasDerivAt (fun t => (max (c - t) 0) ^ r / (r : ℝ)) (-(max (c - v) 0) ^ (r - 1)) v := by
    intro c v
    by_cases hlt : v < c
    · have hEq : (fun t => (max (c - t) 0) ^ r / (r : ℝ)) =ᶠ[nhds v] (fun t => (c - t) ^ r / (r : ℝ)) := by
        filter_upwards [eventually_lt_nhds hlt] with t ht
        rw [max_eq_left (by linarith)]
      have hd1 : HasDerivAt (fun t => c - t) (-1) v := by
        simpa using (hasDerivAt_id v).const_sub c
      have hd2 : HasDerivAt (fun t => (c - t) ^ r / (r : ℝ))
          ((r : ℝ) * (c - v) ^ (r - 1) * (-1) / (r : ℝ)) v :=
        (hd1.pow r).div_const (r : ℝ)
      have hsimp : (r : ℝ) * (c - v) ^ (r - 1) * (-1) / (r : ℝ) = -(max (c - v) 0) ^ (r - 1) := by
        rw [max_eq_left (by linarith)]; field_simp [ne_of_gt hr_pos]
      rw [hsimp] at hd2
      exact hd2.congr_of_eventuallyEq hEq
    · by_cases hgt : c < v
      · have hEq : (fun t => (max (c - t) 0) ^ r / (r : ℝ)) =ᶠ[nhds v] (fun _ => (0 : ℝ)) := by
          filter_upwards [eventually_gt_nhds hgt] with t ht
          rw [max_eq_right (by linarith), zero_pow (by omega : r ≠ 0), zero_div]
        have hval : -(max (c - v) 0) ^ (r - 1) = 0 := by
          rw [max_eq_right (by linarith), zero_pow (by omega : r - 1 ≠ 0), neg_zero]
        rw [hval]
        exact (hasDerivAt_const v (0 : ℝ)).congr_of_eventuallyEq hEq
      · have hvc : v = c := le_antisymm (not_lt.mp hgt) (not_lt.mp hlt)
        subst hvc
        have hval : -(max (v - v) 0) ^ (r - 1) = 0 := by
          rw [sub_self, max_self, zero_pow (by omega : r - 1 ≠ 0), neg_zero]
        rw [hval]
        refine hasDerivAt_of_left_right ?_ ?_
        · have hEq : Set.EqOn (fun t => (max (v - t) 0) ^ r / (r : ℝ))
              (fun t => (v - t) ^ r / (r : ℝ)) (Set.Iic v) := fun t ht => by
            dsimp only; rw [max_eq_left (sub_nonneg.mpr (Set.mem_Iic.mp ht))]
          have hd1 : HasDerivAt (fun t => v - t) (-1) v := by
            simpa using (hasDerivAt_id v).const_sub v
          have hd2 := ((hd1.pow r).div_const (r : ℝ)).hasDerivWithinAt (s := Set.Iic v)
          have h0 : (r : ℝ) * (v - v) ^ (r - 1) * (-1) / (r : ℝ) = 0 := by
            rw [sub_self, zero_pow (by omega : r - 1 ≠ 0)]; ring
          rw [h0] at hd2
          exact hd2.congr hEq (by simp)
        · have hEq : Set.EqOn (fun t => (max (v - t) 0) ^ r / (r : ℝ))
              (fun _ => (0 : ℝ)) (Set.Ici v) := fun t ht => by
            dsimp only; rw [max_eq_right (sub_nonpos.mpr (Set.mem_Ici.mp ht)), zero_pow (by omega : r ≠ 0), zero_div]
          exact (hasDerivAt_const v (0 : ℝ)).hasDerivWithinAt.congr hEq (by simp [zero_pow (by omega : r ≠ 0)])
  have hderiv_Φ : ∀ v : ℝ,
      HasDerivAt (fun t => (b * t ^ r + ∑ i : Fin a, (max (D i - t) 0) ^ r) / (r : ℝ)) (φ v) v := by
    intro v
    have hd_b : HasDerivAt (fun t => b * t ^ r / (r : ℝ)) (b * v ^ (r - 1)) v := by
      have h1 := (((hasDerivAt_pow r v).const_mul b).div_const (r : ℝ))
      convert h1 using 1
      field_simp [ne_of_gt hr_pos]
    have hd_sum : HasDerivAt (fun t => ∑ i : Fin a, (max (D i - t) 0) ^ r / (r : ℝ))
        (∑ i : Fin a, -(max (D i - v) 0) ^ (r - 1)) v :=
      HasDerivAt.fun_sum fun i _ => hderiv_pospart (D i) v
    have hadd := hd_b.add hd_sum
    have hfun : (fun t => b * t ^ r / (r : ℝ)) + (fun t => ∑ i : Fin a, (max (D i - t) 0) ^ r / (r : ℝ)) =
        (fun t => (b * t ^ r + ∑ i : Fin a, (max (D i - t) 0) ^ r) / (r : ℝ)) := by
      ext t; dsimp only [Pi.add_apply]; rw [← Finset.sum_div, add_div]
    have hval : b * v ^ (r - 1) + ∑ i : Fin a, -(max (D i - v) 0) ^ (r - 1) = φ v := by
      dsimp only [φ]; rw [Finset.sum_neg_distrib]; ring
    rw [hfun, hval] at hadd
    exact hadd
  -- Monotonicity of `φ` on `[0, ∞)`: `φ(v) ≤ 0` for `0 ≤ v ≤ v_star` and `φ(v) ≥ 0` for `v ≥ v_star`.
  have hφ_mono : MonotoneOn φ (Set.Ici 0) := by
    intro x hx y hy hxy
    dsimp only [φ]
    have h1 : b * x ^ (r - 1) ≤ b * y ^ (r - 1) :=
      mul_le_mul_of_nonneg_left (pow_le_pow_left₀ hx hxy _) (le_of_lt hb)
    have h2 : ∑ i : Fin a, (max (D i - y) 0) ^ (r - 1) ≤ ∑ i : Fin a, (max (D i - x) 0) ^ (r - 1) :=
      Finset.sum_le_sum fun i _ =>
        pow_le_pow_left₀ (le_max_right _ _) (max_le_max_right 0 (by linarith)) _
    linarith
  refine ⟨v_star, hv_nonneg, hcross, ?_, ?_⟩
  · -- Global minimizer on `[0, ∞)` via FTC!
    intro v hv
    have hftc := intervalIntegral.integral_eq_sub_of_hasDerivAt
      (fun t _ => hderiv_Φ t) (hφ_cont.intervalIntegrable v_star v)
    have hnonneg : 0 ≤ ∫ t in v_star..v, φ t := by
      by_cases hle : v_star ≤ v
      · refine intervalIntegral.integral_nonneg hle fun t ht => ?_
        have := hφ_mono hv_nonneg (le_trans hv_nonneg ht.1) ht.1
        linarith
      · have hlt : v ≤ v_star := le_of_not_ge hle
        rw [intervalIntegral.integral_symm]
        have hneg_nonneg : 0 ≤ ∫ t in v..v_star, (-φ t) :=
          intervalIntegral.integral_nonneg hlt fun t ht => by
            have := hφ_mono (le_trans hv ht.1) hv_nonneg ht.2
            linarith
        rw [intervalIntegral.integral_neg] at hneg_nonneg
        linarith
    linarith
  · -- Exact integral identity on `[0, M]` by splitting at `v_star`!
    intro M hMv hMD
    have hM_nonneg : 0 ≤ M := le_trans hv_nonneg hMv
    have hcont_min : Continuous (fun v => min (∑ i : Fin a, (max (D i - v) 0) ^ (r - 1)) (b * v ^ (r - 1))) :=
      Continuous.min hcont_sum (continuous_const.mul (continuous_pow (r - 1)))
    rw [← intervalIntegral.integral_add_adjacent_intervals
      (hcont_min.intervalIntegrable 0 v_star) (hcont_min.intervalIntegrable v_star M)]
    -- On `[0, v_star]`, `min = b v^{r-1}`.
    have hleft : ∫ v in (0 : ℝ)..v_star, min (∑ i : Fin a, (max (D i - v) 0) ^ (r - 1)) (b * v ^ (r - 1)) =
        b * v_star ^ r / (r : ℝ) := by
      have hcongr : Set.EqOn (fun v => min (∑ i : Fin a, (max (D i - v) 0) ^ (r - 1)) (b * v ^ (r - 1)))
          (fun v => b * v ^ (r - 1)) (Set.uIcc 0 v_star) := by
        intro v hv
        rw [Set.uIcc_of_le hv_nonneg] at hv
        have hφv : φ v ≤ 0 := by have := hφ_mono hv.1 hv_nonneg hv.2; linarith
        exact min_eq_right (by dsimp only [φ] at hφv; linarith)
      rw [intervalIntegral.integral_congr hcongr]
      have hd : ∀ v ∈ Set.uIcc (0 : ℝ) v_star, HasDerivAt (fun t => b * t ^ r / (r : ℝ)) (b * v ^ (r - 1)) v := by
        intro v _
        have h1 := (((hasDerivAt_pow r v).const_mul b).div_const (r : ℝ))
        convert h1 using 1; field_simp [ne_of_gt hr_pos]
      rw [intervalIntegral.integral_eq_sub_of_hasDerivAt hd
        ((continuous_const.mul (continuous_pow (r - 1))).intervalIntegrable 0 v_star),
        zero_pow (by omega : r ≠ 0), mul_zero, zero_div, sub_zero]
    -- On `[v_star, M]`, `min = ∑ (D_i - v)_+^{r-1}`.
    have hright : ∫ v in v_star..M, min (∑ i : Fin a, (max (D i - v) 0) ^ (r - 1)) (b * v ^ (r - 1)) =
        (∑ i : Fin a, (max (D i - v_star) 0) ^ r) / (r : ℝ) := by
      have hcongr : Set.EqOn (fun v => min (∑ i : Fin a, (max (D i - v) 0) ^ (r - 1)) (b * v ^ (r - 1)))
          (fun v => ∑ i : Fin a, (max (D i - v) 0) ^ (r - 1)) (Set.uIcc v_star M) := by
        intro v hv
        rw [Set.uIcc_of_le hMv] at hv
        have hφv : 0 ≤ φ v := by have := hφ_mono hv_nonneg (le_trans hv_nonneg hv.1) hv.1; linarith
        exact min_eq_left (by dsimp only [φ] at hφv; linarith)
      rw [intervalIntegral.integral_congr hcongr]
      have hd : ∀ v ∈ Set.uIcc v_star M,
          HasDerivAt (fun t => -(∑ i : Fin a, (max (D i - t) 0) ^ r / (r : ℝ)))
            (∑ i : Fin a, (max (D i - v) 0) ^ (r - 1)) v := by
        intro v _
        have h1 := (HasDerivAt.fun_sum fun i (_ : i ∈ Finset.univ) => hderiv_pospart (D i) v).neg
        convert h1 using 1
        rw [Finset.sum_neg_distrib, neg_neg]
      rw [intervalIntegral.integral_eq_sub_of_hasDerivAt hd (hcont_sum.intervalIntegrable v_star M)]
      have hM_zero : ∑ i : Fin a, (max (D i - M) 0) ^ r / (r : ℝ) = 0 := by
        refine Finset.sum_eq_zero fun i _ => ?_
        rw [max_eq_right (sub_nonpos.mpr (hMD i)), zero_pow (by omega : r ≠ 0), zero_div]
      rw [hM_zero, neg_zero, zero_sub, neg_neg, Finset.sum_div]
    rw [hleft, hright, add_div]

/-- Analytic lower bound for finite weighted cone sums (Paper 16, Proposition 3.2).
Integrating/summing over finitely many cone cells `C` with positive measures `ω C ≥ 0` and
radial lengths `D C i ≥ 0` whose total volume is `∑_C ω C · (∑_i D C i^r / r) = n`, the
weighted analytic sum satisfies
`∑_C ω C · (b (v_C)^r + ∑_i (D C i - v_C)_+^r) / r ≥ c_{r,a,b} · n`
for EVERY choice of cut radii `v_C ≥ 0`. -/
theorem universal_probe_cone_bound {ι : Type*} (cells : Finset ι)
    {r a : ℕ} (hr : 2 ≤ r) (ha : 1 ≤ a) {b n : ℝ} (hb : 0 < b)
    (ω : ι → ℝ) (hω : ∀ c ∈ cells, 0 ≤ ω c)
    (D : ι → Fin a → ℝ) (hD : ∀ c ∈ cells, ∀ i, 0 ≤ D c i)
    (v : ι → ℝ) (hv : ∀ c ∈ cells, 0 ≤ v c)
    (hvol : ∑ c ∈ cells, ω c * ((∑ i : Fin a, (D c i) ^ r) / (r : ℝ)) = n) :
    c_probe r (a : ℝ) b * n ≤
      ∑ c ∈ cells, ω c * ((b * (v c) ^ r + ∑ i : Fin a, (max (D c i - v c) 0) ^ r) / (r : ℝ)) := by
  have hr_pos : (0 : ℝ) < r := by exact_mod_cast (by omega : 0 < r)
  rw [← hvol, Finset.mul_sum]
  refine Finset.sum_le_sum fun c hc => ?_
  have hpt := directional_holder_lower_bound hr ha hb (D c) (hD c hc) (hv c hc)
  have hdiv : c_probe r (a : ℝ) b * ((∑ i : Fin a, (D c i) ^ r) / (r : ℝ)) ≤
      (b * (v c) ^ r + ∑ i : Fin a, (max (D c i - v c) 0) ^ r) / (r : ℝ) := by
    rw [← mul_div_assoc]
    exact div_le_div_of_nonneg_right hpt (le_of_lt hr_pos)
  calc c_probe r (a : ℝ) b * (ω c * ((∑ i : Fin a, (D c i) ^ r) / (r : ℝ)))
      = ω c * (c_probe r (a : ℝ) b * ((∑ i : Fin a, (D c i) ^ r) / (r : ℝ))) := by ring
    _ ≤ ω c * ((b * (v c) ^ r + ∑ i : Fin a, (max (D c i - v c) 0) ^ r) / (r : ℝ)) :=
        mul_le_mul_of_nonneg_left hdiv (hω c hc)


end UniversalProbesOfFiniteModules
