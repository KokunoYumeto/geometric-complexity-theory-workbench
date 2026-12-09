import PEqualNP.Outside.L_meta_1549
import PEqualNP.Outside.L_meta_615

/-
Original contribution, 26 November 2026.  The two imported proofs are cited
and fetched at fixed commits by BUILD.md; they are not included here.
The literal lower bound is kernel-checked; exact commands and scope are in BUILD.md.
-/

set_option maxRecDepth 20000
set_option maxHeartbeats 4000000

open PEqualNP.CircuitLowerBounds PEqualNP.MetaComplexity
open PEqualNP.Outside.L_meta_1549_aux

namespace ClosingTheta

open BranchGraph BranchGroupsLean

/-- No two distinct vertices have two distinct common neighbors. -/
def NoSquare {V : Type*} (G : SimpleGraph V) : Prop :=
  ∀ a b c d, a ≠ b → c ≠ d → G.Adj a c → G.Adj a d →
    G.Adj b c → G.Adj b d → False

lemma twin_group_star {V : Type*} [Fintype V] [DecidableEq V] [Nonempty V]
    (G : SimpleGraph V) [DecidableRel G.Adj] (sq : NoSquare G)
    (removed group : Finset V) (twins : TwinGroup G removed group) :
    ∃ c : V, ∀ u ∈ group, ∀ v, v ∉ removed → G.Adj u v → u = c ∨ v = c := by
  classical
  by_cases active : ∃ u ∈ group, (neighborsAfter G removed u).Nonempty
  · obtain ⟨a, ha, alive⟩ := active
    by_cases second : ∃ b ∈ group, b ≠ a ∧ (neighborsAfter G removed b).Nonempty
    · obtain ⟨b, hb, different, blive⟩ := second
      obtain ⟨c, hc⟩ := alive
      have bc : c ∈ neighborsAfter G removed b := by
        rw [← twins a ha b hb ⟨c, hc⟩ blive]
        exact hc
      refine ⟨c, ?_⟩
      intro u hu v hv huv
      right
      have vu : v ∈ neighborsAfter G removed u := by simp [neighborsAfter, huv, hv]
      have va : v ∈ neighborsAfter G removed a := by
        rw [← twins u hu a ha ⟨v, vu⟩ ⟨c, hc⟩]
        exact vu
      have vb : v ∈ neighborsAfter G removed b := by
        rw [← twins a ha b hb ⟨c, hc⟩ blive]
        exact va
      by_contra differentNeighbor
      exact sq a b v c different.symm differentNeighbor
        (Finset.mem_filter.mp va).2.1
        (Finset.mem_filter.mp hc).2.1
        (Finset.mem_filter.mp vb).2.1
        (Finset.mem_filter.mp bc).2.1
    · refine ⟨a, ?_⟩
      intro u hu v hv huv
      left
      by_contra unequal
      exact second ⟨u, hu, unequal, ⟨v, by simp [neighborsAfter, huv, hv]⟩⟩
  · refine ⟨Classical.choice inferInstance, ?_⟩
    intro u hu v hv huv
    exact (active ⟨u, hu, ⟨v, by simp [neighborsAfter, huv, hv]⟩⟩).elim

