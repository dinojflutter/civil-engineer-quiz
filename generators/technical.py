"""Generate numerical civil-engineering MCQs (Part B) whose answers are computed, not typed.

Every template computes the correct value and builds wrong options from typical mistakes
(wrong formula, wrong factor, sign error, unit slip), so distractors are plausible traps.

Usage: python generators/technical.py [--per-template 25]
Writes content/generated/<unit>.json. Output is identical for the same seed.
"""
import collections
import math
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
from qlib import CONTENT, dump_json, make_q  # noqa: E402

SEED = 2080
SRC = "Generated practice item (answer computed by generators/technical.py)"


def f(x, dp=2):
    """Fixed-decimal format with thousands separators removed for clarity."""
    if dp == 0:
        return str(int(round(x)))
    return f"{x:.{dp}f}"


def options(correct, wrongs, dp=2, unit="", rng=None):
    """Return (correct_text, [3 distractor texts]). Pads with near-miss values if needed."""
    rng = rng or random
    def txt(x):
        if unit.startswith(" Rs"):  # money: "Rs 1,25,000"-style grouping is not standard in code; use "Rs 125,000"
            return f"Rs {int(round(x)):,}" + unit[3:]
        return f(x, dp) + unit
    c = txt(correct)
    out = []
    for w in list(wrongs) + [correct * k for k in (1.1, 0.9, 1.2, 0.8, 1.25, 0.75, 1.5, 0.5, 2, 1.05, 0.95)]:
        if w is None or (isinstance(w, float) and (math.isnan(w) or math.isinf(w))):
            continue
        t = txt(w)
        if t != c and t not in out and not t.startswith("-"):
            out.append(t)
        if len(out) == 3:
            break
    return c, out


# ---------------------------------------------------------------- B1 Structural Engineering
def b1_ss_udl(r):
    w, L = r.choice([5, 8, 10, 12, 15, 18, 20, 24, 25, 30]), r.choice([4, 5, 6, 8, 10, 12])
    M = w * L * L / 8
    c, d = options(M, [w * L * L / 2, w * L * L / 12, w * L * L / 4], 2, " kN·m", r)
    return ("Bending moment", f"A simply supported beam of span {L} m carries a uniformly distributed load of {w} kN/m over the whole span. The maximum bending moment is:",
            c, d, f"For a simply supported beam with UDL, Mmax = wL²/8 at midspan = {w}×{L}²/8 = {f(M)} kN·m. wL²/12 is the support moment of a fixed beam and wL²/2 is for a cantilever.")


def b1_ss_point(r):
    P, L = r.choice([10, 20, 30, 40, 50, 60, 80, 100, 120]), r.choice([3, 4, 5, 6, 8, 10])
    M = P * L / 4
    c, d = options(M, [P * L / 8, P * L / 2, P * L], 2, " kN·m", r)
    return ("Bending moment", f"A simply supported beam of span {L} m carries a point load of {P} kN at midspan. The maximum bending moment is:",
            c, d, f"Mmax = PL/4 = {P}×{L}/4 = {f(M)} kN·m. PL/8 is the fixed-end/midspan moment of a fixed beam with central load.")


def b1_cantilever(r):
    if r.random() < 0.5:
        w, L = r.choice([4, 5, 6, 8, 10, 12, 15, 20]), r.choice([2, 2.5, 3, 4, 5])
        M = w * L * L / 2
        c, d = options(M, [w * L * L / 8, w * L * L, w * L * L / 3], 2, " kN·m", r)
        return ("Cantilever", f"A cantilever of length {L} m carries a UDL of {w} kN/m over its full length. The bending moment at the fixed end is:",
                c, d, f"M = wL²/2 = {w}×{L}²/2 = {f(M)} kN·m (hogging), maximum at the fixed support.")
    P, L = r.choice([5, 10, 15, 20, 25, 40, 50]), r.choice([1.5, 2, 2.5, 3, 4])
    M = P * L
    c, d = options(M, [P * L / 2, P * L / 4, 2 * P * L], 2, " kN·m", r)
    return ("Cantilever", f"A cantilever of length {L} m carries a point load of {P} kN at its free end. The bending moment at the fixed end is:",
            c, d, f"M = P × L = {P}×{L} = {f(M)} kN·m.")


def b1_reaction(r):
    L = r.choice([5, 6, 8, 10, 12])
    a = r.choice([x for x in range(1, L) if 2 * x != L])
    P = r.choice([12, 20, 24, 30, 36, 40, 60, 90, 120])
    RA = P * (L - a) / L
    c, d = options(RA, [P * a / L, P / 2, P * (L - a) / a if a else None], 2, " kN", r)
    return ("Support reactions", f"A simply supported beam AB of span {L} m carries a point load of {P} kN at {a} m from support A. The reaction at A is:",
            c, d, f"Taking moments about B: RA × {L} = {P} × ({L}−{a}) → RA = {f(RA)} kN. The support nearer to the load carries more.")


def b1_rect_I(r):
    b, dd = r.choice([150, 200, 230, 250, 300]), r.choice([300, 350, 400, 450, 500, 600])
    I = b * dd ** 3 / 12 / 1e6
    c, d = options(I, [b * dd ** 3 / 3 / 1e6, dd * b ** 3 / 12 / 1e6, b * dd ** 3 / 36 / 1e6], 1, " × 10⁶ mm⁴", r)
    return ("Moment of inertia", f"The moment of inertia of a rectangular section {b} mm wide and {dd} mm deep about its horizontal centroidal axis is:",
            c, d, f"I = bd³/12 = {b}×{dd}³/12 = {f(I, 1)} × 10⁶ mm⁴. bd³/3 is about the base; b³d/12 is about the vertical axis.")


def b1_section_modulus(r):
    b, dd = r.choice([150, 200, 230, 250, 300]), r.choice([300, 400, 450, 500, 600])
    Z = b * dd ** 2 / 6 / 1e6
    c, d = options(Z, [b * dd ** 2 / 12 / 1e6, dd * b ** 2 / 6 / 1e6, b * dd ** 2 / 4 / 1e6], 2, " × 10⁶ mm³", r)
    return ("Section modulus", f"The elastic section modulus of a rectangular beam {b} mm × {dd} mm (depth {dd} mm) about the major axis is:",
            c, d, f"Z = I/ymax = (bd³/12)/(d/2) = bd²/6 = {f(Z)} × 10⁶ mm³. bd²/4 is the plastic modulus.")


def b1_shape_factor(r):
    shapes = [("rectangular", "1.50"), ("solid circular", "1.70"), ("diamond (square with diagonal vertical)", "2.00"), ("thin-walled I-section (typical rolled I)", "about 1.12–1.15")]
    s, v = r.choice(shapes)
    d = [x for _, x in shapes if x != v][:3]
    return ("Plastic analysis", f"The shape factor of a {s} section is:", v, d,
            "Shape factor = plastic modulus / elastic modulus. Rectangle 1.5, solid circle 16/3π ≈ 1.70, diamond 2.0, I-section ≈ 1.12–1.15.")


