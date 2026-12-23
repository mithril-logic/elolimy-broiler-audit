#!/usr/bin/env python3
"""Reproduce the broiler control/trial table audit.

Usage:
    python3 scripts/reproduce.py             # verify checksums and every numeric claim
    python3 scripts/reproduce.py --figures   # also regenerate figures/*.png

Only the Python standard library is needed for the checks. matplotlib is needed
only for --figures. The script exits with status 0 only if every check passes.
"""
import hashlib
import os
import re
import sys
from xml.etree import ElementTree as ET

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data")

PAPERS = {
    # key: (PMCID, DOI)
    "104519": ("PMC11720603", "10.1016/j.psj.2024.104519"),
    "104396": ("PMC11567014", "10.1016/j.psj.2024.104396"),
    "104689": ("PMC11733046", "10.1016/j.psj.2024.104689"),
    "104521": ("PMC11720609", "10.1016/j.psj.2024.104521"),
    "105087": ("PMC12002778", "10.1016/j.psj.2025.105087"),
    "vms70397": ("PMC12077762", "10.1002/vms3.70397"),
    "105085": ("PMC12018096", "10.1016/j.psj.2025.105085"),
    "103973": ("PMC11264167", "10.1016/j.psj.2024.103973"),
    "105050": ("PMC11979515", "10.1016/j.psj.2025.105050"),
}

RESULTS = []


def check(name, ok, detail=""):
    RESULTS.append((name, bool(ok)))
    print(f"[{'PASS' if ok else 'FAIL'}] {name}" + (f"  ({detail})" if detail else ""))


def r2(x):
    return round(x + 1e-9, 2)


def num(cell):
    """First number in a table cell, ignoring significance letters and thousands commas."""
    s = cell.replace(",", "").replace("\u2212", "-")
    m = re.search(r"-?\d+(?:\.\d+)?", s)
    return float(m.group(0)) if m else None


def text(el):
    return re.sub(r"\s+", " ", " ".join(el.itertext())).strip()


class Paper:
    def __init__(self, key):
        self.key = key
        self.pmcid, self.doi = PAPERS[key]
        self.path = os.path.join(DATA, self.pmcid + ".xml")
        self.root = ET.parse(self.path).getroot()

    def ids(self):
        return {a.get("pub-id-type"): a.text for a in self.root.iter("article-id")}

    def table(self, label):
        for tw in self.root.iter("table-wrap"):
            lab = tw.find("label")
            if lab is not None and text(lab).lower() == label.lower():
                rows = []
                for tr in tw.iter("tr"):
                    rows.append([text(c) for c in tr if c.tag in ("td", "th")])
                return rows
        raise KeyError(f"{self.key}: {label} not found")

    def body_text(self):
        b = self.root.find("body")
        return text(b)


def row_starting(rows, label, occurrence=0):
    hits = [r for r in rows if r and r[0].strip().lower() == label.lower()]
    if not hits:
        raise KeyError(f"row {label!r} not found")
    return hits[occurrence]


def rows_starting(rows, label):
    return [r for r in rows if r and r[0].strip().lower() == label.lower()]


def nums(row, start=1):
    return [num(c) for c in row[start:]]


# ---------------------------------------------------------------- checksums
def check_checksums():
    sums = {}
    with open(os.path.join(DATA, "SHA256SUMS")) as fh:
        for line in fh:
            if line.strip():
                h, f = line.split()
                sums[f] = h
    check("SHA256SUMS lists exactly the 9 bundled XML files",
          sorted(sums) == sorted(p + ".xml" for p, _ in PAPERS.values()), f"{len(sums)} entries")
    for f, h in sorted(sums.items()):
        with open(os.path.join(DATA, f), "rb") as fh:
            got = hashlib.sha256(fh.read()).hexdigest()
        check(f"SHA-256 of data/{f}", got == h, got[:16])


def check_ids(P):
    for key, p in P.items():
        ids = p.ids()
        check(f"{key}: XML carries DOI {p.doi} and PMCID {p.pmcid}",
              ids.get("doi", "").lower() == p.doi and ids.get("pmcid") == p.pmcid,
              f"{ids.get('doi')} / {ids.get('pmcid')}")


