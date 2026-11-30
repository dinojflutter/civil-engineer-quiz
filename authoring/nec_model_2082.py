"""Official NEC Registration Examination model question (Civil Engineering, ACiE), published by the
Nepal Engineering Council at nec.gov.np (2082 BS). NOT a PSC paper.

Only items inside PSC Civil Engineer Paper I Part II units (B1-B10) are included. Items that are
ambiguous, mis-printed, or need unstated assumptions in the source are skipped. Answers were
checked independently, and explanations were added here. Original numbering is kept in the id.

Compile: python authoring/nec_model_2082.py
Row: (source_no, unit, topic, question, correct, [3 other options], explanation)
"""
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
from qlib import CONTENT, dump_json, make_q  # noqa: E402

PAST = {"exam": "NEC Model Question (Civil)", "year": "2082"}
SRC = "Nepal Engineering Council, Registration Examination Model Question for Civil Engineering (ACiE), nec.gov.np, 2082 BS; answer and explanation checked independently"

ROWS = [
(1, "B1", "Stress and strain", "Modulus of elasticity is the stress which, when applied to a member, will double its length, i.e. when:", "change in length = original length", ["change in length = twice the original length", "final length = original length", "final length = half the original length"], "Doubling the length means δL = L, i.e. strain = 1, so stress = E × 1 = E."),
(3, "B3", "Stone masonry", "Non-load-bearing walls such as compound walls are generally constructed with stones in:", "uncoursed rubble masonry", ["ashlar fashion", "coursed rubble masonry", "chamfered ashlar"], "Uncoursed rubble is the cheapest and roughest stone masonry, adequate for non-load-bearing walls; ashlar is for fine work."),
(4, "B1", "Properties of sections", "A body appears as a mirror image of itself with respect to its:", "axis of symmetry", ["elastic neutral axis", "plastic neutral axis", "neutral axis and axis of symmetry both always"], "By definition the two halves of a section are mirror images about the axis of symmetry."),
(5, "B2", "Contouring", "If a topographic map is prepared with a 5 m contour interval, index contours are generally shown at:", "every 5th contour", ["every 3rd contour", "every 10th contour", "every 7th contour"], "Index contours (every fifth line, i.e. every 25 m here) are drawn thicker and labelled."),
(6, "B7", "Valuation", "Valuation of a currently running supermarket business building is carried out most precisely by the ______ method.", "capitalised worth (income)", ["plinth area", "depreciation", "development"], "For income-earning property, value = net annual income × years' purchase (capitalised value)."),
(8, "B5", "Compaction and consolidation", "Compaction and consolidation of soil differ mainly in that:", "compaction expels air from voids while consolidation expels water", ["they use different intensities of load only", "they use different equipment only", "consolidation increases void ratio while compaction reduces it"], "Compaction is a quick reduction of air voids by mechanical means; consolidation is a slow expulsion of pore water under sustained load."),
(9, "B5", "Shear strength", "The shear strength of a pure (clean) sand is due to:", "the angle of internal friction φ only", ["cohesion c only", "both c and φ", "its void ratio only"], "Clean sand is cohesionless (c = 0): τ = σ′ tan φ."),
(10, "B5", "Site investigation", "For the foundation of a bridge pier, soil samples for precise testing are best obtained with:", "a standard split-spoon sampler in boreholes", ["a hand-dug pit only", "a direct shear test", "sand piling"], "Deep foundations need borehole sampling (split spoon with SPT); pits are limited to shallow depths and a direct shear test is not a sampling method."),
(12, "B5", "Foundations", "One of the greatest merits of a raft foundation is that it:", "reduces unequal (differential) settlement", ["is easier to construct than a deep foundation", "is stronger than any deep foundation", "avoids the cost of soil tests"], "The rigid raft spreads load over the whole area and bridges soft pockets."),
(20, "B1", "Torsion", "For the same angle of twist, the torque required for a shaft of increased length will be:", "decreased", ["increased", "unchanged", "doubled"], "T/J = Gθ/L, so T = GJθ/L: for a given twist θ, torque is inversely proportional to length."),
(21, "B1", "Columns (Euler)", "According to Euler's theory, the critical load of a column is:", "directly proportional to the flexural rigidity", ["inversely proportional to the flexural rigidity", "inversely proportional to the length", "directly proportional to the square of the length"], "Pcr = π²EI/Le²: proportional to EI and inversely proportional to Le²."),
(23, "B1", "Influence lines", "For the influence line of shear force at a section a distance a from the left support of a simply supported beam of span L, the ratio of the maximum positive ordinate to the maximum negative ordinate is:", "(L/a) − 1", ["(a/L) − 1", "(L/a) + 1", "(a/L) + 1"], "Positive ordinate = (L − a)/L, negative ordinate = a/L; ratio = (L − a)/a = L/a − 1."),
(24, "B1", "Influence lines", "In the Müller-Breslau principle, the deflected shape due to the released restraint resembles the influence line to a scale. The scale factor is the:", "deformation intentionally introduced at the released restraint", ["deflection at any point of the deflected curve", "slope at any point of the deflected curve", "shear force in the conjugate beam"], "The ILD ordinate = deflection / the unit displacement (or rotation) imposed at the released point."),
(25, "B1", "Loads", "Load combinations are formed by the ______ of independent loading conditions.", "linear combination", ["non-linear combination", "exponential function", "binary function"], "Under linear elastic behaviour, superposition allows factored load cases to be added linearly."),
(26, "B4", "Workability", "The slump test of concrete is conducted to determine its:", "workability", ["strength", "soundness", "durability"], "Slump measures consistency/workability of fresh concrete."),
(27, "B4", "RCC design", "Which statement is the most appropriate for RCC beams?", "A beam is designed for bending and checked for shear", ["A beam is designed in compression and checked for shear", "A beam is designed in shear and checked for bending", "A beam is designed for bending and checked for torsion only"], "Size and main steel come from flexure; shear is then checked and stirrups provided."),
(29, "B1", "Members", "Which of the following members resists axial compression?", "strut", ["tie", "beam", "cable"], "Struts carry compression, ties and cables carry tension, beams carry bending."),
(55, "B8", "Drawing sheets", "The standard dimensions (mm × mm) of an A3 drawing sheet are:", "297 × 420", ["29.7 × 42", "420 × 280", "210 × 297"], "A3 = 297 × 420 mm (29.7 × 42 is in cm; 210 × 297 is A4)."),
(56, "B9", "Depreciation", "In which method of charging depreciation does the amount of depreciation increase as the asset gets older?", "sinking fund method", ["sum-of-years'-digits method", "diminishing balance method", "straight-line method"], "Sinking fund depreciation = equal instalment + interest earned on the fund, so it rises each year."),
(57, "B6", "Resource management", "Optimising a project's limited resources without extending the project duration is known as:", "resource smoothing", ["project crashing", "resource levelling", "networking"], "Smoothing uses available float only; levelling may extend the duration."),
(60, "B10", "NEC Act", "According to the Nepal Engineering Council Act 2055 (amended 2079), engineering academic institutions shall be ______ by the Council.", "recognised", ["affiliated", "united", "associated"], "The Council recognises engineering programmes and institutions."),
(61, "B3", "Bitumen and tar", "Tar is a by-product of:", "coal", ["petroleum", "kerosene", "limestone"], "Tar is obtained by destructive distillation of coal (or wood); bitumen comes from petroleum."),
(62, "B3", "Steel", "The ultimate tensile strength of structural mild steel is about:", "420 N/mm²", ["160 N/mm²", "2400 N/mm²", "520 N/mm²"], "Mild steel: yield ≈ 250 N/mm², ultimate ≈ 410–420 N/mm²."),
(63, "B2", "Levelling", "Which of the following is NOT a method of levelling?", "traverse levelling", ["spirit levelling", "barometric levelling", "trigonometric levelling"], "Spirit, trigonometric and barometric levelling are methods; 'traverse levelling' is not."),
(66, "B1", "Principal stresses", "If the shear stress is zero on two planes, the angle between those planes is:", "90°", ["45°", "135°", "225°"], "Planes of zero shear are principal planes, which are mutually perpendicular."),
(67, "B5", "Seepage", "The seepage force in soil is:", "proportional to the head loss", ["proportional to the exit radius", "parallel to the equipotential lines", "perpendicular to the flow direction"], "Seepage force = i γw V, and i is proportional to head loss; it acts along the flow lines."),
(68, "B5", "Consolidation", "The ratio of settlement at any time t to the final settlement is known as the:", "degree of consolidation", ["compression index", "coefficient of consolidation", "degree of saturation"], "U = St / S∞."),
(73, "B1", "Stress", "When a section is subjected to two equal and opposite forces acting tangentially to it, the stress produced is:", "shear stress", ["tensile stress", "lateral stress", "zero stress"], "Tangential forces produce shear stress; normal forces produce tensile or compressive stress."),
(75, "B1", "Conjugate beam", "The bending moment at any section of a conjugate beam gives, in the actual beam, the:", "deflection", ["slope", "curvature", "bending moment"], "Conjugate beam: shear → slope, moment → deflection of the real beam."),
(76, "B1", "Cables", "The bending moment induced in a flexible cable is:", "zero", ["unity", "dependent on loading", "twice the tension"], "A perfectly flexible cable cannot resist bending; it carries tension only."),
(78, "B4", "Workability", "For mass concrete work, the degree of workability should be:", "low", ["very high", "high", "medium"], "Mass concrete is placed in large open sections with vibrators; low workability keeps cement and heat low."),
(79, "B4", "Columns", "As per IS 456:2000, the cross-sectional area of longitudinal reinforcement in a column shall be:", "not less than 0.8% nor more than 6% of the gross area", ["not less than 1.8% nor more than 4%", "not less than 0.06% nor more than 0.8%", "not less than 1% nor more than 5%"], "Clause 26.5.3.1(a); 4% is a practical maximum."),
(80, "B1", "Masonry restraint", "A timber floor not bearing on a masonry wall but properly anchored to it provides the wall with:", "lateral restraint but not rotational restraint", ["rotational restraint but not lateral restraint", "both lateral and rotational restraint", "neither lateral nor rotational restraint"], "Anchors prevent lateral movement; without bearing, the floor cannot restrain rotation."),
(98, "B6", "PERT", "In PERT, the maximum time that would be needed to complete an activity is called the:", "pessimistic time estimate", ["most likely time estimate", "optimistic time estimate", "expected time estimate"], "tp is the longest time under adverse conditions; to is the shortest; te = (to + 4tm + tp)/6."),
(99, "B6", "Contract documents", "Which document defines the legal rights and obligations of the parties and may be described as the regulations under which the contract will be performed?", "General Conditions of Contract", ["Specifications", "Special provisions", "Bill of Quantities"], "GCC sets out the rights, obligations, payment, variation and dispute procedures; specifications define quality."),
]


def main():
    rng = random.Random(2082)
    qs = []
    for no, unit, topic, q, c, wr, expl in ROWS:
        item = make_q(f"NEC2082-Q{no:03d}", unit, q, c, wr, expl, rng=rng, topic=topic, source=SRC, status="reviewed")
        item["pastPaper"] = dict(PAST)
        qs.append(item)
    dump_json(CONTENT / "authored" / "past-nec-model-2082.json", {"source": "authoring/nec_model_2082.py", "questions": qs})
    print(f"{len(qs)} NEC model questions written")


if __name__ == "__main__":
    main()