def b1_elongation(r):
    P = r.choice([50, 80, 100, 120, 150, 200])
    L = r.choice([1, 1.5, 2, 2.5, 3, 4])
    A = r.choice([250, 400, 500, 625, 800, 1000])
    E = 200000
    dl = P * 1000 * L * 1000 / (A * E)
    c, d = options(dl, [P * 1000 * L / (A * E), dl * 10, P * L * 1000 / (A * E)], 3, " mm", r)
    return ("Stress and strain", f"A steel bar of length {L} m and cross-sectional area {A} mm² carries an axial tensile load of {P} kN. If E = 200 GPa, its elongation is:",
            c, d, f"δ = PL/AE = ({P}×10³ N × {L}×10³ mm)/({A} mm² × 2×10⁵ N/mm²) = {f(dl, 3)} mm. Keep N and mm consistent.")


def b1_stress(r):
    P = r.choice([100, 150, 200, 250, 300, 400, 500])
    side = r.choice([100, 150, 200, 250])
    s = P * 1000 / side ** 2
    c, d = options(s, [s * 2, s / 2, P / side ** 2 * 100], 2, " N/mm²", r)
    return ("Stress and strain", f"A short square column {side} mm × {side} mm carries an axial load of {P} kN. The compressive stress is:",
            c, d, f"σ = P/A = {P}×10³ / ({side}×{side}) = {f(s)} N/mm².")


def b1_euler(r):
    P = r.choice([100, 120, 150, 200, 250, 300])
    cases = [("both ends fixed", 4 * P), ("one end fixed and the other free", P / 4), ("one end fixed and the other hinged", 2 * P)]
    name, val = r.choice(cases)
    wr = [x for _, x in cases if x != val] + [P, 2 * P, P / 2, 4 * P]
    c, d = options(val, wr, 0, " kN", r)
    return ("Columns (Euler)", f"A long column with both ends hinged has an Euler crippling load of {P} kN. The same column with {name} will have a crippling load of about:",
            c, d, "Pcr = π²EI/Le². Le = L (hinged–hinged), 0.5L (fixed–fixed → 4P), 2L (fixed–free → P/4), L/√2 (fixed–hinged → 2P).")


def b1_shear_rect(r):
    V = r.choice([30, 45, 60, 75, 90, 120])
    b, dd = r.choice([150, 200, 250, 300]), r.choice([300, 400, 450, 500])
    avg = V * 1000 / (b * dd)
    c, d = options(1.5 * avg, [avg, 4 / 3 * avg, 2 * avg], 3, " N/mm²", r)
    return ("Shear stress", f"A rectangular beam {b} mm × {dd} mm is subjected to a shear force of {V} kN. The maximum shear stress is:",
            c, d, f"τmax = 1.5 × V/(bd) = 1.5 × {f(avg, 3)} = {f(1.5 * avg, 3)} N/mm². The factor 4/3 applies to a solid circular section.")


def b1_dsi(r):
    n = r.choice([2, 3, 4, 5, 6])
    c, d = options(n - 1, [n, n + 1, n - 2 if n > 2 else n + 2], 0, "", r)
    return ("Indeterminacy", f"A continuous beam of {n} equal spans rests on simple supports (one hinge, the rest rollers) and carries vertical loads. Its degree of static indeterminacy is:",
            c, d, f"Reactions = {n + 1} (all vertical for vertical loads), equilibrium equations = 2, so DSI = {n + 1} − 2 = {n - 1}.")


# ---------------------------------------------------------------- B2 Engineering Survey
def b2_rl(r):
    bm = r.choice([100.000, 150.000, 250.500, 1250.000, 1337.250])
    bs = round(r.uniform(0.6, 3.2), 3)
    fs = round(r.uniform(0.4, 3.6), 3)
    rl = bm + bs - fs
    c, d = options(rl, [bm - bs + fs, bm + bs + fs, bm + fs - bs + 0.0 if abs(fs - bs) > 0.02 else bm - fs], 3, " m", r)
    return ("Levelling", f"The RL of a benchmark is {bm:.3f} m. A back sight of {bs:.3f} m is taken on it and a fore sight of {fs:.3f} m on point P. The RL of P is:",
            c, d, f"HI = RL(BM) + BS = {bm + bs:.3f} m; RL(P) = HI − FS = {rl:.3f} m.")


def b2_rise_fall(r):
    a = round(r.uniform(0.5, 3.5), 3)
    b = round(r.uniform(0.5, 3.5), 3)
    if abs(a - b) < 0.05:
        b = round(a + 0.735, 3)
    diff = abs(a - b)
    higher = "higher" if b < a else "lower"
    other = "lower" if higher == "higher" else "higher"
    c = f"{diff:.3f} m {higher} than A"
    d = [f"{diff:.3f} m {other} than A", f"{a + b:.3f} m {higher} than A", f"{a + b:.3f} m {other} than A"]
    return ("Levelling", f"Consecutive staff readings from one instrument set-up are {a:.3f} m at A and {b:.3f} m at B. Point B is:",
            c, d, f"A smaller staff reading means a higher point. Difference = |{a:.3f} − {b:.3f}| = {diff:.3f} m, so B is {higher} ({'rise' if higher == 'higher' else 'fall'}).")


def qb(theta):
    theta %= 360
    if theta <= 90:
        return f"N {theta}° E"
    if theta <= 180:
        return f"S {180 - theta}° E"
    if theta <= 270:
        return f"S {theta - 180}° W"
    return f"N {360 - theta}° W"


def b2_wcb_qb(r):
    t = r.choice([x for x in range(3, 358) if x % 90])
    c = qb(t)
    a = int(c.split()[1][:-1])
    cands = [f"{c.split()[0]} {90 - a}° {c.split()[2]}", f"{'S' if c[0] == 'N' else 'N'} {a}° {c.split()[2]}",
             f"{c.split()[0]} {a}° {'W' if c.endswith('E') else 'E'}", f"{'S' if c[0] == 'N' else 'N'} {a}° {'W' if c.endswith('E') else 'E'}"]
    d = [x for x in dict.fromkeys(cands) if x != c][:3]
    return ("Compass survey", f"The whole circle bearing of a line is {t}°. Its reduced (quadrantal) bearing is:",
            c, d, f"{t}° lies in the {'NE' if t < 90 else 'SE' if t < 180 else 'SW' if t < 270 else 'NW'} quadrant, so RB = {c}.")


def b2_back_bearing(r):
    t = r.choice([x for x in range(3, 358) if x != 180])
    bb = (t + 180) % 360
    c, d = options(bb, [(t + 90) % 360, (360 - t) % 360, (t - 90) % 360, (bb + 2) % 360], 0, "°", r)
    return ("Compass survey", f"The fore bearing of a line AB is {t}° (WCB). The back bearing of AB is:",
            c, d, f"BB = FB ± 180° → {t}° {'+' if t < 180 else '−'} 180° = {bb}°.")


def b2_true_bearing(r):
    m = r.choice(range(10, 350))
    dec = r.choice([1, 1.5, 2, 2.5, 3, 4, 5])
    side = r.choice(["E", "W"])
    tb = m + dec if side == "E" else m - dec
    c, d = options(tb, [m - dec if side == "E" else m + dec, m, m + 2 * dec], 1, "°", r)
    return ("Compass survey", f"The magnetic bearing of a line is {m}° and the magnetic declination is {dec}° {side}. The true bearing is:",
            c, d, f"True bearing = magnetic bearing {'+' if side == 'E' else '−'} declination ({side}) = {f(tb, 1)}°.")


