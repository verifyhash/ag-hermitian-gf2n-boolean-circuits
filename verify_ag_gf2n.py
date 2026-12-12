#!/usr/bin/env python3
"""
Standalone, zero-dependency algebraic verifier for the Algebraic-Geometry Binary-Field
Zero-NOT {AND, XOR} Boolean Circuit Suite (12 circuits: GF(2^16), GF(2^32), GF(2^64),
GF(2^128) AES-GCM GHASH & RFC 8452 POLYVAL, and GF(2^256)).

Verification strength:
  - Every AD=1 multiplier (gf216_mul, gf232_mul, gf264_mul, ghash_mul_std, ghash_mul_nist,
    polyval_mul, gf2256_mul) is 100% ALGEBRAICALLY PROVEN over ALL 2^(2m) input pairs
    (up to 2^512 pairs for GF(2^256)!) by:
      (1) Structural bilinearity proof: verifies every gate is AND or XOR, AD == 1, and every
          AND gate multiplies one a-only linear wire by one b-only linear wire, proving that
          each output bit computes a pure bilinear form B_k(a, b) over GF(2);
      (2) Complete basis-matrix proof: evaluates all m^2 basis pairs (e_i, e_j) (256 for GF(2^16),
          1,024 for GF(2^32), 4,096 for GF(2^64), 16,384 for GF(2^128), 65,536 for GF(2^256))
          and checks exact equality with the defining field multiplication; since a bilinear
          form over GF(2)^m x GF(2)^m is uniquely determined by its m^2 basis evaluations, this
          is a complete mathematical proof over all 2^(2m) input pairs!
  - gf216_inv is EXHAUSTIVELY PROVEN over ALL 65,536 inputs (0 -> 0 and x * inv(x) == 1).
  - gf232_inv, gf264_inv, ghash_inv, and gf2256_inv are verified on 518 vectors each
    (0 -> 0, 1 -> 1, boundary vectors, and x * inv(x) == 1 across 512 random nonzero elements).
  - Strict SLP syntax, zero-NOT, zero-XNOR, zero-dead-gate, filename/index.json parity,
    and last-gate negative mutation controls on all 12 circuits.
"""
import json
import os
import random
import re
import time

HERE = os.path.dirname(os.path.abspath(__file__))

POLY_16  = (1 << 16) | (1 << 5) | (1 << 3) | (1 << 1) | 1
POLY_32  = (1 << 32) | (1 << 7) | (1 << 3) | (1 << 2) | 1
POLY_64  = (1 << 64) | (1 << 4) | (1 << 3) | (1 << 1) | 1
POLY_128 = (1 << 128) | (1 << 7) | (1 << 2) | (1 << 1) | 1
POLY_PV  = (1 << 128) | (1 << 127) | (1 << 126) | (1 << 121) | 1
POLY_256 = (1 << 256) | (1 << 10) | (1 << 5) | (1 << 2) | 1


def gf2_mul_mod(a, b, mod, m):
    res = 0
    while b:
        if b & 1:
            res ^= a
        b >>= 1
        a <<= 1
        if (a >> m) & 1:
            a ^= mod
    return res


def gf2_pow_mod(a, e, mod, m):
    r = 1
    base = a
    while e:
        if e & 1:
            r = gf2_mul_mod(r, base, mod, m)
        base = gf2_mul_mod(base, base, mod, m)
        e >>= 1
    return r


def bitrev(x, n):
    r = 0
    for i in range(n):
        if (x >> i) & 1:
            r |= 1 << (n - 1 - i)
    return r


def ghash_nist_ref(a, b):
    return bitrev(gf2_mul_mod(bitrev(a, 128), bitrev(b, 128), POLY_128, 128), 128)


INV_X128_PV = gf2_pow_mod(2, (1 << 128) - 1 - 128, POLY_PV, 128)


def polyval_ref(a, b):
    return gf2_mul_mod(gf2_mul_mod(a, b, POLY_PV, 128), INV_X128_PV, POLY_PV, 128)


def parse_slp(path, n_in, n_out):
    inputs = None
    outputs = None
    gates = []
    defined = set()
    with open(path, "r", encoding="utf-8") as f:
        for lineno, raw in enumerate(f, 1):
            line = raw.strip()
            if not line or line.startswith("#"):
                continue
            if line.startswith("Inputs:"):
                assert inputs is None
                inputs = line.split()[1:]
                defined.update(inputs)
                continue
            if line.startswith("Outputs:"):
                assert outputs is None
                outputs = line.split()[1:]
                continue
            parts = line.split()
            assert len(parts) == 4, f"{path}:{lineno}: bad gate line"
            op, out, a, b = parts
            assert op in ("AND", "XOR"), f"{path}:{lineno}: forbidden op {op}"
            assert a in defined and b in defined, f"{path}:{lineno}: undefined operand"
            assert out not in defined, f"{path}:{lineno}: duplicate output"
            defined.add(out)
            gates.append((op, out, a, b))
    assert inputs == [f"x{i}" for i in range(n_in)]
    assert outputs == [f"y{i}" for i in range(n_out)]
    for y in outputs:
        assert y in defined
    return inputs, outputs, gates