lemma cover_from_groups {V : Type*} [Fintype V] [DecidableEq V] [Nonempty V]
    {m : Nat} (G : SimpleGraph V) [DecidableRel G.Adj] (sq : NoSquare G)
    (label : V → Fin m) (out : Fin m) (branches : Finset (Fin m))
    (labels : ∀ v, label v = out ∨ label v ∈ branches)
    (before : ∀ r ∈ branches, r < out)
    (independent : ∀ r, Independent G (bucket label r))
    (twins : ∀ r ∈ branches, TwinGroup G (below label r) (bucket label r)) :
    ∃ S : Finset V, S.card ≤ branches.card ∧
      ∀ u v, G.Adj u v → u ∈ S ∨ v ∈ S := by
  classical
  have star (r : {r // r ∈ branches}) :=
    twin_group_star G sq (below label r.val) (bucket label r.val) (twins r.val r.property)
  choose center hcenter using star
  let S := Finset.univ.image center
  refine ⟨S, ?_, ?_⟩
  · exact (Finset.card_image_le).trans (by simp)
  · intro u v huv
    have unequal : label u ≠ label v := by
      intro same
      exact independent (label u) u (by simp [bucket]) v (by simp [bucket, same]) huv
    have forward (a b : V) (hab : G.Adj a b) (order : label a < label b) : a ∈ S ∨ b ∈ S := by
      have early : label a ∈ branches := by
        rcases labels a with last | mem
        · rcases labels b with lastb | memb
          · exact (lt_irrefl out (by simpa [last, lastb] using order)).elim
          · exact (lt_asymm (by simpa [last] using order) (before (label b) memb)).elim
        · exact mem
      let r : {r // r ∈ branches} := ⟨label a, early⟩
      have h := hcenter r a (by simp [bucket, r]) b (by simpa [below] using not_lt_of_ge order.le) hab
      have cmem : center r ∈ S := Finset.mem_image.mpr ⟨r, Finset.mem_univ _, rfl⟩
      exact h.elim (fun e => Or.inl (by simpa only [e] using cmem)) (fun e => Or.inr (by simpa only [e] using cmem))
    rcases lt_or_gt_of_ne unequal with order | order
    · exact forward u v huv order
    · exact (forward v u huv.symm order).symm

end ClosingTheta

namespace ClosingTheta

open PEqualNP.MetaComplexity.Helpers PEqualNP.MetaComplexity.Helpers.Readers
open PetersenCutTrace PetersenFirstGroup

abbrev Vertex := Fin 12

def edges : List (Vertex × Vertex) :=
  [(0,1),(0,2),(2,3),(3,4),(4,5),(5,6),(6,1),
   (0,7),(7,8),(8,9),(9,10),(10,11),(11,1)]

def thetaF (x : Vertex → Bool) : Bool := edges.any (fun e => x e.1 && x e.2)

lemma noLoops : ∀ e ∈ edges, e.1 ≠ e.2 := by decide

def graph : SimpleGraph Vertex where
  Adj a b := (a,b) ∈ edges ∨ (b,a) ∈ edges
  symm := ⟨fun _ _ h => h.symm⟩
  loopless := ⟨fun v h => h.elim (fun he => noLoops (v,v) he rfl) (fun he => noLoops (v,v) he rfl)⟩

instance graphDecidable : DecidableRel graph.Adj := fun a b =>
  inferInstanceAs (Decidable ((a,b) ∈ edges ∨ (b,a) ∈ edges))

lemma noSquareGraph : NoSquare graph := by
  unfold NoSquare
  decide +kernel

lemma alternateNeighbors : ∀ i j : Vertex, graph.Adj i j → ∃ u v,
    graph.Adj i u ∧ graph.Adj j v ∧ u ≠ j ∧ v ≠ i ∧ ¬ graph.Adj u v := by
  decide +kernel

lemma theta_graph (x : Vertex → Bool) : thetaF x = true ↔
    ∃ u v : Vertex, graph.Adj u v ∧ x u = true ∧ x v = true := by
  simp only [thetaF, List.any_eq_true, Bool.and_eq_true, Prod.exists]
  constructor
  · rintro ⟨u,v,h,hu,hv⟩
    exact ⟨u,v,Or.inl h,hu,hv⟩
  · rintro ⟨u,v,h,hu,hv⟩
    exact h.elim (fun h => ⟨u,v,h,hu,hv⟩) (fun h => ⟨v,u,h,hv,hu⟩)

lemma depends (v : Vertex) : Dep thetaF v := by
  have witnesses : ∀ v : Vertex, ∃ w : Vertex,
      thetaF (Function.update (fun i => decide (i = w)) v true) = true ∧
      thetaF (fun i => decide (i = w)) = false ∧ w ≠ v := by decide +kernel
  obtain ⟨w, hy, hn, different⟩ := witnesses v
  refine ⟨fun i => decide (i = w), ?_⟩
  have h : decide (v = w) = false := by simp [different.symm]
  simp only [h, Bool.not_false, hy, hn]
  decide

lemma nonconstant : ∃ x y : Vertex → Bool, thetaF x ≠ thetaF y := dep_nc (depends 0)

lemma restrictions_nonconstant (v : Vertex) (b : Bool) : ∃ x y : Vertex → Bool,
    thetaF (Function.update x v b) ≠ thetaF (Function.update y v b) := by
  have samples : ∀ (v : Vertex) (b : Bool),
      thetaF (Function.update (fun _ => false) v b) = false ∧
      thetaF (Function.update (fun _ => true) v b) = true := by decide +kernel
  obtain ⟨hn,hy⟩ := samples v b
  exact ⟨fun _ => false, fun _ => true, by rw [hn,hy]; decide⟩

lemma cover_at_least_six (S : Finset Vertex)
    (cover : ∀ u v, graph.Adj u v → u ∈ S ∨ v ∈ S) : 6 ≤ S.card := by
  classical
  let left : Fin 6 → Vertex := ![0,3,5,7,9,11]
  let right : Fin 6 → Vertex := ![2,4,6,8,10,1]
  have adjacent : ∀ i, graph.Adj (left i) (right i) := by decide +kernel
  have apart : ∀ i j : Fin 6, i ≠ j →
      left i ≠ left j ∧ left i ≠ right j ∧ right i ≠ left j ∧ right i ≠ right j := by
    decide +kernel
  let pick (i : Fin 6) := if left i ∈ S then left i else right i
  have picked : ∀ i, pick i ∈ S := by
    intro i
    dsimp [pick]
    split
    · assumption
    · exact (cover _ _ (adjacent i)).resolve_left ‹left i ∉ S›
  have inj : Function.Injective pick := by
    intro i j h
    by_contra unequal
    obtain ⟨hll,hlr,hrl,hrr⟩ := apart i j unequal
    dsimp [pick] at h
    split at h <;> split at h <;> contradiction
  have subset : Finset.univ.image pick ⊆ S := by
    intro v hv
    obtain ⟨i,_,rfl⟩ := Finset.mem_image.mp hv
    exact picked i
  have bound := Finset.card_le_card subset
  rw [Finset.card_image_of_injective _ inj] at bound
  simpa using bound

lemma least_six_branches {gs : List Gate} {out : Nat} (least : Least 12 thetaF gs out) :
    6 ≤ (circuitBranchWires (n := 12) gs).card := by
  classical
  have outValid : out < 12 + gs.length := by
    by_contra! after
    obtain ⟨x,y,different⟩ := least.ncv nonconstant
    exact different ((vl_beyond gs x out after).trans (vl_beyond gs y out after).symm)
  let outWire : Fin (12 + gs.length) := ⟨out,outValid⟩
  have live := least_read_edge_live least nonconstant depends restrictions_nonconstant outValid
  let label : Vertex → Fin (12 + gs.length) := firstInputBoundary least.hcl outWire live
  let branches := circuitBranchWires (n := 12) gs
  have computes (x : Vertex → Bool) : vl gs x outWire.val = PetersenScratch.edgeValue graph x := by
    change vl gs x out = _
    rw [least.hev, Bool.eq_iff_iff, theta_graph]
    simp only [PetersenScratch.edgeValue, decide_eq_true_eq]
  have marked (S : Finset Vertex) : vl gs (setInput S) outWire.val = true ↔
      BranchGraph.containsEdge graph S := by
    change vl gs (setInput S) out = true ↔ _
    rw [least.hev,theta_graph]
    simp only [setInput,decide_eq_true_eq,BranchGraph.containsEdge]
    tauto
  have independent (r) : BranchGraph.Independent graph (BranchGroupsLean.bucket label r) :=
    firstInputGroup_independent least.hcl outWire live (predecessors_nodup least nonconstant)
      graph computes alternateNeighbors r
  have labels (v : Vertex) : label v = outWire ∨ label v ∈ branches := by
    have stopped := FirstBranchRoute.first_stops (readEdge gs) outWire (read_order least.hcl) live (inputWire gs v)
    exact stopped.elim Or.inl (fun h => Or.inr (in_circuit_branches.mpr h))
  have before (r) (member : r ∈ branches) : r < outWire := by
    obtain ⟨a,_,path,_,_⟩ := in_circuit_branches.mp member
    exact lt_of_lt_of_le (read_order least.hcl path) (wire_le_output least.hcl outWire live a)
  have twins (r) (member : r ∈ branches) : BranchGraph.TwinGroup graph
      (BranchGroupsLean.below label r) (BranchGroupsLean.bucket label r) :=
    circuit_branch_class_twins least.hcl outWire live graph marked r
      (le_of_lt (before r member)) (Or.inr (in_circuit_branches.mp member)) (independent r)
  obtain ⟨S,small,cover⟩ := cover_from_groups graph noSquareGraph label outWire branches
    labels before independent twins
  exact (cover_at_least_six S cover).trans small

end ClosingTheta

namespace ClosingTheta

open PEqualNP.MetaComplexity.Helpers PEqualNP.MetaComplexity.Helpers.Readers
open PetersenCutTrace PetersenFirstGroup

lemma parameter_edges (u v : Vertex) :
    (u.val,v.val) ∈ PEqualNP.Outside.L615Aux.Theta.thetaEdges 0 5 5 ↔ (u,v) ∈ edges := by
  revert u v
  decide +kernel

lemma positive_lower (C : Circuit) (mono : Monotone2 C)
    (computes : ∀ x : Vertex → Bool, C.eval (List.ofFn x) = thetaF x) : 18 ≤ C.size := by
  have coverExists : ∃ S : Finset Vertex,
      (∀ u v : Vertex, (u.val,v.val) ∈ PEqualNP.Outside.L615Aux.Theta.thetaEdges 0 5 5 → u ∈ S ∨ v ∈ S) ∧ S.card = 6 := by
    refine ⟨{0,1,3,5,8,10}, ?_, by decide⟩
    decide +kernel
  have coverMin : ∀ S : Finset Vertex,
      (∀ u v : Vertex, (u.val,v.val) ∈ PEqualNP.Outside.L615Aux.Theta.thetaEdges 0 5 5 → u ∈ S ∨ v ∈ S) → 6 ≤ S.card := by
    intro S cov
    apply cover_at_least_six S
    intro u v adjacent
    rcases adjacent with edge | edge
    · exact cov u v ((parameter_edges u v).mpr edge)
    · exact (cov v u ((parameter_edges v u).mpr edge)).symm
  have ev (x : Vertex → Bool) : C.eval (List.ofFn x) = true ↔
      ∃ u v : Vertex, (u.val,v.val) ∈ PEqualNP.Outside.L615Aux.Theta.thetaEdges 0 5 5 ∧
        x u = true ∧ x v = true := by
    rw [computes]
    simp only [thetaF,List.any_eq_true,Bool.and_eq_true,Prod.exists,parameter_edges]
  exact (PEqualNP.Outside.L615Aux.Theta.theta_exact 0 5 5 6 C.size
    (by omega) (by omega) (by omega) (by omega) (by omega) (by omega)
    coverExists coverMin).mp ⟨C,mono,le_refl _,ev⟩

/-- The literal project proposition, with no unproved circuit bound as a hypothesis. -/
theorem not_hasCircuitSize_seventeen : ¬ HasCircuitSize 12 thetaF 17 := by
  intro candidate
  obtain ⟨gs,out,least,bound⟩ := exists_least 12 thetaF 17 nonconstant candidate
  have outValid : out < 12 + gs.length := by
    by_contra! after
    obtain ⟨x,y,different⟩ := least.ncv nonconstant
    exact different ((vl_beyond gs x out after).trans (vl_beyond gs y out after).symm)
  let embedding : Fin (12 + gs.length) ↪ Nat := ⟨Fin.val, fun _ _ h => Fin.ext h⟩
  let branches := (circuitBranchWires (n := 12) gs).map embedding
  have six : 6 ≤ branches.card := by
    simpa only [branches,Finset.card_map] using least_six_branches least
  have used := least_wire_used least nonconstant depends restrictions_nonconstant
  have doubles (w : Nat) (member : w ∈ branches) :
      ∃ p q, p ≠ q ∧ Reads gs p w ∧ Reads gs q w := by
    obtain ⟨i,branched,same⟩ := Finset.mem_map.mp member
    have readers := branch_slots_of_read_edges (in_circuit_branches.mp branched)
    exact (show i.val = w from same) ▸ readers
  have budget := branching_budget least.hcl outValid used branches doubles
  have noNot : ∀ g ∈ gs, g.op ≠ GateOp.not := by
    intro g hg hop
    have positive := one_not_gate_positive ⟨g,hg,hop⟩
    omega
  let C : Circuit := ⟨gs,out⟩
  have mono : Monotone2 C := by
    intro g hg
    obtain ⟨hop,hinputs⟩ := (clean_nok 12 gs least.hcl g hg).1
    refine ⟨?_,hinputs⟩
    simp only [Set.mem_insert_iff,Set.mem_singleton_iff] at hop ⊢
    rcases hop with h | h | h
    · exact Or.inl h
    · exact Or.inr h
    · exact (noNot g hg h).elim
  have computes (x : Vertex → Bool) : C.eval (List.ofFn x) = thetaF x := least.hev x
  have lower := positive_lower C mono computes
  change 18 ≤ gs.length at lower
  omega

#print axioms not_hasCircuitSize_seventeen
#print axioms cover_from_groups

end ClosingTheta