def b2_tacheometry(r):
    s = round(r.uniform(0.4, 2.8), 3)
    C = r.choice([0, 0, 0.3, 0.5])
    D = 100 * s + C
    c, d = options(D, [100 * s, 10 * s + C, 100 * s - C if C else 50 * s], 2, " m", r)
    cs = "zero" if C == 0 else f"{C} m"
    return ("Tacheometry", f"With a tacheometer having multiplying constant 100 and additive constant {cs}, the staff intercept on a horizontal sight is {s:.3f} m. The horizontal distance is:",
            c, d, f"D = K·s + C = 100 × {s:.3f} + {C} = {f(D)} m.")


def b2_curve(r):
    R = r.choice([100, 150, 200, 250, 300, 400, 500])
    D = r.choice([20, 30, 36, 40, 45, 50, 60, 72, 90])
    L = math.pi * R * D / 180
    T = R * math.tan(math.radians(D / 2))
    LC = 2 * R * math.sin(math.radians(D / 2))
    if r.random() < 0.5:
        c, d = options(L, [T, LC, 2 * T], 2, " m", r)
        return ("Curves", f"A simple circular curve of radius {R} m has a deflection angle of {D}°. The length of the curve is:",
                c, d, f"L = πRΔ/180 = π×{R}×{D}/180 = {f(L)} m. (Tangent length = R tan(Δ/2) = {f(T)} m; long chord = 2R sin(Δ/2) = {f(LC)} m.)")
    c, d = options(T, [L, LC, R * math.sin(math.radians(D / 2))], 2, " m", r)
    return ("Curves", f"For a simple circular curve of radius {R} m and deflection angle {D}°, the tangent length is:",
            c, d, f"T = R tan(Δ/2) = {R} × tan {D / 2:g}° = {f(T)} m.")


def b2_scale(r):
    n = r.choice([500, 1000, 2000, 2500, 5000, 10000, 25000, 50000])
    cm = r.choice([2, 2.5, 3.2, 4, 4.8, 6, 7.5, 12])
    g = cm * n / 100
    c, d = options(g, [g * 10, g / 10, cm * n / 1000], 1, " m", r)
    return ("Scales and maps", f"On a map drawn to RF 1:{n}, the distance between two points measures {cm} cm. The ground distance is:",
            c, d, f"Ground distance = {cm} cm × {n} = {cm * n:g} cm = {f(g, 1)} m.")


def b2_contour(r):
    ci = r.choice([0.5, 1, 2, 2.5, 5, 10])
    g = r.choice([10, 15, 20, 25, 30, 40, 50])
    he = ci * g
    c, d = options(he, [ci / g, g / ci, ci * g / 2], 2, " m", r)
    return ("Contouring", f"A road is to be laid at a uniform gradient of 1 in {g} on a map with contour interval {ci} m. The horizontal equivalent between contours is:",
            c, d, f"HE = CI × gradient denominator = {ci} × {g} = {f(he)} m.")


def b2_wrong_chain(r):
    Ln = r.choice([20, 30])
    err = r.choice([0.05, 0.08, 0.1, 0.12, 0.15, 0.2])
    long = r.choice([True, False])
    Lw = Ln + err if long else Ln - err
    meas = r.choice([180, 250, 300, 420, 560, 640, 800])
    true = meas * Lw / Ln
    c, d = options(true, [meas * Ln / Lw, meas + err if long else meas - err, meas], 2, " m", r)
    return ("Chain survey", f"A line measured with a {Ln} m chain was found to be {meas} m long. The chain was {err * 100:g} cm too {'long' if long else 'short'}. The true length of the line is:",
            c, d, f"True length = measured × L'/L = {meas} × {Lw:g}/{Ln} = {f(true)} m. A long chain gives a measured length that is too small.")


def b2_curv_ref(r):
    dkm = r.choice([1, 1.5, 2, 2.5, 3, 4, 5])
    cr = 0.0673 * dkm ** 2
    c, d = options(cr, [0.0785 * dkm ** 2, 0.0112 * dkm ** 2, 0.0673 * dkm], 4, " m", r)
    return ("Levelling", f"The combined correction for curvature and refraction for a sight distance of {dkm} km is:",
            c, d, f"Combined correction = 0.0673 d² = 0.0673 × {dkm}² = {f(cr, 4)} m (subtractive). Curvature alone = 0.0785 d², refraction = 0.0112 d².")


def b2_lat_dep(r):
    L = r.choice([50, 80, 100, 120, 150, 200, 250])
    th = r.choice([30, 45, 60, 20, 40, 70])
    lat, dep = L * math.cos(math.radians(th)), L * math.sin(math.radians(th))
    if r.random() < 0.5:
        c, d = options(lat, [dep, L, L * math.tan(math.radians(th))], 2, " m", r)
        return ("Traversing", f"A traverse line is {L} m long with reduced bearing N {th}° E. Its latitude is:",
                c, d, f"Latitude = L cos θ = {L} × cos {th}° = {f(lat)} m (+ northing).")
    c, d = options(dep, [lat, L, L * math.tan(math.radians(th))], 2, " m", r)
    return ("Traversing", f"A traverse line is {L} m long with reduced bearing N {th}° E. Its departure is:",
            c, d, f"Departure = L sin θ = {L} × sin {th}° = {f(dep)} m (+ easting).")


def b2_closing_error(r):
    k = r.choice([1, 2, 3, 4, 5, 6])
    a, b = r.choice([(3, 4), (6, 8), (5, 12), (8, 15)])
    hyp = {(3, 4): 5, (6, 8): 10, (5, 12): 13, (8, 15): 17}[(a, b)]
    s = k / 100
    c, d = options(hyp * s, [(a + b) * s, abs(b - a) * s, max(a, b) * s], 2, " m", r)
    return ("Traversing", f"In a closed traverse, the sum of latitudes is +{a * s:.2f} m and the sum of departures is −{b * s:.2f} m. The closing error is:",
            c, d, f"e = √(ΣL² + ΣD²) = √({a * s:.2f}² + {b * s:.2f}²) = {hyp * s:.2f} m.")


def b2_interior(r):
    n = r.choice(range(4, 13))
    s = (2 * n - 4) * 90
    c, d = options(s, [(2 * n + 4) * 90, (n - 2) * 90, n * 180], 0, "°", r)
    return ("Traversing", f"For a closed traverse with {n} sides, the theoretical sum of the interior angles is:",
            c, d, f"Σ interior angles = (2n − 4) × 90° = (2×{n} − 4) × 90° = {s}°. (Exterior angles: (2n + 4) × 90°.)")