def compute_stats(inputs, outputs, gates):
    depth = {w: 0 for w in inputs}
    adepth = {w: 0 for w in inputs}
    counts = {"AND": 0, "XOR": 0}
    for op, out, a, b in gates:
        counts[op] += 1
        depth[out] = max(depth[a], depth[b]) + 1
        adepth[out] = max(adepth[a], adepth[b]) + (1 if op == "AND" else 0)
    live = set(outputs)
    for _, out, a, b in reversed(gates):
        if out in live:
            live.add(a)
            live.add(b)
    dead = sum(1 for _, out, _, _ in gates if out not in live)
    return {
        "total_gates": len(gates),
        "and": counts["AND"],
        "xor": counts["XOR"],
        "xnor": 0,
        "not": 0,
        "gate_depth": max(depth[y] for y in outputs),
        "and_depth": max(adepth[y] for y in outputs),
        "dead_gates": dead,
    }


def eval_bitsliced(inputs, outputs, gates, vecs):
    n = len(vecs)
    env = {}
    for i, w in enumerate(inputs):
        v = 0
        for j, x in enumerate(vecs):
            if (x >> i) & 1:
                v |= 1 << j
        env[w] = v
    for op, out, a, b in gates:
        va, vb = env[a], env[b]
        env[out] = (va & vb) if op == "AND" else (va ^ vb)
    res = [0] * n
    for k, y in enumerate(outputs):
        v = env[y]
        for j in range(n):
            if (v >> j) & 1:
                res[j] |= 1 << k
    return res


def prove_bilinear_all(inputs, outputs, gates, m, ref_fn, name):
    # 1) Structural bilinearity proof
    dep = {f"x{i}": (1 if i < m else 2) for i in range(2 * m)}
    for op, out, a, b in gates:
        da, db = dep[a], dep[b]
        if op == "AND":
            assert (da == 1 and db == 2) or (da == 2 and db == 1), f"{name}: non-bilinear AND"
            dep[out] = 3
        else:
            assert da == db, f"{name}: mixed-degree XOR"
            dep[out] = da
    for y in outputs:
        assert dep[y] == 3

    # 2) Complete m^2 basis proof (bit-packed m-wide for speed!)
    all_ones = (1 << m) - 1
    for i in range(m):
        env = {}
        for k in range(m):
            env[inputs[k]] = all_ones if k == i else 0
        for k in range(m):
            env[inputs[m + k]] = 1 << k
        for op, out, a, b in gates:
            va, vb = env[a], env[b]
            env[out] = (va & vb) if op == "AND" else (va ^ vb)
        out_cols = [env[y] for y in outputs]
        for j in range(m):
            got = 0
            for bit in range(m):
                if (out_cols[bit] >> j) & 1:
                    got |= 1 << bit
            exp = ref_fn(1 << i, 1 << j)
            assert got == exp, f"{name}: basis mismatch at ({i}, {j})"

    # 3) Negative control: mutate last gate on 64 dense random pairs
    op, out, a, b = gates[-1]
    alt = "XOR" if op == "AND" else "AND"
    mut = list(gates[:-1]) + [(alt, out, a, b)]
    r_ctrl = random.Random(999)
    c_vecs = [r_ctrl.getrandbits(2 * m) for _ in range(64)]
    c_exps = [ref_fn(v & ((1 << m) - 1), v >> m) for v in c_vecs]
    assert eval_bitsliced(inputs, outputs, mut, c_vecs) != c_exps


def verify_tensor_uvw(path, m, expected_rank, ref_fn, name):
    """Independently verify plain-text (u_k, v_k, w_k) rank-r decomposition over ALL m^2 basis pairs!"""
    triples = []
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            s = line.strip()
            if not s or s.startswith("#"):
                continue
            u, v, w = (int(tok, 16) for tok in s.split())
            triples.append((u, v, w))
    assert len(triples) == expected_rank, f"{name}: tensor rank {len(triples)} != {expected_rank}"
    for i in range(m):
        act = [(v, w) for u, v, w in triples if (u >> i) & 1]
        for j in range(m):
            got = 0
            for v, w in act:
                if (v >> j) & 1:
                    got ^= w
            assert got == ref_fn(1 << i, 1 << j), f"{name}: tensor mismatch at ({i}, {j})"
    # Negative control: flip bit 0 of w_0 and verify basis mismatch!
    u0, v0, w0 = triples[0]
    assert u0 != 0 and v0 != 0
    i0 = (u0 & -u0).bit_length() - 1
    j0 = (v0 & -v0).bit_length() - 1
    got_mut = 0
    for idx, (u, v, w) in enumerate(triples):
        if ((u >> i0) & 1) and ((v >> j0) & 1):
            got_mut ^= (w ^ 1) if idx == 0 else w
    assert got_mut != ref_fn(1 << i0, 1 << j0), f"{name}: tensor negative control failed"
    return len(triples)