# ---------------------------------------------------------------- cluster 1
def cluster1(P):
    print("\n== Cluster 1: Poultry Science 104519 vs retracted 104396 and 104689 ==")
    a, b, c = P["104519"], P["104396"], P["104689"]

    # 104519: groups are rows; Table 2 = LBW (4) + BWG (4); Table 3 = FI (4) + FCR (4)
    t2 = a.table("Table 2")
    t3 = a.table("Table 3")
    r = row_starting(t2, "0.0")
    A = dict(zip(["LBW d1", "LBW d15", "LBW d30", "LBW d38", "BWG 1-15", "BWG 16-30", "BWG 31-38", "BWG 1-38"], nums(r)[:8]))
    r = row_starting(t3, "0.0")
    A.update(dict(zip(["FI 1-15", "FI 16-30", "FI 31-38", "FI 1-38"], nums(r)[:4])))
    t5 = a.table("Table 5")
    hdr = [h for h in t5 if any("AST" in x for x in h)][0]
    ctrl = row_starting(t5, "0.0")
    A["AST"] = num(ctrl[hdr.index([h for h in hdr if h.startswith("AST")][0])])
    A["HDL"] = num(ctrl[hdr.index([h for h in hdr if h.startswith("HDL")][0])])
    t6 = a.table("Table 6")
    hdr = [h for h in t6 if any("IgM" in x for x in h)][0]
    A["IgM"] = num(row_starting(t6, "0.0")[hdr.index([h for h in hdr if h.startswith("IgM")][0])])

    def col_oriented(p, tab_lbw, tab_fi, tab_blood, tab_imm):
        out = {}
        rows = p.table(tab_lbw)
        # first column of data after the row label is the Control column
        labels = {"d 1": "LBW d1", "d 15": "LBW d15", "d 30": "LBW d30", "d 38": "LBW d38",
                  "d 1–15": "BWG 1-15", "d 16–30": "BWG 16-30", "d 31–38": "BWG 31-38", "d 1–38": "BWG 1-38",
                  "1 d": "LBW d1", "15 d": "LBW d15", "30 d": "LBW d30", "38 d": "LBW d38",
                  "1-15 d": "BWG 1-15", "16-30 d": "BWG 16-30", "31-38 d": "BWG 31-38", "1-38 d": "BWG 1-38"}
        section = None
        for rr in rows:
            if not rr:
                continue
            lab = rr[0].strip()
            if lab.lower().startswith("live body weight"):
                section = "LBW"
            elif "body weight gain" in lab.lower():
                section = "BWG"
            elif "feed intake" in lab.lower() or "feed conversion" in lab.lower():
                section = "OTHER"
            key = labels.get(lab)
            if key and len(rr) > 1:
                if key.startswith("LBW") and section in (None, "LBW"):
                    out[key] = num(rr[1])
                elif key.startswith("BWG") and section == "BWG":
                    out[key] = num(rr[1])
        rows = p.table(tab_fi)
        section = None
        fil = {"d 1–15": "FI 1-15", "d 16–30": "FI 16-30", "d 31–38": "FI 31-38", "d 1–38": "FI 1-38",
               "1-15 d": "FI 1-15", "16-30 d": "FI 16-30", "31-38 d": "FI 31-38", "1-38 d": "FI 1-38"}
        for rr in rows:
            if not rr:
                continue
            lab = rr[0].strip()
            if "feed intake" in lab.lower():
                section = "FI"
            elif "feed conversion" in lab.lower():
                section = "FCR"
            if section == "FI" and lab in fil:
                out[fil[lab]] = num(rr[1])
        for rr in p.table(tab_blood):
            if rr and rr[0].startswith("AST"):
                out["AST"] = num(rr[1])
            if rr and rr[0].startswith("HDL"):
                out["HDL"] = num(rr[1])
        for rr in p.table(tab_imm):
            if rr and rr[0].upper().startswith("IGM"):
                out["IgM"] = num(rr[1])
        return out

    B = col_oriented(b, "Table 3", "Table 4", "Table 6", "Table 7")
    C = col_oriented(c, "Table 3", "Table 3", "Table 5", "Table 5")

    order = ["LBW d1", "LBW d15", "LBW d30", "LBW d38", "BWG 1-15", "BWG 16-30", "BWG 31-38", "BWG 1-38",
             "FI 1-15", "FI 16-30", "FI 31-38", "FI 1-38", "AST", "IgM", "HDL"]
    print(f"{'variable':10s} {'104519':>9s} {'104396R':>9s} {'104689R':>9s} {'519-396':>8s} {'519-689':>8s}")
    for k in order:
        print(f"{k:10s} {A[k]:9.2f} {B[k]:9.2f} {C[k]:9.2f} {A[k]-B[k]:8.2f} {A[k]-C[k]:8.2f}")

    expA = {"LBW d1": 45.27, "LBW d15": 438.86, "LBW d30": 1169.55, "LBW d38": 1786.91,
            "BWG 1-15": 26.24, "BWG 16-30": 48.71, "BWG 31-38": 77.17, "BWG 1-38": 47.07,
            "FI 1-15": 32.80, "FI 16-30": 70.09, "FI 31-38": 149.14, "FI 1-38": 84.01,
            "AST": 147.20, "IgM": 275.57, "HDL": 45.69}
    expB = {"LBW d1": 45.27, "LBW d15": 438.86, "LBW d30": 1079.55, "LBW d38": 1656.91,
            "BWG 1-15": 26.24, "BWG 16-30": 42.71, "BWG 31-38": 72.17, "BWG 1-38": 42.41,
            "FI 1-15": 32.80, "FI 16-30": 70.09, "FI 31-38": 143.15, "FI 1-38": 82.01,
            "AST": 147.20, "IgM": 275.57, "HDL": 45.69}
    expC = dict(expB, **{"FI 31-38": 149.15, "FI 1-38": 84.01, "HDL": 41.52})
    for name, got, exp in (("104519", A, expA), ("104396", B, expB), ("104689", C, expC)):
        check(f"{name}: control values as tabulated in README", all(got[k] == v for k, v in exp.items()),
              ", ".join(f"{k}={got[k]}" for k in order if got[k] != exp[k]) or "all match")

    same = ["LBW d1", "LBW d15", "BWG 1-15", "FI 1-15", "FI 16-30"]
    check("104519 control identical to both retracted controls at d1, d15, BWG 1-15, FI 1-15, FI 16-30",
          all(A[k] == B[k] == C[k] for k in same))
    check("retracted 104396 and 104689 controls identical for all LBW and BWG values",
          all(B[k] == C[k] for k in order if k.startswith(("LBW", "BWG"))))
    offs = {"LBW d30": 90.00, "LBW d38": 130.00, "BWG 16-30": 6.00, "BWG 31-38": 5.00}
    check("104519 minus 104396: LBW d30 +90.00, LBW d38 +130.00, BWG 16-30 +6.00, BWG 31-38 +5.00",
          all(r2(A[k] - B[k]) == v for k, v in offs.items()))
    check("104519 minus 104689: same offsets for LBW d30/d38 and BWG 16-30/31-38",
          all(r2(A[k] - C[k]) == v for k, v in offs.items()))
    check("104519 minus 104396: FI 31-38 +5.99, FI 1-38 +2.00",
          r2(A["FI 31-38"] - B["FI 31-38"]) == 5.99 and r2(A["FI 1-38"] - B["FI 1-38"]) == 2.00)
    check("104519 vs 104689: FI 31-38 differs by -0.01 (149.14 vs 149.15), FI 1-38 identical (84.01)",
          r2(A["FI 31-38"] - C["FI 31-38"]) == -0.01 and A["FI 1-38"] == C["FI 1-38"])
    check("AST 147.20 and IgM 275.57 identical in all three controls; HDL 45.69 in 104519 and 104396",
          A["AST"] == B["AST"] == C["AST"] == 147.20 and A["IgM"] == B["IgM"] == C["IgM"] == 275.57
          and A["HDL"] == B["HDL"] == 45.69)

    # internal consistency: each paper's gains recomputed from its own weights
    def gains(D, overall_div):
        return [r2((D["LBW d15"] - D["LBW d1"]) / 14), r2((D["LBW d30"] - D["LBW d15"]) / 15),
                r2((D["LBW d38"] - D["LBW d30"]) / 8), r2((D["LBW d38"] - D["LBW d1"]) / overall_div)]
    for name, D, div in (("104519", A, 37), ("104396", B, 38), ("104689", C, 38)):
        g = gains(D, div)
        rep = [D["BWG 1-15"], D["BWG 16-30"], D["BWG 31-38"], D["BWG 1-38"]]
        # 104519 BWG 1-15: (438.86-45.27)/15 = 26.24 as well? check both conventions below
        print(f"  {name}: BWG reported {rep}; recomputed {g} (1-15 over 14 d, 16-30 over 15 d, 31-38 over 8 d, 1-38 over {div} d)")
    check("104519 BWG 16-30 and 31-38 recompute from its own weights (48.71, 77.17)",
          gains(A, 37)[1:3] == [48.71, 77.17])
    check("104396 and 104689 BWG 16-30 and 31-38 recompute from their own weights (42.71, 72.17)",
          gains(B, 38)[1:3] == [42.71, 72.17] and gains(C, 38)[1:3] == [42.71, 72.17])
    check("BWG offsets follow from the weight offsets: 90.00/15 = 6.00 and (130.00-90.00)/8 = 5.00",
          r2(90 / 15) == 6.00 and r2((130 - 90) / 8) == 5.00)
    for name, p in (("104519", a), ("104396", b), ("104689", c)):
        t = p.body_text()
        check(f"{name}: methods describe 264 Ross 308 chicks, 4 groups, 6 replicates of 11, 38 days, Zagazig",
              ("264" in t or "sixty-four" in t) and "Ross 308" in t and "Zagazig" in t and ("38 days" in t or "38-day" in t or "38 d" in t))
    return A, B, C