def b2_area_offsets(r):
    dd = r.choice([5, 10, 15, 20])
    o = [round(r.uniform(2, 12), 1) for _ in range(5)]
    trap = dd * ((o[0] + o[-1]) / 2 + sum(o[1:-1]))
    simp = dd / 3 * ((o[0] + o[-1]) + 4 * (o[1] + o[3]) + 2 * o[2])
    if abs(trap - simp) < 0.3:
        o[2] += 3
        trap = dd * ((o[0] + o[-1]) / 2 + sum(o[1:-1]))
        simp = dd / 3 * ((o[0] + o[-1]) + 4 * (o[1] + o[3]) + 2 * o[2])
    rule = r.choice(["trapezoidal", "Simpson's"])
    corr, other = (trap, simp) if rule == "trapezoidal" else (simp, trap)
    c, d = options(corr, [other, dd * sum(o), dd * sum(o) / 2], 2, " m²", r)
    return ("Area computation", f"Offsets taken at {dd} m intervals from a chain line are {', '.join(str(x) for x in o)} m. By the {rule} rule the area is:",
            c, d, f"Trapezoidal: d[(o₁+oₙ)/2 + Σ middle] = {f(trap)} m². Simpson's: d/3[(o₁+oₙ) + 4Σeven + 2Σodd] = {f(simp)} m².")


# ---------------------------------------------------------------- B3 Construction Materials
def b3_fineness(r):
    cum = sorted(r.sample(range(2, 99), 6))
    fm = sum(cum) / 100
    c, d = options(fm, [sum(cum) / 6 / 10, sum(cum) / 100 + 1, (sum(cum) - cum[-1]) / 100], 2, "", r)
    return ("Aggregates", f"The cumulative percentages retained on the standard sieves (4.75 mm down to 150 µm) are {', '.join(map(str, cum))}. The fineness modulus of the sand is:",
            c, d, f"FM = Σ cumulative % retained / 100 = {sum(cum)}/100 = {f(fm)}. Fine sand ≈ 2.2–2.6, medium 2.6–2.9, coarse 2.9–3.2.")


def b3_mortar(r):
    x = r.choice([3, 4, 5, 6])
    V = r.choice([1, 2, 2.5, 3, 4, 5])
    dry = 1.27 * V
    cem = dry / (1 + x) / 0.0347
    c, d = options(cem, [V / (1 + x) / 0.0347, 1.54 * V / (1 + x) / 0.0347, dry / x / 0.0347], 2, " bags", r)
    return ("Mortar", f"Cement mortar 1:{x} is required for {V} m³ of wet mortar. Taking the dry volume factor as 1.27 and one bag of cement as 0.0347 m³, the cement required is about:",
            c, d, f"Dry volume = 1.27 × {V} = {f(dry, 3)} m³; cement = {f(dry, 3)}/{1 + x} = {f(dry / (1 + x), 3)} m³ = {f(cem)} bags.")


def b3_brick_count(r):
    sizes = [((240, 115, 57), 10), ((230, 110, 55), 10), ((190, 90, 90), 10), ((230, 110, 70), 10)]
    (l, b, h), j = r.choice(sizes)
    V = r.choice([1, 2, 5, 10])
    n = V / ((l + j) * (b + j) * (h + j) / 1e9)
    nb = V / (l * b * h / 1e9)
    c, d = options(n, [nb, n * 0.9, n * 1.1], 0, " bricks", r)
    return ("Bricks", f"Bricks of size {l} × {b} × {h} mm are laid with {j} mm mortar joints. The number of bricks needed for {V} m³ of brickwork (ignoring wastage) is about:",
            c, d, f"Size with mortar = {l + j}×{b + j}×{h + j} mm = {(l + j) * (b + j) * (h + j) / 1e9:.6f} m³; bricks = {V}/{(l + j) * (b + j) * (h + j) / 1e9:.6f} ≈ {f(n, 0)}.")


# ---------------------------------------------------------------- B4 Concrete Technology
def b4_nominal_mix(r):
    mix = r.choice([(1, 1, 2), (1, 1.5, 3), (1, 2, 4), (1, 3, 6), (1, 4, 8)])
    s = sum(mix)
    bags = 1.54 / s / 0.0347
    c, d = options(bags, [1 / s / 0.0347, 1.27 / s / 0.0347, 1.54 / (s - 1) / 0.0347], 2, " bags", r)
    mx = ":".join(f"{m:g}" for m in mix)
    return ("Mix proportion", f"For 1 m³ of nominal mix concrete {mx}, taking dry volume factor 1.54 and 1 bag of cement = 0.0347 m³, the number of cement bags required is:",
            c, d, f"Cement = 1.54/({s:g}) = {f(1.54 / s, 4)} m³ = {f(bags)} bags. 1.27 is the factor used for mortar, not concrete.")


def b4_target_mean(r):
    fck = r.choice([15, 20, 25, 30, 35, 40])
    sd = r.choice([3.5, 4.0, 5.0])
    t = fck + 1.65 * sd
    c, d = options(t, [fck + 1.96 * sd, fck + sd, fck + 2.33 * sd], 2, " N/mm²", r)
    return ("Mix design", f"For M{fck} concrete with an assumed standard deviation of {sd} N/mm², the target mean strength using the 5% defective criterion (f'ck = fck + k·s) is:",
            c, d, f"f'ck = fck + 1.65 s = {fck} + 1.65×{sd} = {f(t)} N/mm² (5% of results allowed to fall below fck).")


def b4_flexural(r):
    fck = r.choice([15, 20, 25, 30, 35, 40])
    fcr = 0.7 * math.sqrt(fck)
    c, d = options(fcr, [0.5 * math.sqrt(fck), 0.7 * fck / 10, 0.25 * math.sqrt(fck) * 2.2], 2, " N/mm²", r)
    return ("Properties of hardened concrete", f"As per IS 456:2000, the flexural strength (modulus of rupture) of M{fck} concrete is:",
            c, d, f"fcr = 0.7 √fck = 0.7 × √{fck} = {f(fcr)} N/mm².")


def b4_ec(r):
    fck = r.choice([15, 20, 25, 30, 35, 40])
    Ec = 5000 * math.sqrt(fck)
    c, d = options(Ec, [5700 * math.sqrt(fck), 4700 * math.sqrt(fck), 1000 * fck], 0, " N/mm²", r)
    return ("Properties of hardened concrete", f"As per IS 456:2000, the short-term modulus of elasticity of M{fck} concrete is:",
            c, d, f"Ec = 5000 √fck = 5000 × √{fck} ≈ {f(Ec, 0)} N/mm². (5700√fck was the old IS 456:1978 value; 4700√fck is ACI.)")


def b4_water(r):
    wc = r.choice([0.4, 0.45, 0.5, 0.55, 0.6])
    bags = r.choice([1, 2, 5, 6, 8, 10])
    w = wc * 50 * bags
    c, d = options(w, [w / wc / wc if wc else None, 50 * bags / wc, wc * 50 * bags / 2], 1, " litres", r)
    return ("Water–cement ratio", f"Concrete is made with {bags} bag(s) of cement (50 kg each) at a water–cement ratio of {wc}. The water required is:",
            c, d, f"Water = w/c × cement = {wc} × {50 * bags} kg = {f(w, 1)} kg ≈ {f(w, 1)} litres.")