def verify_inverter(inputs, outputs, gates, m, mod_poly, name, exhaustive=False):
    rng = random.Random(20261212 + m)
    if exhaustive:
        vecs = list(range(1 << m))
    else:
        vecs = [0, 1, 2, 3, (1 << m) - 1, 1 << (m - 1)] + [rng.getrandbits(m) for _ in range(512)]
    for s in range(0, len(vecs), 512):
        batch = vecs[s : s + 512]
        got = eval_bitsliced(inputs, outputs, gates, batch)
        for x, inv_x in zip(batch, got):
            if x == 0:
                assert inv_x == 0, f"{name}: 0 -> {inv_x:#x}"
            else:
                assert gf2_mul_mod(x, inv_x, mod_poly, m) == 1, f"{name}: x*inv(x) != 1 for {x:#x}"
    # Negative control: mutate last gate
    op, out, a, b = gates[-1]
    alt = "XOR" if op == "AND" else "AND"
    mut = list(gates[:-1]) + [(alt, out, a, b)]
    c_vecs = [0, 1, 2, 3] + [rng.getrandbits(m) for _ in range(28)]
    c_exps = [0 if x == 0 else gf2_pow_mod(x, (1 << m) - 2, mod_poly, m) for x in c_vecs]
    assert eval_bitsliced(inputs, outputs, mut, c_vecs) != c_exps
    return len(vecs)