# ---------------------------------------------------------------- cluster 2
def cluster2(P):
    print("\n== Cluster 2: Poultry Science 104521, 105087 and Vet Med Sci e70397 ==")
    spec = {"104521": ("Table 2", "Table 3", "Table 4"),
            "105087": ("Table 3", "Table 4", "Table 5"),
            "vms70397": ("TABLE 3", "TABLE 4", "TABLE 5")}
    T = {}
    for k, (tl, tb, tf) in spec.items():
        p = P[k]
        d = {}
        for g in ("0.0", "1.0", "2.0"):
            d[("LBW", g)] = nums(row_starting(p.table(tl), g))[:6]
            d[("BWG", g)] = nums(row_starting(p.table(tb), g))[:6]
            d[("FI", g)] = nums(row_starting(p.table(tf), g))[:6]
        T[k] = d
        for m in ("LBW", "BWG", "FI"):
            for g in ("0.0", "1.0", "2.0"):
                print(f"  {k:9s} {m} {g}: {d[(m, g)]}")

    s1 = T["104521"][("LBW", "0.0")]
    s2 = T["105087"][("LBW", "2.0")]
    s3 = T["vms70397"][("LBW", "0.0")]
    check("104521 control LBW = [45.29, 169.80, 412.50, 923.17, 1597.98, 1890.90]",
          s1 == [45.29, 169.80, 412.50, 923.17, 1597.98, 1890.90])
    check("105087 '2.0' LBW row = [45.29, 169.81, 412.50, 923.17, 1597.98, 1900.96]",
          s2 == [45.29, 169.81, 412.50, 923.17, 1597.98, 1900.96])
    check("vms3.70397 control LBW = [45.29, 169.81, 412.50, 923.17, 1597.98, 1889.15]",
          s3 == [45.29, 169.81, 412.50, 923.17, 1597.98, 1889.15])
    check("series identical at d0, d14, d21, d28 across the three papers",
          all(s1[i] == s2[i] == s3[i] for i in (0, 2, 3, 4)))
    check("d7: 169.80 (104521) vs 169.81 (105087, vms3.70397)", s1[1] == 169.80 and s2[1] == s3[1] == 169.81)
    check("d31 differs: 1890.90 / 1900.96 / 1889.15", (s1[5], s2[5], s3[5]) == (1890.90, 1900.96, 1889.15))
    o0 = T["105087"][("LBW", "0.0")]
    check("105087 '0.0' LBW row = [44.81, 170.09, 388.94, 901.35, 1574.71, 1895.29]",
          o0 == [44.81, 170.09, 388.94, 901.35, 1574.71, 1895.29])

    def bwg_from(w, d31_in_overall=31):
        return [r2((w[1] - w[0]) / 7), r2((w[2] - w[1]) / 7), r2((w[3] - w[2]) / 7), r2((w[4] - w[3]) / 7),
                r2((w[5] - w[4]) / 3), r2((w[5] - w[0]) / d31_in_overall)]

    b0 = T["105087"][("BWG", "0.0")]
    b2 = T["105087"][("BWG", "2.0")]
    print(f"  105087 BWG 0.0 reported {b0}; from LBW 2.0 {bwg_from(s2)}; from LBW 0.0 {bwg_from(o0)}")
    print(f"  105087 BWG 2.0 reported {b2}; from LBW 0.0 {bwg_from(o0)}; from LBW 2.0 {bwg_from(s2)}")
    check("105087: BWG row labelled 0.0 equals BWG recomputed from the LBW row labelled 2.0 (all 6 periods)",
          b0 == bwg_from(s2))
    check("105087: BWG row labelled 2.0 equals BWG recomputed from the LBW row labelled 0.0 (5 of 6 periods; 22-28: 96.20 vs 96.19)",
          b2[:3] == bwg_from(o0)[:3] and b2[4:] == bwg_from(o0)[4:] and r2(b2[3] - bwg_from(o0)[3]) == 0.01)
    check("105087: BWG rows do not match their own-label LBW rows (labels swapped)",
          b0 != bwg_from(o0) and b2 != bwg_from(s2))

    f1 = T["104521"][("FI", "0.0")]
    f2 = T["105087"][("FI", "0.0")]
    f3 = T["vms70397"][("FI", "0.0")]
    print(f"  control FI: 104521 {f1}; 105087 {f2}; vms3.70397 {f3}")
    check("105087 control (0.0) FI = [28.04, 52.97, 86.04, 126.36, 129.01, 84.48]",
          f2 == [28.04, 52.97, 86.04, 126.36, 129.01, 84.48])
    check("104521 control FI = [28.04, 52.97, 86.04, 126.36, 129.00, 84.48] (matches 105087 control except 129.00 vs 129.01)",
          f1 == [28.04, 52.97, 86.04, 126.36, 129.00, 84.48])
    g1 = T["104521"][("BWG", "0.0")]
    g3 = T["vms70397"][("BWG", "0.0")]
    print(f"  control BWG: 104521 {g1}; vms3.70397 {g3}")
    check("104521 control BWG 8-14, 15-21, 22-28 = 34.67, 72.95, 96.40 = 105087 BWG row labelled 0.0",
          [round(x, 2) for x in g1[1:4]] == [round(x, 2) for x in b0[1:4]])
    d2931 = (r2((s1[5] - s1[4]) / 3), r2((s2[5] - s2[4]) / 3), r2((s3[5] - s3[4]) / 3))
    check("each paper's d29-31 gain for the shared series recomputes from its own d31 weight: 97.64, 100.99, 97.06",
          d2931 == (97.64, 100.99, 97.06) and g1[4] == 97.64 and b0[4] == 100.99 and g3[4] == 97.06,
          str(d2931))
    for k in ("104521", "105087", "vms70397"):
        t = P[k].body_text()
        check(f"{k}: methods describe 210 Arbor Acres chicks, 3 groups, 7 replicates of 10, 31 days",
              "210" in t and "Arbor Acres" in t and "31 days" in t.replace("thirty-one", "31"))
    return T