def b4_cube(r):
    P = r.choice([337.5, 450, 562.5, 675, 787.5, 900, 540, 607.5])
    side = 150
    s = P * 1000 / side ** 2
    c, d = options(s, [P * 1000 / (side * side * 1.5), s * 1.5, P / side], 2, " N/mm²", r)
    return ("Testing of concrete", f"A {side} mm concrete cube fails under a compressive load of {P} kN. Its compressive strength is:",
            c, d, f"Strength = P/A = {P}×10³ N / ({side}×{side}) mm² = {f(s)} N/mm².")


# ---------------------------------------------------------------- B5 Geotechnical Engineering
def b5_void_porosity(r):
    if r.random() < 0.5:
        n = r.choice([0.25, 0.3, 0.35, 0.4, 0.45, 0.5])
        e = n / (1 - n)
        c, d = options(e, [(1 - n) / n, n / (1 + n), 1 - n], 3, "", r)
        return ("Phase relationships", f"A soil sample has porosity n = {n}. Its void ratio is:", c, d, f"e = n/(1 − n) = {n}/{1 - n:g} = {f(e, 3)}.")
    e = r.choice([0.4, 0.5, 0.6, 0.65, 0.75, 0.8, 1.0])
    n = e / (1 + e)
    c, d = options(n, [e / (1 - e) if e < 1 else 1.2 * n, 1 / (1 + e), e / 2], 3, "", r)
    return ("Phase relationships", f"A soil has void ratio e = {e}. Its porosity is:", c, d, f"n = e/(1 + e) = {e}/{1 + e:g} = {f(n, 3)}.")


def b5_se_wg(r):
    G = r.choice([2.65, 2.67, 2.7, 2.72])
    w = r.choice([0.15, 0.18, 0.2, 0.22, 0.25, 0.3])
    if r.random() < 0.5:
        e = w * G
        c, d = options(e, [w / G, G / w / 10, w * G / 2], 3, "", r)
        return ("Phase relationships", f"A fully saturated soil has water content {w * 100:g}% and specific gravity of solids {G}. Its void ratio is:",
                c, d, f"Se = wG; with S = 1, e = wG = {w} × {G} = {f(e, 3)}.")
    e = round(w * G / r.choice([0.6, 0.75, 0.8, 0.9]), 2)
    S = w * G / e
    c, d = options(S * 100, [e / (w * G) * 100 if e / (w * G) < 1.5 else 50, w * 100, w * G * 100], 1, "%", r)
    return ("Phase relationships", f"A soil has water content {w * 100:g}%, G = {G} and void ratio {e}. Its degree of saturation is:",
            c, d, f"S = wG/e = {w}×{G}/{e} = {f(S * 100, 1)}%.")


def b5_dry_unit(r):
    if r.random() < 0.5:
        g = r.choice([17, 18, 18.5, 19, 19.5, 20, 21])
        w = r.choice([0.1, 0.12, 0.15, 0.18, 0.2, 0.25])
        gd = g / (1 + w)
        c, d = options(gd, [g * (1 + w), g * (1 - w), g / w / 10], 2, " kN/m³", r)
        return ("Phase relationships", f"A soil has bulk unit weight {g} kN/m³ and water content {w * 100:g}%. Its dry unit weight is:",
                c, d, f"γd = γ/(1 + w) = {g}/{1 + w:g} = {f(gd)} kN/m³.")
    G = r.choice([2.65, 2.7])
    e = r.choice([0.5, 0.6, 0.7, 0.8])
    gd = G * 10 / (1 + e)
    gs = (G + e) * 10 / (1 + e)
    c, d = options(gd, [gs, G * 10 / e, (G - 1) * 10 / (1 + e)], 2, " kN/m³", r)
    return ("Phase relationships", f"A soil has G = {G} and e = {e}. Taking γw = 10 kN/m³, its dry unit weight is:",
            c, d, f"γd = Gγw/(1 + e) = {G}×10/{1 + e:g} = {f(gd)} kN/m³. (Saturated = (G + e)γw/(1 + e) = {f(gs)}; submerged = (G − 1)γw/(1 + e).)")


def b5_limits(r):
    LL = r.choice(range(30, 71, 2))
    PL = r.choice(range(15, LL - 8))
    PI = LL - PL
    k = r.random()
    if k < 0.4:
        c, d = options(PI, [LL + PL, PL / LL * 100, (LL + PL) / 2], 0, "%", r)
        return ("Consistency limits", f"A clay has liquid limit {LL}% and plastic limit {PL}%. Its plasticity index is:", c, d, f"PI = LL − PL = {LL} − {PL} = {PI}%.")
    w = r.choice(range(PL, LL + 1))
    if k < 0.7:
        li = (w - PL) / PI
        c, d = options(li, [(LL - w) / PI, (w - PL) / LL, PI / (w - PL) if w != PL else 1.5], 2, "", r)
        return ("Consistency limits", f"A clay has LL = {LL}%, PL = {PL}% and natural water content {w}%. Its liquidity index is:",
                c, d, f"LI = (w − PL)/PI = ({w} − {PL})/{PI} = {f(li)}. Ic = (LL − w)/PI = {f((LL - w) / PI)}; LI + Ic = 1.")
    ic = (LL - w) / PI
    c, d = options(ic, [(w - PL) / PI, (LL - w) / LL, (LL - PL) / w], 2, "", r)
    return ("Consistency limits", f"A clay has LL = {LL}%, PL = {PL}% and natural water content {w}%. Its consistency index is:",
            c, d, f"Ic = (LL − w)/PI = ({LL} − {w})/{PI} = {f(ic)}.")


def b5_cu(r):
    d10 = r.choice([0.08, 0.1, 0.12, 0.15, 0.2])
    d30 = round(d10 * r.choice([1.5, 2, 2.5, 3]), 3)
    d60 = round(d30 * r.choice([1.5, 2, 2.5, 3]), 3)
    if r.random() < 0.5:
        cu = d60 / d10
        c, d = options(cu, [d10 / d60, d60 / d30, d30 / d10], 2, "", r)
        return ("Soil classification", f"For a sand, D10 = {d10} mm, D30 = {d30} mm and D60 = {d60} mm. Its coefficient of uniformity is:",
                c, d, f"Cu = D60/D10 = {d60}/{d10} = {f(cu)}. Well-graded sand needs Cu > 6 and Cc between 1 and 3.")
    cc = d30 ** 2 / (d10 * d60)
    c, d = options(cc, [d60 / d10, d30 / (d10 * d60), d10 * d60 / d30 ** 2], 2, "", r)
    return ("Soil classification", f"For a soil, D10 = {d10} mm, D30 = {d30} mm and D60 = {d60} mm. Its coefficient of curvature is:",
            c, d, f"Cc = D30²/(D10 × D60) = {d30}²/({d10}×{d60}) = {f(cc)}.")