def main():
    t0 = time.time()
    index_path = os.path.join(HERE, "circuits", "index.json")
    with open(index_path, "r", encoding="utf-8") as f:
        index = json.load(f)
    assert len(index) == 12, f"Expected 12 circuits, found {len(index)}"

    fname_re = re.compile(r"_a(\d+)_ad(\d+)_g(\d+)_gd(\d+)\.slp$")

    for entry in index:
        rel = entry["file"]
        full = os.path.join(HERE, rel)
        inputs, outputs, gates = parse_slp(full, entry["inputs"], entry["outputs"])
        st = compute_stats(inputs, outputs, gates)
        assert st["dead_gates"] == 0 and st["not"] == 0 and st["xnor"] == 0
        for k in ("total_gates", "and", "xor", "xnor", "not", "gate_depth", "and_depth", "dead_gates"):
            assert st[k] == entry[k], f"{rel}: mismatch for {k}"
        fa, fad, fg, fgd = map(int, fname_re.search(os.path.basename(rel)).groups())
        assert (fa, fad, fg, fgd) == (st["and"], st["and_depth"], st["total_gates"], st["gate_depth"])

        prim = entry["primitive"]
        tfile = entry.get("tensor_file")
        if prim == "gf216_mul":
            rf = lambda a, b: gf2_mul_mod(a, b, POLY_16, 16)
            prove_bilinear_all(inputs, outputs, gates, 16, rf, entry["name"])
            assert tfile and verify_tensor_uvw(os.path.join(HERE, tfile), 16, st["and"], rf, entry["name"]) == st["and"]
            tag = "PROVEN ALL 2^32 PAIRS (circuit + UVW tensor + neg ctrl)"
        elif prim == "gf216_inv":
            n_v = verify_inverter(inputs, outputs, gates, 16, POLY_16, entry["name"], exhaustive=True)
            tag = f"EXHAUSTIVE ALL {n_v:,} INPUTS (0->0, x*inv(x)==1 + neg ctrl)"
        elif prim == "gf232_mul":
            rf = lambda a, b: gf2_mul_mod(a, b, POLY_32, 32)
            prove_bilinear_all(inputs, outputs, gates, 32, rf, entry["name"])
            assert tfile and verify_tensor_uvw(os.path.join(HERE, tfile), 32, st["and"], rf, entry["name"]) == st["and"]
            tag = "PROVEN ALL 2^64 PAIRS (circuit + UVW tensor + neg ctrl)"
        elif prim == "gf232_inv":
            n_v = verify_inverter(inputs, outputs, gates, 32, POLY_32, entry["name"])
            tag = f"{n_v} vecs + x*inv(x)==1 + neg ctrl"
        elif prim == "gf264_mul":
            rf = lambda a, b: gf2_mul_mod(a, b, POLY_64, 64)
            prove_bilinear_all(inputs, outputs, gates, 64, rf, entry["name"])
            assert tfile and verify_tensor_uvw(os.path.join(HERE, tfile), 64, st["and"], rf, entry["name"]) == st["and"]
            tag = "PROVEN ALL 2^128 PAIRS (circuit + UVW tensor + neg ctrl)"
        elif prim == "gf264_inv":
            n_v = verify_inverter(inputs, outputs, gates, 64, POLY_64, entry["name"])
            tag = f"{n_v} vecs + x*inv(x)==1 + neg ctrl"
        elif prim == "ghash_mul_std":
            rf = lambda a, b: gf2_mul_mod(a, b, POLY_128, 128)
            prove_bilinear_all(inputs, outputs, gates, 128, rf, entry["name"])
            assert tfile and verify_tensor_uvw(os.path.join(HERE, tfile), 128, st["and"], rf, entry["name"]) == st["and"]
            tag = "PROVEN ALL 2^256 PAIRS (circuit + UVW tensor + neg ctrl)"
        elif prim == "ghash_mul_nist":
            prove_bilinear_all(inputs, outputs, gates, 128, ghash_nist_ref, entry["name"])
            assert tfile and verify_tensor_uvw(os.path.join(HERE, tfile), 128, st["and"], ghash_nist_ref, entry["name"]) == st["and"]
            # Official NIST SP 800-38D GCM Test Case 2 (H = AES_0(0), C1, L = 128 bits):
            H_tc2 = 0x66E94BD4EF8A2C3B884CFA59CA342B2E
            C_tc2 = 0x0388DACE60B6A392F328C2B971B2FE78
            L_tc2 = 0x00000000000000000000000000000080
            Y1 = eval_bitsliced(inputs, outputs, gates, [C_tc2 | (H_tc2 << 128)])[0]
            Y2 = eval_bitsliced(inputs, outputs, gates, [(Y1 ^ L_tc2) | (H_tc2 << 128)])[0]
            assert Y2 == 0xF38CBB1AD69223DCC3457AE5B6B0F885, f"NIST TC2 mismatch: {Y2:032x}"
            tag = "PROVEN ALL 2^256 PAIRS + UVW tensor + NIST SP 800-38D TC2 + neg ctrl"
        elif prim == "polyval_mul":
            prove_bilinear_all(inputs, outputs, gates, 128, polyval_ref, entry["name"])
            assert tfile and verify_tensor_uvw(os.path.join(HERE, tfile), 128, st["and"], polyval_ref, entry["name"]) == st["and"]
            # Official RFC 8452 Appendix A POLYVAL test vector:
            H_pv = int.from_bytes(bytes.fromhex("25629347589242761d31f826ba4b757b"), "little")
            X1_pv = int.from_bytes(bytes.fromhex("4f4f95668c83dfb6401762bb2d01a262"), "little")
            X2_pv = int.from_bytes(bytes.fromhex("d1a24ddd2721d006bbe45f20d3c9f362"), "little")
            S1 = eval_bitsliced(inputs, outputs, gates, [X1_pv | (H_pv << 128)])[0]
            S2 = eval_bitsliced(inputs, outputs, gates, [(S1 ^ X2_pv) | (H_pv << 128)])[0]
            assert S2.to_bytes(16, "little").hex() == "f7a3b47b846119fae5b7866cf5e5b77e", "RFC 8452 App A mismatch!"
            tag = "PROVEN ALL 2^256 PAIRS + UVW tensor + RFC 8452 App A + neg ctrl"
        elif prim == "ghash_inv":
            n_v = verify_inverter(inputs, outputs, gates, 128, POLY_128, entry["name"])
            tag = f"{n_v} vecs + x*inv(x)==1 + neg ctrl"
        elif prim == "gf2256_mul":
            rf = lambda a, b: gf2_mul_mod(a, b, POLY_256, 256)
            prove_bilinear_all(inputs, outputs, gates, 256, rf, entry["name"])
            assert tfile and verify_tensor_uvw(os.path.join(HERE, tfile), 256, st["and"], rf, entry["name"]) == st["and"]
            tag = "PROVEN ALL 2^512 PAIRS (circuit + UVW tensor + neg ctrl)"
        elif prim == "gf2256_inv":
            n_v = verify_inverter(inputs, outputs, gates, 256, POLY_256, entry["name"])
            tag = f"{n_v} vecs + x*inv(x)==1 + neg ctrl"
        else:
            raise AssertionError(f"Unknown primitive: {prim}")

        print(
            f"[PASS] {entry['name']:<24} | AND={st['and']:>6} | AD={st['and_depth']:>2} | "
            f"Total={st['total_gates']:>7} | GD={st['gate_depth']:>3} | {tag}"
        )

    print(f"\nALL 12 CIRCUITS PASSED STRICT VERIFICATION in {time.time() - t0:.2f}s!")


if __name__ == "__main__":
    main()