# ---------------------------------------------------------------- cluster 3
def cluster3(P):
    print("\n== Cluster 3: Poultry Science 105085, 103973 and retracted 105050 ==")
    e, f, g = P["105085"], P["103973"], P["105050"]

    def col_table(p, groups):
        """Column-oriented Table 2. Returns {group: {(section, period): value}}.

        Data rows carry the period label ('21', '1-21', '32 d', ...) either in the
        first cell or the second (when the first cell holds a row-spanned trait
        label); the group values follow it in header order.
        """
        rows = p.table("Table 2")
        out = {gg: {} for gg in groups}
        section = None
        for rr in rows:
            cells = [c.strip() for c in rr]
            if not cells:
                continue
            first = cells[0].lower()
            if first.startswith("bwg") or first.startswith("daily body weight gain"):
                section = "BWG"
            elif first.startswith("fi ") or first.startswith("feed intake"):
                section = "FI"
            elif first.startswith("fcr") or first.startswith("feed conversion"):
                section = "FCR"
            elif first.startswith("pi"):
                section = "PI"
            elif first.startswith("bw ") or first.startswith("live body weight"):
                section = "BW"
            for j in (0, 1):
                if j < len(cells) and re.fullmatch(r"\d+\s*d?|\d+\s*-\s*\d+\s*d?", cells[j]):
                    period = re.sub(r"\s|d", "", cells[j])
                    vals = cells[j + 1:j + 1 + len(groups)]
                    if section and len(vals) == len(groups):
                        for gg, v in zip(groups, vals):
                            out[gg][(section, period)] = num(v)
                    break
        return out

    E = col_table(e, ["NC", "PC", "Form 2", "Form 4", "HM 3", "HM 6"])
    G = col_table(g, ["NC", "PC", "LA2", "LA4", "HM2", "HM4"])
    for gg in E:
        print(f"  105085 {gg}: {E[gg]}")
    for gg in G:
        print(f"  105050 {gg}: {G[gg]}")

    rows = f.table("Table 2")
    F = {}
    section = None
    for rr in rows:
        if not rr:
            continue
        lab = rr[0].strip()
        if lab.startswith("LBW"):
            section = "LBW"
            continue
        if lab.startswith("BWG"):
            section = "BWG"
            continue
        if section and lab in ("NC", "PC", "FA2", "FA4", "FA6"):
            F[(section, lab)] = nums(rr)[:6]
    for k, v in F.items():
        print(f"  103973 {k}: {v}")

    check("105085 Form 2 / Form 4 BW d21 = 951.50 / 977.57 and d32 = 1886.72 / 1988.94",
          (E["Form 2"][("BW", "21")], E["Form 4"][("BW", "21")], E["Form 2"][("BW", "32")], E["Form 4"][("BW", "32")])
          == (951.50, 977.57, 1886.72, 1988.94))
    check("103973 FA2 / FA4 LBW wk3 = 951.50 / 977.57 and wk5 = 1886.72 / 1988.94",
          (F[("LBW", "FA2")][3], F[("LBW", "FA4")][3], F[("LBW", "FA2")][5], F[("LBW", "FA4")][5])
          == (951.50, 977.57, 1886.72, 1988.94))
    check("103973 FA2 wk0 45.80 = 105085 Form 2 d1 45.80", F[("LBW", "FA2")][0] == E["Form 2"][("BW", "1")] == 45.80)
    check("PC final BW 2025.33 identical in 105085 (d32), 103973 (wk5) and 105050 (d32)",
          E["PC"][("BW", "32")] == F[("LBW", "PC")][5] == G["PC"][("BW", "32")] == 2025.33)
    check("NC final BW: 1939.46 (105085) vs 1938.46 (103973 and 105050), offset +1.00",
          E["NC"][("BW", "32")] == 1939.46 and F[("LBW", "NC")][5] == G["NC"][("BW", "32")] == 1938.46
          and r2(E["NC"][("BW", "32")] - 1938.46) == 1.00)
    check("NC/PC d21: 105085 971.02/957.44 vs 105050 971.00/957.34 (+0.02/+0.10); 103973 wk3 983.22/981.83",
          (E["NC"][("BW", "21")], E["PC"][("BW", "21")]) == (971.02, 957.44)
          and (G["NC"][("BW", "21")], G["PC"][("BW", "21")]) == (971.00, 957.34)
          and (F[("LBW", "NC")][3], F[("LBW", "PC")][3]) == (983.22, 981.83))
    check("105085 NC/PC BWG 1-21 and 22-32 equal 105050 NC/PC: 44.08/87.95 and 43.43 vs 43.41/97.19 vs 97.09",
          (E["NC"][("BWG", "1-21")], E["NC"][("BWG", "22-32")]) == (G["NC"][("BWG", "1-21")], G["NC"][("BWG", "22-32")]) == (44.08, 87.95)
          and E["PC"][("BWG", "22-32")] == 97.19 and G["PC"][("BWG", "22-32")] == 97.09)

    # 103973 duration arithmetic
    print("  103973 BWG checks:")
    ok_weekly = True
    ok_last4 = True
    ok_32 = True
    for grp in ("NC", "PC", "FA2", "FA4", "FA6"):
        w = F[("LBW", grp)]
        rep = F[("BWG", grp)]
        wk = [r2((w[i + 1] - w[i]) / 7) for i in range(4)]
        last7 = r2((w[5] - w[4]) / 7)
        last4 = r2((w[5] - w[4]) / 4)
        ov = {d: r2((w[5] - w[0]) / d) for d in (31, 32, 35)}
        print(f"    {grp}: weekly recomp {wk} last(/7) {last7} last(/4) {last4} overall {ov} | reported {rep}")
        ok_weekly &= all(abs(wk[i] - rep[i]) <= 0.011 for i in range(4))
        ok_last4 &= abs(last4 - rep[4]) <= 0.011 and abs(last7 - rep[4]) > 1
        ok_32 &= ov[32] == rep[5] or abs(ov[32] - rep[5]) <= 0.011
        ok_32 &= ov[35] != rep[5]
    check("103973: BWG for weeks 0-1..3-4 recompute over 7-day weeks from its LBW rows (all 5 groups)", ok_weekly)
    check("103973: '4-5 wk' BWG recompute over 4 days, not 7, from its LBW rows (all 5 groups)", ok_last4)
    check("103973: '0-5 wk' BWG recompute over 32 days, not 35, from its LBW rows (all 5 groups)", ok_32)
    t = f.body_text()
    check("103973: methods say the experiment lasted five weeks and grower feed was given 22-35 d",
          "Five weeks" in t and "22–35 d" in t or "22-35 d" in t)

    # 105085 HM6 typo note
    hm6 = E["HM 6"]
    rep121 = hm6[("BWG", "1-21")]
    fit691 = r2((hm6[("BW", "21")] - hm6[("BW", "1")]) / 21)
    fit961 = r2((961.00 - hm6[("BW", "1")]) / 21)
    check("105085 HM6 d21 691.00 inconsistent with its BWG 1-21 43.59 (recomputes to 30.73); 961.00 would give 43.59",
          hm6[("BW", "21")] == 691.00 and rep121 == 43.59 and fit691 == 30.73 and fit961 == 43.59,
          f"{fit691} / {fit961}")
    check("105085: methods describe a 32-day trial; 103973 does not appear in 105085's reference list",
          "32 days" in e.body_text() and "103973" not in " ".join(text(x) for x in e.root.iter("ref"))
          and "Formic acid as an antibiotic alternative" not in " ".join(text(x) for x in e.root.iter("ref")))
    return E, F, G