def b5_ka(r):
    phi = r.choice([20, 25, 30, 35, 40])
    s = math.sin(math.radians(phi))
    ka, kp, k0 = (1 - s) / (1 + s), (1 + s) / (1 - s), 1 - s
    if r.random() < 0.5 or phi != 30:
        c, d = options(ka, [kp, k0, s], 3, "", r)
        return ("Earth pressure", f"For a cohesionless backfill with φ = {phi}°, Rankine's coefficient of active earth pressure is:",
                c, d, f"Ka = (1 − sin φ)/(1 + sin φ) = tan²(45° − φ/2) = {f(ka, 3)}. Kp = {f(kp, 3)}; K0 (Jaky) = 1 − sin φ = {f(k0, 3)}.")
    g, H = r.choice([16, 17, 18, 19, 20]), r.choice([3, 4, 5, 6])
    Pa = 0.5 * ka * g * H * H
    c, d = options(Pa, [ka * g * H * H, 0.5 * kp * g * H * H, 0.5 * g * H * H], 2, " kN/m", r)
    return ("Earth pressure", f"A smooth vertical retaining wall {H} m high retains dry sand (φ = 30°, γ = {g} kN/m³) with a horizontal surface. The total active thrust per metre run is:",
            c, d, f"Ka = 1/3; Pa = ½ Ka γ H² = 0.5 × (1/3) × {g} × {H}² = {f(Pa)} kN/m, acting at H/3 above the base.")


def b5_darcy(r):
    k = r.choice([1, 2, 3, 5, 8]) * 1e-4
    h, L, A = r.choice([2, 3, 4, 5, 6]), r.choice([10, 15, 20, 25, 30]), r.choice([1, 2, 5, 10])
    q = k * h / L * A
    c, d = options(q * 1e6, [k * L / h * A * 1e6, k * h * A * 1e6, k * h / L * 1e6], 2, " × 10⁻⁶ m³/s", r)
    return ("Permeability", f"Water flows through a soil of permeability {k * 1e4:g} × 10⁻⁴ m/s under a head loss of {h} m over a length of {L} m. For a cross-sectional area of {A} m², the discharge is:",
            c, d, f"q = k i A = {k * 1e4:g}×10⁻⁴ × ({h}/{L}) × {A} = {f(q * 1e6)} × 10⁻⁶ m³/s.")


def b5_shear(r):
    c0 = r.choice([0, 5, 10, 15, 20, 25])
    sig = r.choice([50, 80, 100, 120, 150, 200])
    phi = r.choice([30, 45, 20, 25])
    tau = c0 + sig * math.tan(math.radians(phi))
    c, d = options(tau, [c0 + sig * math.sin(math.radians(phi)), sig * math.tan(math.radians(phi)) if c0 else tau * 1.3, c0 + sig * math.cos(math.radians(phi))], 2, " kPa", r)
    return ("Shear strength", f"A soil has cohesion {c0} kPa and angle of internal friction {phi}°. Its shear strength on a plane with normal stress {sig} kPa is:",
            c, d, f"Mohr–Coulomb: τf = c + σ tan φ = {c0} + {sig} × tan {phi}° = {f(tau)} kPa.")


def b5_dr(r):
    emax, emin = r.choice([(0.9, 0.4), (0.85, 0.45), (1.0, 0.5), (0.8, 0.35)])
    e = round(r.uniform(emin + 0.05, emax - 0.05), 2)
    dr = (emax - e) / (emax - emin) * 100
    c, d = options(dr, [(e - emin) / (emax - emin) * 100, (emax - e) / emax * 100, e / emax * 100], 1, "%", r)
    return ("Index properties", f"For a sand, emax = {emax}, emin = {emin} and the in-situ void ratio is {e}. Its relative density is:",
            c, d, f"Dr = (emax − e)/(emax − emin) = ({emax} − {e})/({emax} − {emin}) = {f(dr, 1)}%.")


# ---------------------------------------------------------------- B6 Construction Management
def b6_pert(r):
    a = r.choice(range(2, 9))
    m = a + r.choice(range(1, 6))
    b = m + r.choice(range(2, 10))
    if r.random() < 0.6:
        te = (a + 4 * m + b) / 6
        c, d = options(te, [(a + m + b) / 3, (a + 2 * m + b) / 4, (b - a) / 6 + m], 2, " days", r)
        return ("PERT", f"An activity has optimistic time {a} days, most likely time {m} days and pessimistic time {b} days. Its expected time in PERT is:",
                c, d, f"te = (to + 4tm + tp)/6 = ({a} + 4×{m} + {b})/6 = {f(te)} days.")
    sd = (b - a) / 6
    c, d = options(sd * sd, [sd, (b - a) / 3, ((b - a) / 3) ** 2], 3, "", r)
    return ("PERT", f"For an activity with to = {a}, tm = {m} and tp = {b} days, the variance of the activity time is:",
            c, d, f"σ = (tp − to)/6 = {f(sd, 3)}; variance σ² = {f(sd * sd, 3)} days².")


def b6_float(r):
    es = r.choice(range(0, 30))
    dur = r.choice(range(2, 12))
    lf = es + dur + r.choice(range(0, 9))
    tf = lf - es - dur
    c, d = options(tf, [lf - es, lf - dur, lf + es - dur], 0, " days", r)
    return ("CPM floats", f"An activity has duration {dur} days, earliest start {es} and latest finish {lf}. Its total float is:",
            c, d, f"TF = LF − ES − duration = {lf} − {es} − {dur} = {tf} days. Zero total float means the activity is critical.")


def b6_cpm(r):
    acts = {"A": [], "B": [], "C": ["A"], "D": ["A"], "E": ["B", "C"], "F": ["D", "E"]}
    want = r.choice(["A–C–E–F", "A–D–F", "B–E–F"])  # each path equally likely to be critical
    for _ in range(500):
        du = {k: r.choice(range(2, 13)) for k in acts}
        paths = {"A–C–E–F": du["A"] + du["C"] + du["E"] + du["F"], "A–D–F": du["A"] + du["D"] + du["F"], "B–E–F": du["B"] + du["E"] + du["F"]}
        vals = sorted(paths.values())
        if vals[-1] > vals[-2] and max(paths, key=paths.get) == want:
            break
    crit = max(paths, key=paths.get)
    desc = "; ".join(f"{k} ({du[k]} d{', after ' + ' & '.join(v) if v else ''})" for k, v in acts.items())
    if r.random() < 0.5:
        T = paths[crit]
        c, d = options(T, [v for p, v in paths.items() if p != crit] + [sum(du.values())], 0, " days", r)
        return ("CPM network", f"Activities (duration, predecessors): {desc}. The project duration is:",
                c, d, f"Path lengths: " + ", ".join(f"{p} = {v}" for p, v in paths.items()) + f". The longest path {crit} gives {T} days.")
    d = [p for p in paths if p != crit] + ["B–D–F"]
    return ("CPM network", f"Activities (duration, predecessors): {desc}. The critical path is:",
            crit, d[:3], f"Path lengths: " + ", ".join(f"{p} = {v}" for p, v in paths.items()) + f". The longest is {crit}. (B–D–F is not a valid path: D follows A.)")


def b6_crash(r):
    nc, cc = r.choice(range(8, 16)), None
    cd = nc - r.choice(range(2, 5))
    ncost = r.choice(range(10, 40)) * 1000
    ccost = ncost + r.choice(range(2, 12)) * 1000
    slope = (ccost - ncost) / (nc - cd)
    c, d = options(slope, [(ccost - ncost) / nc, ccost / cd, (ccost + ncost) / (nc - cd)], 0, " Rs/day", r)
    return ("Time–cost trade-off", f"An activity has normal duration {nc} days at Rs {ncost} and crash duration {cd} days at Rs {ccost}. Its cost slope is:",
            c, d, f"Cost slope = (crash cost − normal cost)/(normal time − crash time) = ({ccost} − {ncost})/({nc} − {cd}) = {f(slope, 0)} Rs/day.")


# ---------------------------------------------------------------- B7 Estimating, Costing and Valuation
def b7_trench(r):
    L, B, D = r.choice([10, 12, 15, 20, 25, 30]), r.choice([0.6, 0.75, 0.9, 1.0, 1.2]), r.choice([0.9, 1.0, 1.2, 1.5])
    V = L * B * D
    c, d = options(V, [L * B, (L + B) * D, L * B * D / 2], 2, " m³", r)
    return ("Earthwork", f"A foundation trench is {L} m long, {B} m wide and {D} m deep. The quantity of earthwork in excavation is:",
            c, d, f"V = L × B × D = {L} × {B} × {D} = {f(V)} m³.")


def b7_prismoidal(r):
    A1, A2 = r.choice([10, 12, 15, 18, 20]), r.choice([14, 16, 22, 25, 30])
    Am = round((A1 + A2) / 2 + r.choice([-2, -1, 1, 2, 3]), 1)
    L = r.choice([20, 30, 40, 50])
    pr = L / 6 * (A1 + 4 * Am + A2)
    tr = L * (A1 + A2) / 2
    c, d = options(pr, [tr, L * Am, L / 3 * (A1 + 4 * Am + A2)], 2, " m³", r)
    return ("Earthwork", f"The end areas of an embankment section {L} m long are {A1} m² and {A2} m², and the mid-section area is {Am} m². By the prismoidal formula the volume is:",
            c, d, f"V = L/6 (A1 + 4Am + A2) = {L}/6 × ({A1} + 4×{Am} + {A2}) = {f(pr)} m³. Trapezoidal (average end area) gives {f(tr)} m³.")


def b7_steel(r):
    dia = r.choice([8, 10, 12, 16, 20, 25, 32])
    L = r.choice([6, 9, 12, 15, 24, 50, 100])
    w = dia * dia / 162 * L
    c, d = options(w, [dia * dia / 100 * L, dia / 162 * L, dia * dia / 162], 2, " kg", r)
    return ("Reinforcement", f"The weight of {L} m of {dia} mm diameter steel bar is approximately:",
            c, d, f"Unit weight = d²/162 kg/m = {dia}²/162 = {f(dia * dia / 162, 3)} kg/m; × {L} m = {f(w)} kg.")


def b7_plaster(r):
    L, B, H = r.choice([3, 3.5, 4, 4.5, 5, 6]), r.choice([3, 3.5, 4]), r.choice([2.8, 3, 3.2])
    door = r.choice([(1, 2.1), (0.9, 2.1)])
    win = r.choice([(1.2, 1.2), (1.5, 1.2), (1, 1.2)])
    A = 2 * (L + B) * H - door[0] * door[1] - win[0] * win[1]
    c, d = options(A, [2 * (L + B) * H, (L + B) * H, 2 * (L + B) * H + L * B], 2, " m²", r)
    return ("Plastering", f"A room has internal dimensions {L} m × {B} m and height {H} m, with one door {door[0]} × {door[1]} m and one window {win[0]} × {win[1]} m. Taking full deduction for both openings, the area of internal wall plaster is:",
            c, d, f"Gross = 2(L + B)H = {f(2 * (L + B) * H)} m²; less door {door[0] * door[1]:g} and window {win[0] * win[1]:g} m² = {f(A)} m². (This question states full deduction; standard modes of measurement deduct only openings above a size limit.)")


def b7_sl_dep(r):
    C = r.choice(range(5, 50)) * 100000
    S = round(C * r.choice([0.05, 0.1, 0.15]), -3)
    n = r.choice([5, 8, 10, 15, 20, 25])
    D = (C - S) / n
    c, d = options(D, [C / n, (C + S) / n, (C - S) / (n - 1)], 0, " Rs/yr", r)
    return ("Valuation (depreciation)", f"A machine costs Rs {C:,} and has a salvage value of Rs {S:,.0f} after {n} years. The annual depreciation by the straight-line method is:",
            c, d, f"D = (C − S)/n = ({C:,} − {S:,.0f})/{n} = Rs {f(D, 0)} per year.")


def b7_db_dep(r):
    C = r.choice(range(5, 40)) * 100000
    rr = r.choice([0.1, 0.15, 0.2, 0.25])
    k = r.choice([2, 3, 4, 5])
    V = C * (1 - rr) ** k
    c, d = options(V, [C * (1 - rr * k), C * (1 + rr) ** -k, C * (1 - rr) ** (k - 1)], 0, " Rs", r)
    return ("Valuation (depreciation)", f"An asset costs Rs {C:,}. Using the declining-balance method at {rr * 100:g}% per year, its book value after {k} years is:",
            c, d, f"V = C(1 − r)ⁿ = {C:,} × {1 - rr:g}^{k} = Rs {f(V, 0)}.")


def b7_overhead(r):
    X = r.choice(range(20, 200)) * 1000
    p = r.choice([10, 12, 15, 20])
    V = X * (1 + p / 100)
    c, d = options(V, [X * (1 - p / 100), X * p / 100, X / (1 - p / 100)], 0, " Rs", r)
    return ("Rate analysis", f"The cost of materials and labour for an item is Rs {X:,}. If {p}% is added for overheads and contractor's profit, the rate is:",
            c, d, f"Rate = {X:,} × (1 + {p}/100) = Rs {f(V, 0)}.")


# ---------------------------------------------------------------- B8 Engineering Drawing
def b8_scale(r):
    n = r.choice([20, 50, 100, 200, 500])
    L = r.choice([3, 4.5, 6, 7.2, 9, 12, 15])
    mm = L * 1000 / n
    c, d = options(mm, [mm * 10, mm / 10, L * n / 1000], 1, " mm", r)
    return ("Scales", f"A wall {L} m long is to be drawn to a scale of 1:{n}. Its length on the drawing is:",
            c, d, f"Drawing length = {L} m × 1000 / {n} = {f(mm, 1)} mm.")


def b8_sheet(r):
    sheets = {"A0": "841 × 1189 mm", "A1": "594 × 841 mm", "A2": "420 × 594 mm", "A3": "297 × 420 mm", "A4": "210 × 297 mm"}
    k = r.choice(list(sheets))
    d = [v for kk, v in sheets.items() if kk != k]
    r.shuffle(d)
    return ("Drawing sheets", f"The trimmed size of an {k} drawing sheet is:", sheets[k], d[:3],
            f"ISO A-series: A0 = 841×1189 mm (1 m²); each next size halves the area. {k} = {sheets[k]}.")


def b8_area_scale(r):
    n = r.choice([50, 100, 200, 500])
    a = r.choice([4, 6, 8, 12.5, 20, 25])
    A = a * (n / 100) ** 2
    c, d = options(A, [a * n / 100, a * (n / 100) ** 2 * 100, a * (n / 100) ** 2 / 10], 2, " m²", r)
    return ("Scales", f"On a plan drawn to 1:{n}, a room measures {a} cm² in area. Its actual floor area is:",
            c, d, f"1 cm = {n / 100:g} m, so 1 cm² = {(n / 100) ** 2:g} m²; area = {a} × {(n / 100) ** 2:g} = {f(A)} m². Areas scale with the square of the scale.")