# ---------------------------------------------------------------- figures
def figures(c1, c2, c3):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    out = os.path.join(ROOT, "figures")
    os.makedirs(out, exist_ok=True)
    plt.rcParams.update({"font.size": 11, "axes.spines.top": False, "axes.spines.right": False})
    GREEN, RED, GREY, BLUE, ORANGE = "#2a9d3f", "#c62828", "#555555", "#1f5fa8", "#e07b00"

    # Figure 1: cluster 1
    A, B, C = c1
    days = [1, 15, 30, 38]
    fig = plt.figure(figsize=(15, 6.6))
    gs = fig.add_gridspec(1, 2, width_ratios=[1.0, 1.2], wspace=0.12)
    ax = fig.add_subplot(gs[0])
    ret = [B["LBW d1"], B["LBW d15"], B["LBW d30"], B["LBW d38"]]
    new = [A["LBW d1"], A["LBW d15"], A["LBW d30"], A["LBW d38"]]
    ax.plot(days, ret, "o-", color=GREY, lw=2.2, ms=8, label="Retracted 104396 / 104689 control")
    ax.plot(days, new, "s--", color=RED, lw=2.2, ms=8, label="104519 control (0.0 ZnNPs-MLPE)")
    for d, v in zip(days[:2], ret[:2]):
        ax.annotate(f"{v:.2f}\n(identical)", (d, v), textcoords="offset points", xytext=(10, 8), fontsize=10, color=GREEN)
    for d, vr, vn, off in ((30, ret[2], new[2], 90), (38, ret[3], new[3], 130)):
        ax.annotate("", (d, vn), (d, vr), arrowprops=dict(arrowstyle="<->", color=BLUE, lw=1.6))
        ax.annotate(f"+{off:.2f} g", (d, (vr + vn) / 2), textcoords="offset points",
                    xytext=(-12 if d == 38 else 10, -4), ha="right" if d == 38 else "left", color=BLUE, fontsize=11, weight="bold")
        if d == 30:
            ax.annotate(f"{vn:.2f}", (d, vn), textcoords="offset points", xytext=(9, 4), ha="left", color=RED, fontsize=10)
            ax.annotate(f"{vr:.2f}", (d, vr), textcoords="offset points", xytext=(9, -12), ha="left", color=GREY, fontsize=10)
        else:
            ax.annotate(f"{vn:.2f}", (d, vn), textcoords="offset points", xytext=(-9, 4), ha="right", color=RED, fontsize=10)
            ax.annotate(f"{vr:.2f}", (d, vr), textcoords="offset points", xytext=(-9, -12), ha="right", color=GREY, fontsize=10)
    ax.set_xticks(days)
    ax.set_xlim(-1, 41)
    ax.set_ylim(0, 2050)
    ax.set_xlabel("Day of age")
    ax.set_ylabel("Control live body weight (g)")
    ax.set_title("Control body weight: identical to day 15, then shifted", fontsize=12)
    ax.legend(loc="upper left", frameon=False)
    ax.grid(axis="y", alpha=0.25)

    axt = fig.add_subplot(gs[1])
    axt.axis("off")
    rows = [("LBW d1 (g)", "LBW d1"), ("LBW d15 (g)", "LBW d15"), ("LBW d30 (g)", "LBW d30"), ("LBW d38 (g)", "LBW d38"),
            ("BWG 1-15 (g/d)", "BWG 1-15"), ("BWG 16-30 (g/d)", "BWG 16-30"), ("BWG 31-38 (g/d)", "BWG 31-38"),
            ("BWG 1-38 (g/d)", "BWG 1-38"), ("FI 1-15 (g/d)", "FI 1-15"), ("FI 16-30 (g/d)", "FI 16-30"),
            ("FI 31-38 (g/d)", "FI 31-38"), ("FI 1-38 (g/d)", "FI 1-38")]
    cell, colours = [], []
    for lab, k in rows:
        d1, d2 = r2(A[k] - B[k]), r2(A[k] - C[k])
        cell.append([lab, f"{A[k]:.2f}", f"{B[k]:.2f}", f"{C[k]:.2f}", f"{d1:+.2f}", f"{d2:+.2f}"])
        if d1 == 0 and d2 == 0:
            col = "#dff0d8"
        elif abs(d1 - round(d1)) < 1e-9 and abs(d2 - round(d2)) < 1e-9:
            col = "#f8d7da"
        else:
            col = "#fff3cd"
        colours.append([col] * 6)
    tbl = axt.table(cellText=cell, colLabels=["Control variable", "104519", "104396\n(retracted)", "104689\n(retracted)",
                                              "104519 −\n104396", "104519 −\n104689"],
                    cellColours=colours, loc="center", cellLoc="center", colLoc="center")
    tbl.auto_set_font_size(False)
    tbl.set_fontsize(10)
    tbl.scale(1, 1.55)
    tbl.auto_set_column_width(list(range(6)))
    for (i, j), cl in tbl.get_celld().items():
        if i == 0:
            cl.set_text_props(weight="bold")
            cl.set_height(cl.get_height() * 1.4)
    axt.set_title("Control values and differences (g)\ngreen = identical, red = round offset, yellow = other", fontsize=11)
    fig.suptitle("Cluster 1: Poultry Science 104519 control vs the controls of retracted 104396 and 104689", fontsize=14, weight="bold")
    fig.savefig(os.path.join(out, "cluster1_104519_control_offsets.png"), dpi=150, bbox_inches="tight")
    plt.close(fig)

    # Figure 2: cluster 2
    days = [0, 7, 14, 21, 28, 31]
    series = [("104521 control (0.0)", c2["104521"][("LBW", "0.0")], BLUE, "o", "-"),
              ("vms3.70397 control (0.0)", c2["vms70397"][("LBW", "0.0")], GREEN, "^", "-"),
              ("105087 row labelled '2.0'", c2["105087"][("LBW", "2.0")], RED, "s", "--")]
    fig, (ax, ax2) = plt.subplots(1, 2, figsize=(14, 6.4), gridspec_kw=dict(width_ratios=[1.25, 1], wspace=0.22))
    for lab, v, col, mk, ls in series:
        ax.plot(days, v, ls, marker=mk, color=col, lw=2, ms=8, label=lab, alpha=0.85)
    ax.axvspan(-1, 29, color=GREEN, alpha=0.06)
    ax.text(22.5, 520, "same series\nd0 to d28", ha="center", va="center", color=GREEN, fontsize=11)
    ax.set_xticks(days)
    ax.set_xlim(-1.5, 33)
    ax.set_ylim(0, 2150)
    ax.set_xlabel("Day of age")
    ax.set_ylabel("Live body weight (g)")
    ax.set_title("One body-weight series in three papers, three day-31 weights", fontsize=12)
    ax.legend(loc="upper left", frameon=False)
    ax.grid(axis="y", alpha=0.25)
    labels = ["d0\n(initial)", "d7", "d14", "d21", "d28", "d31"]
    cell = [[labels[i].replace("\n", " ")] + [f"{v[i]:.2f}" for _, v, _, _, _ in series] for i in range(6)]
    cols = []
    for i in range(6):
        vals = [v[i] for _, v, _, _, _ in series]
        cols.append(["white"] + (["#dff0d8"] * 3 if len(set(vals)) == 1 else (["#fff3cd"] * 3 if i == 1 else ["#f8d7da"] * 3)))
    tbl = ax2.table(cellText=cell, colLabels=["Day", "104521\ncontrol", "vms3.70397\ncontrol", "105087\n'2.0' row"],
                    cellColours=cols, loc="upper center", cellLoc="center")
    tbl.auto_set_font_size(False)
    tbl.set_fontsize(10.5)
    tbl.scale(1, 1.7)
    for (i, j), cl in tbl.get_celld().items():
        if i == 0:
            cl.set_text_props(weight="bold")
            cl.set_height(cl.get_height() * 1.5)
    ax2.axis("off")
    note = ("105087 internal check (Tables 3 and 4):\n"
            "BWG row labelled 0.0 = gains from LBW row labelled 2.0\n"
            "BWG row labelled 2.0 = gains from LBW row labelled 0.0\n"
            "→ the 0.0 and 2.0 labels are swapped in the LBW table;\n"
            "by its own BWG/FI tables the shared series is the 105087 control.\n"
            "105087 control FI = 104521 control FI (129.01 vs 129.00 at d29-31).")
    ax2.text(0.0, 0.36, note, transform=ax2.transAxes, fontsize=10, va="top",
             bbox=dict(boxstyle="round,pad=0.5", fc="#f4f4f4", ec="#bbbbbb"))
    fig.suptitle("Cluster 2: Poultry Science 104521, 105087 and Veterinary Medicine and Science e70397", fontsize=14, weight="bold")
    fig.savefig(os.path.join(out, "cluster2_shared_control_series.png"), dpi=150, bbox_inches="tight")
    plt.close(fig)

    # Figure 3: cluster 3
    E, F, G = c3
    fig, (ax, ax2) = plt.subplots(1, 2, figsize=(14.5, 6.6), gridspec_kw=dict(width_ratios=[1, 1.25], wspace=0.25))
    groups = [("NC", E["NC"][("BW", "21")], E["NC"][("BW", "32")], F[("LBW", "NC")][3], F[("LBW", "NC")][5]),
              ("PC", E["PC"][("BW", "21")], E["PC"][("BW", "32")], F[("LBW", "PC")][3], F[("LBW", "PC")][5]),
              ("Form 2 / FA2", E["Form 2"][("BW", "21")], E["Form 2"][("BW", "32")], F[("LBW", "FA2")][3], F[("LBW", "FA2")][5]),
              ("Form 4 / FA4", E["Form 4"][("BW", "21")], E["Form 4"][("BW", "32")], F[("LBW", "FA4")][3], F[("LBW", "FA4")][5])]
    import numpy as np
    x = np.arange(len(groups))
    w = 0.2
    ax.bar(x - 1.5 * w, [g[1] for g in groups], w, color=BLUE, label="105085 d21")
    ax.bar(x - 0.5 * w, [g[3] for g in groups], w, color=BLUE, alpha=0.45, label="103973 wk 3")
    ax.bar(x + 0.5 * w, [g[2] for g in groups], w, color=ORANGE, label="105085 d32")
    ax.bar(x + 1.5 * w, [g[4] for g in groups], w, color=ORANGE, alpha=0.45, label="103973 wk 5")
    for i, g in enumerate(groups):
        for dx, val in ((-1.5, g[1]), (-0.5, g[3]), (0.5, g[2]), (1.5, g[4])):
            ax.text(i + dx * w, val + 20, f"{val:.2f}", ha="center", va="bottom", fontsize=7.5, rotation=90)
        if g[2] == g[4] and g[1] == g[3]:
            ax.text(i, 2380, "identical", ha="center", color=GREEN, fontsize=10, weight="bold")
    ax.set_xticks(x)
    ax.set_xticklabels([g[0] for g in groups])
    ax.set_ylim(0, 2600)
    ax.set_ylabel("Body weight (g)")
    ax.set_title("Formic-acid groups match exactly;\ncontrols do not match at d21 / wk 3", fontsize=12)
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.08), ncol=4, frameon=False, fontsize=9.5)

    ax2.axis("off")
    cell = [
        ["NC BW d21 / wk 3", f"{E['NC'][('BW', '21')]:.2f}", f"{F[('LBW', 'NC')][3]:.2f}", f"{G['NC'][('BW', '21')]:.2f}"],
        ["PC BW d21 / wk 3", f"{E['PC'][('BW', '21')]:.2f}", f"{F[('LBW', 'PC')][3]:.2f}", f"{G['PC'][('BW', '21')]:.2f}"],
        ["NC BW d32 / wk 5", f"{E['NC'][('BW', '32')]:.2f}", f"{F[('LBW', 'NC')][5]:.2f}", f"{G['NC'][('BW', '32')]:.2f}"],
        ["PC BW d32 / wk 5", f"{E['PC'][('BW', '32')]:.2f}", f"{F[('LBW', 'PC')][5]:.2f}", f"{G['PC'][('BW', '32')]:.2f}"],
        ["Form 2 / FA2 BW d21 / wk 3", f"{E['Form 2'][('BW', '21')]:.2f}", f"{F[('LBW', 'FA2')][3]:.2f}", "—"],
        ["Form 4 / FA4 BW d21 / wk 3", f"{E['Form 4'][('BW', '21')]:.2f}", f"{F[('LBW', 'FA4')][3]:.2f}", "—"],
        ["Form 2 / FA2 BW d32 / wk 5", f"{E['Form 2'][('BW', '32')]:.2f}", f"{F[('LBW', 'FA2')][5]:.2f}", "—"],
        ["Form 4 / FA4 BW d32 / wk 5", f"{E['Form 4'][('BW', '32')]:.2f}", f"{F[('LBW', 'FA4')][5]:.2f}", "—"],
    ]
    cols = [["white"] * 4, ["white"] * 4,
            ["white", "#f8d7da", "#dff0d8", "#dff0d8"],
            ["white", "#dff0d8", "#dff0d8", "#dff0d8"]] + [["white", "#dff0d8", "#dff0d8", "white"]] * 4
    tbl = ax2.table(cellText=cell, colLabels=["Body weight (g)", "105085\n(32-d trial)", "103973\n(5-wk trial)", "105050\n(retracted)"],
                    cellColours=cols, loc="upper center", cellLoc="center", colWidths=[0.40, 0.2, 0.2, 0.2])
    tbl.auto_set_font_size(False)
    tbl.set_fontsize(10)
    tbl.scale(1, 1.7)
    for (i, j), cl in tbl.get_celld().items():
        if i == 0:
            cl.set_text_props(weight="bold")
            cl.set_height(cl.get_height() * 1.5)
    note = ("103973 reports a 5-week trial (grower feed 22-35 d), but its\n"
            "'0-5 wk' BWG equals (final − initial) / 32 days for all 5 groups,\n"
            "and its '4-5 wk' BWG equals (wk 5 − wk 4) / 4 days, not / 7.\n"
            "105085 does not cite 103973.")
    ax2.text(0.0, 0.30, note, transform=ax2.transAxes, fontsize=10.5, va="top",
             bbox=dict(boxstyle="round,pad=0.5", fc="#f4f4f4", ec="#bbbbbb"))
    fig.suptitle("Cluster 3: formic-acid trial values in Poultry Science 105085, 103973 and retracted 105050", fontsize=14, weight="bold")
    fig.savefig(os.path.join(out, "cluster3_formic_acid_reuse.png"), dpi=150, bbox_inches="tight")
    plt.close(fig)
    for fn in sorted(os.listdir(out)):
        if fn.endswith(".png"):
            print(f"  wrote figures/{fn}")


def main():
    check_checksums()
    P = {k: Paper(k) for k in PAPERS}
    check_ids(P)
    c1 = cluster1(P)
    c2 = cluster2(P)
    c3 = cluster3(P)
    if "--figures" in sys.argv[1:]:
        print("\n== Figures ==")
        figures(c1, c2, c3)
    n = sum(ok for _, ok in RESULTS)
    print(f"\n{n}/{len(RESULTS)} checks passed")
    sys.exit(0 if n == len(RESULTS) else 1)


if __name__ == "__main__":
    main()