# ---------------------------------------------------------------- B9 Engineering Economics
def b9_fv(r):
    P = r.choice(range(1, 20)) * 10000
    i = r.choice([0.05, 0.06, 0.08, 0.1, 0.12])
    n = r.choice([2, 3, 4, 5])
    F = P * (1 + i) ** n
    c, d = options(F, [P * (1 + i * n), P * (1 + i) ** (n - 1), P / (1 + i) ** n], 0, " Rs", r)
    return ("Time value of money", f"Rs {P:,} is invested at {i * 100:g}% interest compounded annually. Its value after {n} years is:",
            c, d, f"F = P(1 + i)ⁿ = {P:,} × {1 + i:g}^{n} = Rs {f(F, 0)}. Simple interest would give {f(P * (1 + i * n), 0)}.")


def b9_pv(r):
    F = r.choice(range(1, 20)) * 10000
    i = r.choice([0.05, 0.08, 0.1, 0.12])
    n = r.choice([2, 3, 4, 5])
    P = F / (1 + i) ** n
    c, d = options(P, [F * (1 + i) ** n, F * (1 - i * n), F / (1 + i * n)], 0, " Rs", r)
    return ("Time value of money", f"The present worth of Rs {F:,} receivable after {n} years at {i * 100:g}% per annum (compound) is:",
            c, d, f"P = F/(1 + i)ⁿ = {F:,}/{1 + i:g}^{n} = Rs {f(P, 0)}.")


def b9_payback(r):
    C = r.choice(range(2, 30)) * 100000
    A = r.choice([0.5, 0.8, 1, 1.25, 1.5, 2, 2.5]) * 100000
    pb = C / A
    c, d = options(pb, [A / C * 10, C / A / 2, C / A + 1], 2, " years", r)
    return ("Project evaluation", f"A project costs Rs {C:,} and gives a uniform net annual cash inflow of Rs {A:,.0f}. Its simple payback period is:",
            c, d, f"Payback = initial cost / annual net inflow = {C:,}/{A:,.0f} = {f(pb)} years. It ignores the time value of money.")


def b9_bcr(r):
    pvb = r.choice(range(50, 300)) * 100000
    pvc = r.choice(range(40, 260)) * 100000
    bcr = pvb / pvc
    c, d = options(bcr, [pvc / pvb, (pvb - pvc) / pvc, (pvb - pvc) / pvb], 2, "", r)
    verdict = "acceptable (BCR > 1)" if bcr > 1 else "not acceptable (BCR < 1)" if bcr < 1 else "marginal"
    return ("Project evaluation", f"The present worth of benefits of a road project is Rs {pvb / 1e5:g} lakh and that of costs is Rs {pvc / 1e5:g} lakh. The benefit–cost ratio is:",
            c, d, f"BCR = PW benefits / PW costs = {pvb / 1e5:g}/{pvc / 1e5:g} = {f(bcr)}, so the project is {verdict}.")


def b9_npv(r):
    C = r.choice(range(2, 20)) * 100000
    A = r.choice(range(5, 60)) * 10000
    i = r.choice([0.08, 0.1, 0.12])
    n = r.choice([3, 4, 5])
    af = (1 - (1 + i) ** -n) / i
    npv = -C + A * af
    if npv <= 0:
        A = int(C / af * 1.2 / 10000 + 1) * 10000
        npv = -C + A * af
    c, d = options(npv, [A * n - C, A * af, -C + A * n / (1 + i) ** n], 0, " Rs", r)
    return ("Project evaluation", f"A project needs an investment of Rs {C:,} now and returns Rs {A:,} at the end of each year for {n} years. At {i * 100:g}% discount rate (P/A factor = {af:.4f}), the NPV is:",
            c, d, f"NPV = −{C:,} + {A:,} × {af:.4f} = Rs {f(npv, 0)}. A positive NPV means the project is acceptable.")


def b9_effective(r):
    nom = r.choice([0.06, 0.08, 0.1, 0.12, 0.15])
    m, name = r.choice([(2, "semi-annually"), (4, "quarterly"), (12, "monthly")])
    eff = ((1 + nom / m) ** m - 1) * 100
    c, d = options(eff, [nom * 100, nom * 100 * m / (m - 1) if m > 1 else None, nom * 100 + m * 0.1], 2, "%", r)
    return ("Interest", f"A nominal interest rate of {nom * 100:g}% per year is compounded {name}. The effective annual rate is:",
            c, d, f"i_eff = (1 + r/m)^m − 1 = (1 + {nom:g}/{m})^{m} − 1 = {f(eff)}%.")


TEMPLATES = {
    "B1": [b1_ss_udl, b1_ss_point, b1_cantilever, b1_reaction, b1_rect_I, b1_section_modulus, b1_shape_factor, b1_elongation, b1_stress, b1_euler, b1_shear_rect, b1_dsi],
    "B2": [b2_rl, b2_rise_fall, b2_wcb_qb, b2_back_bearing, b2_true_bearing, b2_tacheometry, b2_curve, b2_scale, b2_contour, b2_wrong_chain, b2_curv_ref, b2_lat_dep, b2_closing_error, b2_interior, b2_area_offsets],
    "B3": [b3_fineness, b3_mortar, b3_brick_count],
    "B4": [b4_nominal_mix, b4_target_mean, b4_flexural, b4_ec, b4_water, b4_cube],
    "B5": [b5_void_porosity, b5_se_wg, b5_dry_unit, b5_limits, b5_cu, b5_ka, b5_darcy, b5_shear, b5_dr],
    "B6": [b6_pert, b6_float, b6_cpm, b6_crash],
    "B7": [b7_trench, b7_prismoidal, b7_steel, b7_plaster, b7_sl_dep, b7_db_dep, b7_overhead],
    "B8": [b8_scale, b8_sheet, b8_area_scale],
    "B9": [b9_fv, b9_pv, b9_payback, b9_bcr, b9_npv, b9_effective],
}


def main():
    per = int(sys.argv[sys.argv.index("--per-template") + 1]) if "--per-template" in sys.argv else 25
    rng = random.Random(SEED)
    for unit, temps in TEMPLATES.items():
        qs, seen = [], set()
        for t in temps:
            made, tries = 0, 0
            while made < per and tries < per * 12:
                tries += 1
                topic, q, c, d, e = t(rng)
                if q in seen or len(d) < 3 or len({c, *d}) < 4:
                    continue
                seen.add(q)
                qid = f"{unit}-G-{t.__name__.split('_', 1)[1].upper()}-{made + 1:03d}"
                qs.append(make_q(qid, unit, q, c, d[:3], e, rng=rng, topic=topic, source=SRC))
                made += 1
        dump_json(CONTENT / "generated" / f"{unit}.json", {"generator": "generators/technical.py", "seed": SEED, "questions": qs})
        print(f"{unit}: {len(qs)} questions from {len(temps)} templates")


if __name__ == "__main__":
    main()
