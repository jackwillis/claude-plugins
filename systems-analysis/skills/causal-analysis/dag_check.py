#!/usr/bin/env python3
"""Deterministic DAG checks for the causal-analysis skill.

Reads a JSON DAG spec from stdin and prints an identifiability report:
backdoor paths, a valid adjustment set (or "not identifiable"), node
classification, and validation of any proposed adjustment set.

No runtime dependencies (Python 3 standard library only).

----------------------------------------------------------------------
The d-separation routines (`is_d_separator`, `find_minimal_d_separator`,
`_reachable`) are vendored and lightly adapted from NetworkX 3.6.1
(networkx/algorithms/d_separation.py), distributed under the 3-clause BSD
license, and reproduced here without the networkx runtime dependency:

  Copyright (c) 2004-2025, NetworkX Developers
  Aric Hagberg <hagberg@lanl.gov>
  Dan Schult <dschult@colgate.edu>
  Pieter Swart <swart@lanl.gov>
  All rights reserved.

  Redistribution and use in source and binary forms, with or without
  modification, are permitted provided that the following conditions are met:
    * Redistributions of source code must retain the above copyright notice,
      this list of conditions and the following disclaimer.
    * Redistributions in binary form must reproduce the above copyright
      notice, this list of conditions and the following disclaimer in the
      documentation and/or other materials provided with the distribution.
    * Neither the name of the NetworkX Developers nor the names of its
      contributors may be used to endorse or promote products derived from
      this software without specific prior written permission.
  THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS "AS IS"
  AND ANY EXPRESS OR IMPLIED WARRANTIES ARE DISCLAIMED. IN NO EVENT SHALL THE
  COPYRIGHT OWNER OR CONTRIBUTORS BE LIABLE FOR ANY DAMAGES ARISING IN ANY WAY
  OUT OF THE USE OF THIS SOFTWARE.

Algorithms: Bayes-ball / reachability (Shachter 1998); minimal d-separator in
linear time (van der Zander & Liskiewicz 2020); d-separation (Pearl 2009).
----------------------------------------------------------------------
"""

import json
import sys
from collections import deque
from itertools import chain


class CausalError(Exception):
    """Invalid graph or query (e.g. cyclic graph, non-disjoint node sets)."""


class NodeNotFound(Exception):
    """A referenced node is not present in the graph."""


class DAG:
    """Minimal directed-graph shim exposing exactly what the vendored
    d-separation routines need: `pred`, `succ`, `nodes`, membership, iteration."""

    def __init__(self, edges, nodes=None):
        self.succ = {}
        self.pred = {}
        self.nodes = set()
        if nodes:
            for n in nodes:
                self._add_node(n)
        for u, v in edges:
            self._add_node(u)
            self._add_node(v)
            self.succ[u][v] = {}
            self.pred[v][u] = {}

    def _add_node(self, n):
        if n not in self.nodes:
            self.nodes.add(n)
            self.succ[n] = {}
            self.pred[n] = {}

    def __contains__(self, n):
        return n in self.nodes

    def __iter__(self):
        return iter(self.nodes)


def ancestors(G, node):
    """All strict ancestors of `node` (excludes `node`)."""
    seen = set()
    stack = [node]
    while stack:
        n = stack.pop()
        for p in G.pred[n]:
            if p not in seen:
                seen.add(p)
                stack.append(p)
    return seen


def descendants(G, node):
    """All strict descendants of `node` (excludes `node`)."""
    seen = set()
    stack = [node]
    while stack:
        n = stack.pop()
        for c in G.succ[n]:
            if c not in seen:
                seen.add(c)
                stack.append(c)
    return seen


def is_directed_acyclic_graph(G):
    """True iff `G` has no directed cycle (DFS three-coloring)."""
    WHITE, GRAY, BLACK = 0, 1, 2
    color = {n: WHITE for n in G.nodes}

    def visit(n):
        color[n] = GRAY
        for m in G.succ[n]:
            if color[m] == GRAY:
                return False
            if color[m] == WHITE and not visit(m):
                return False
        color[n] = BLACK
        return True

    return all(visit(n) for n in G.nodes if color[n] == WHITE)


# ---------------------------------------------------------------------------
# d-separation, vendored from networkx 3.6.1 (BSD-3) and adapted to the DAG
# shim above. See module docstring for the full license and citations.
# ---------------------------------------------------------------------------

def _as_set(G, s):
    return {s} if s in G else set(s)


def is_d_separator(G, x, y, z):
    """Return whether node sets `x` and `y` are d-separated by `z` in DAG `G`."""
    x = _as_set(G, x)
    y = _as_set(G, y)
    z = _as_set(G, z)

    intersection = x & y or x & z or y & z
    if intersection:
        raise CausalError(f"sets are not disjoint, intersection {intersection}")
    set_v = x | y | z
    if set_v - G.nodes:
        raise NodeNotFound(f"nodes not in graph: {set_v - G.nodes}")
    if not is_directed_acyclic_graph(G):
        raise CausalError("graph should be directed acyclic")

    forward_deque = deque()
    forward_visited = set()
    backward_deque = deque(x)
    backward_visited = set()
    ancestors_or_z = set().union(*[ancestors(G, n) for n in x]) | z | x

    while forward_deque or backward_deque:
        if backward_deque:
            node = backward_deque.popleft()
            backward_visited.add(node)
            if node in y:
                return False
            if node in z:
                continue
            backward_deque.extend(G.pred[node].keys() - backward_visited)
            forward_deque.extend(G.succ[node].keys() - forward_visited)
        if forward_deque:
            node = forward_deque.popleft()
            forward_visited.add(node)
            if node in y:
                return False
            if node in ancestors_or_z:
                backward_deque.extend(G.pred[node].keys() - backward_visited)
            if node not in z:
                forward_deque.extend(G.succ[node].keys() - forward_visited)
    return True


def _reachable(G, x, a, z):
    """Modified Bayes-Ball: nodes in `a` d-connected to `x` given `z`."""
    def _pass(e, v, f, n):
        is_element_of_A = n in a
        collider_if_in_Z = v not in z or (e and not f)
        return is_element_of_A and collider_if_in_Z

    queue = deque()
    for node in x:
        if bool(G.pred[node]):
            queue.append((True, node))
        if bool(G.succ[node]):
            queue.append((False, node))
    processed = list(queue)

    while queue:
        e, v = queue.popleft()
        preds = ((False, n) for n in G.pred[v])
        succs = ((True, n) for n in G.succ[v])
        for f, n in chain(preds, succs):
            if (f, n) not in processed and _pass(e, v, f, n):
                queue.append((f, n))
                processed.append((f, n))

    return {w for (_, w) in processed}


def find_minimal_d_separator(G, x, y, included=None, restricted=None):
    """Return a minimal d-separator of `x` and `y` within `restricted`,
    containing `included`, or None if no d-separator exists."""
    if not is_directed_acyclic_graph(G):
        raise CausalError("graph should be directed acyclic")

    x = _as_set(G, x)
    y = _as_set(G, y)
    included = set() if included is None else _as_set(G, included)
    restricted = set(G) if restricted is None else _as_set(G, restricted)

    set_y = x | y | included | restricted
    if set_y - G.nodes:
        raise NodeNotFound(f"nodes not in graph: {set_y - G.nodes}")
    if not included <= restricted:
        raise CausalError(f"included {included} must be within restricted {restricted}")
    intersection = x & y or x & included or y & included
    if intersection:
        raise CausalError(f"x, y, included not disjoint: {intersection}")

    nodeset = x | y | included
    anc = nodeset.union(*[ancestors(G, n) for n in nodeset])
    z_init = restricted & (anc - (x | y))
    x_closure = _reachable(G, x, anc, z_init)
    if x_closure & y:
        return None
    z_updated = z_init & (x_closure | included)
    y_closure = _reachable(G, y, anc, z_updated)
    return z_updated & (y_closure | included)


# ---------------------------------------------------------------------------
# Backdoor criterion, composed from the d-separation primitives above.
# A backdoor path begins with an arrow INTO the treatment, so we isolate them
# by removing the treatment's OUTGOING edges; every remaining T->Y path is then
# a backdoor path.
# ---------------------------------------------------------------------------

def backdoor_graph(G, treatment):
    """`G` with the treatment's outgoing edges removed (all nodes preserved)."""
    edges = [(u, v) for u in G.succ for v in G.succ[u] if u != treatment]
    return DAG(edges, nodes=G.nodes)


def find_adjustment_set(G, treatment, outcome, observed):
    """A minimal valid backdoor adjustment set over `observed` variables.

    Returns a set (possibly empty -> identifiable with no adjustment needed),
    or None if the effect is not identifiable by backdoor adjustment.
    """
    bg = backdoor_graph(G, treatment)
    restricted = (set(observed) - descendants(G, treatment)) - {treatment, outcome}
    return find_minimal_d_separator(bg, treatment, outcome, restricted=restricted)


def validate_adjustment_set(G, treatment, outcome, Z):
    """(ok, reason) for a proposed adjustment set `Z`."""
    Z = set(Z)
    if treatment in Z or outcome in Z:
        return (False, "adjustment set must not contain the treatment or outcome")
    bad = Z & descendants(G, treatment)
    if bad:
        return (False, f"contains descendants of treatment: {sorted(bad)}")
    bg = backdoor_graph(G, treatment)
    if is_d_separator(bg, treatment, outcome, Z):
        return (True, "blocks all backdoor paths without opening a collider")
    return (False, "does not block all backdoor paths")


def classify_nodes(G, treatment, outcome):
    """Label each non-T/Y node: mediator / descendant-of-treatment / collider-ish /
    confounder candidate / other."""
    desc_t = descendants(G, treatment)
    anc_t = ancestors(G, treatment)
    anc_y = ancestors(G, outcome)
    result = {}
    for n in G.nodes:
        if n in (treatment, outcome):
            continue
        labels = []
        if n in desc_t and n in anc_y:
            labels.append("mediator")
        if n in desc_t:
            labels.append("descendant-of-treatment (do not adjust)")
        if len(G.pred[n]) >= 2:
            labels.append("collider-ish (>=2 parents)")
        if n in anc_t and n in anc_y:
            labels.append("confounder candidate")
        result[n] = labels or ["other"]
    return result


def _undirected_neighbors(G, n):
    return set(G.succ[n]) | set(G.pred[n])


def backdoor_paths(G, treatment, outcome):
    """All simple paths (as node lists) from treatment to outcome whose first
    edge points INTO the treatment (i.e. the backdoor paths)."""
    paths = []

    def dfs(node, visited, path):
        if node == outcome:
            paths.append(list(path))
            return
        for nb in _undirected_neighbors(G, node):
            if nb in visited:
                continue
            if node == treatment and nb not in G.pred[treatment]:
                continue  # restrict the first step to backdoor edges
            visited.add(nb)
            path.append(nb)
            dfs(nb, visited, path)
            path.pop()
            visited.discard(nb)

    dfs(treatment, {treatment}, [treatment])
    return paths


def is_path_blocked(G, path, Z):
    """Whether `path` (a node list) is blocked given conditioning set `Z`."""
    Z = set(Z)
    for i in range(1, len(path) - 1):
        prev, cur, nxt = path[i - 1], path[i], path[i + 1]
        into_from_prev = cur in G.succ[prev]   # prev -> cur
        into_from_next = cur in G.succ[nxt]    # nxt -> cur
        is_collider = into_from_prev and into_from_next
        if is_collider:
            if not ((descendants(G, cur) | {cur}) & Z):
                return True  # collider not opened -> blocked
        else:
            if cur in Z:
                return True  # non-collider in Z -> blocked
    return False


# ---------------------------------------------------------------------------
# JSON spec -> analysis -> text report.
# ---------------------------------------------------------------------------

def read_spec(text):
    raw = json.loads(text)
    proposed = raw.get("adjustment_set", None)
    return {
        "edges": [tuple(e) for e in raw["edges"]],
        "treatment": raw["treatment"],
        "outcome": raw["outcome"],
        "unobserved": set(raw.get("unobserved", [])),
        "adjustment_set": set(proposed) if proposed is not None else None,
    }


def analyze(spec):
    G = DAG(spec["edges"])
    if not is_directed_acyclic_graph(G):
        return {"error": "graph contains a cycle; a DAG is required"}
    T, Y = spec["treatment"], spec["outcome"]
    missing = {T, Y} - G.nodes
    if missing:
        return {"error": f"treatment/outcome not in graph: {sorted(missing, key=str)}"}
    if T == Y:
        return {"error": "treatment and outcome must be distinct nodes"}
    ghost = spec["unobserved"] - G.nodes
    if ghost:
        return {"error": f"unobserved nodes not in graph: {sorted(ghost, key=str)}"}
    observed = G.nodes - spec["unobserved"]
    paths = backdoor_paths(G, T, Y)
    adj = find_adjustment_set(G, T, Y, observed)
    result = {
        "observed": observed,
        "paths": paths,
        "adjustment_set": adj,
        "classification": classify_nodes(G, T, Y),
        "graph": G,
    }
    if spec["adjustment_set"] is not None:
        result["proposed"] = validate_adjustment_set(G, T, Y, spec["adjustment_set"])
    return result


def format_report(spec, result):
    if "error" in result:
        return f"ERROR: {result['error']}"
    T, Y = spec["treatment"], spec["outcome"]
    G = result["graph"]
    lines = [f"Treatment: {T}    Outcome: {Y}",
             f"Observed: {sorted(result['observed'], key=str)}",
             f"Unobserved: {sorted(spec['unobserved'], key=str) or 'none'}",
             ""]

    lines.append("Backdoor paths (open paths confound the estimate):")
    if not result["paths"]:
        lines.append("  none")
    else:
        z = result["adjustment_set"] if result["adjustment_set"] is not None else set()
        for path in result["paths"]:
            status = "BLOCKED" if is_path_blocked(G, path, z) else "OPEN"
            lines.append(f"  [{status}] " + " - ".join(str(p) for p in path))
    lines.append("")

    adj = result["adjustment_set"]
    if adj is None:
        lines.append("Adjustment set: NOT identifiable by backdoor adjustment from "
                     "observed variables (an unmeasured confounder blocks it). "
                     "Consider front-door or an instrument, or an experiment.")
    elif adj == set():
        lines.append("Adjustment set: {} (identifiable; no adjustment needed)")
    else:
        lines.append(f"Adjustment set: {sorted(adj, key=str)} "
                     "(condition on these to identify the effect)")
    lines.append("")

    if "proposed" in result:
        ok, reason = result["proposed"]
        verdict = "VALID" if ok else "INVALID"
        lines.append(f"Proposed adjustment set {sorted(spec['adjustment_set'], key=str)}: "
                     f"{verdict} - {reason}")
        lines.append("")

    lines.append("Node classification:")
    for n in sorted(result["classification"], key=str):
        lines.append(f"  {n}: {', '.join(result['classification'][n])}")
    return "\n".join(lines)


# ---------------------------------------------------------------------------
# Model comparison: which observations or interventions distinguish competing
# causal models? Spec has a "models" key instead of treatment/outcome.
#
#   {"models": {"A": {"edges": [...]}, "B": {"edges": [...]}},
#    "unobserved": ["U"]}            # optional, applies to every model
#
# A node mentioned by one model but not another is treated as having no
# edges in the model that omits it.
# ---------------------------------------------------------------------------

MAX_LISTED = 10  # bound on tests printed per comparison and per kind


def skeleton(G):
    return {frozenset((u, v)) for u in G.succ for v in G.succ[u]}


def v_structures(G):
    """Set of (frozenset({a, b}), c) for every a -> c <- b with a, b non-adjacent."""
    skel = skeleton(G)
    out = set()
    for c in G.nodes:
        parents = sorted(G.pred[c], key=str)
        for i, a in enumerate(parents):
            for b in parents[i + 1:]:
                if frozenset((a, b)) not in skel:
                    out.add((frozenset((a, b)), c))
    return out


def markov_equivalent(G1, G2):
    """Verma & Pearl (1990): same skeleton and same v-structures."""
    return skeleton(G1) == skeleton(G2) and v_structures(G1) == v_structures(G2)


def implied_independencies(G, observed):
    """Pairwise basis: for each non-adjacent observed pair, one minimal
    separating set drawn from observed variables. Returns [(x, y, Z)]."""
    skel = skeleton(G)
    obs = sorted(observed, key=str)
    claims = []
    for i, x in enumerate(obs):
        for y in obs[i + 1:]:
            if frozenset((x, y)) in skel:
                continue
            z = find_minimal_d_separator(G, x, y, restricted=set(observed) - {x, y})
            if z is not None:
                claims.append((x, y, frozenset(z)))
    return claims


def d_connecting_path(G, x, y, Z, limit=20000):
    """One path x ... y left open by Z, or None. Bounded search."""
    budget = [limit]
    result = []

    def dfs(node, visited, path):
        if budget[0] <= 0 or result:
            return
        budget[0] -= 1
        if node == y:
            if not is_path_blocked(G, path, Z):
                result.append(list(path))
            return
        for nb in sorted(_undirected_neighbors(G, node), key=str):
            if nb not in visited:
                visited.add(nb)
                path.append(nb)
                dfs(nb, visited, path)
                path.pop()
                visited.discard(nb)

    dfs(x, {x}, [x])
    return result[0] if result else None


def format_path(G, path):
    out = str(path[0])
    for a, b in zip(path, path[1:]):
        out += (" -> " if b in G.succ[a] else " <- ") + str(b)
    return out


def compare_pair(GA, GB, observed):
    """Distinguishing tests between two models (A first, then B)."""
    obs_tests = []
    for src, other, src_is_a in ((GA, GB, True), (GB, GA, False)):
        for x, y, z in implied_independencies(src, observed):
            if not is_d_separator(other, {x}, {y}, set(z)):
                obs_tests.append({
                    "x": x, "y": y, "z": z, "indep_in_a": src_is_a,
                    "path": d_connecting_path(other, x, y, set(z)),
                })
    # Dedupe identical (x, y, Z), then smallest conditioning set first:
    # fewer variables to measure, more statistical power.
    seen, deduped = set(), []
    for t in obs_tests:
        key = (t["x"], t["y"], t["z"])
        if key not in seen:
            seen.add(key)
            deduped.append(t)
    deduped.sort(key=lambda t: (len(t["z"]), str(t["x"]), str(t["y"])))

    int_tests = []
    obs = sorted(observed, key=str)
    for x in obs:
        da, db = descendants(GA, x), descendants(GB, x)
        for y in obs:
            if y != x and ((y in da) != (y in db)):
                int_tests.append({"x": x, "y": y, "changes_in_a": y in da})
    return deduped, int_tests


def read_compare_spec(text):
    raw = json.loads(text)
    models = raw["models"]
    if not isinstance(models, dict) or len(models) < 2:
        raise ValueError('"models" must be an object with at least two named models')
    return {
        "models": {name: [tuple(e) for e in m["edges"]] for name, m in models.items()},
        "unobserved": set(raw.get("unobserved", [])),
    }


def analyze_compare(spec):
    all_nodes = set()
    for edges in spec["models"].values():
        for u, v in edges:
            all_nodes |= {u, v}
    graphs = {}
    for name, edges in spec["models"].items():
        G = DAG(edges, nodes=all_nodes)
        if not is_directed_acyclic_graph(G):
            return {"error": f"model {name!r} contains a cycle; a DAG is required"}
        graphs[name] = G
    ghost = spec["unobserved"] - all_nodes
    if ghost:
        return {"error": f"unobserved nodes not in any model: {sorted(ghost, key=str)}"}
    observed = all_nodes - spec["unobserved"]
    names = list(graphs)
    pairs = []
    for i, a in enumerate(names):
        for b in names[i + 1:]:
            obs_t, int_t = compare_pair(graphs[a], graphs[b], observed)
            pairs.append({
                "a": a, "b": b, "obs": obs_t, "int": int_t,
                "equivalent": (markov_equivalent(graphs[a], graphs[b])
                               if not spec["unobserved"] else None),
            })
    return {"graphs": graphs, "observed": observed, "pairs": pairs,
            "nodes": all_nodes}


def _fmt_set(z):
    return "{" + ", ".join(sorted((str(n) for n in z))) + "}"


def format_compare_report(spec, result):
    if "error" in result:
        return f"ERROR: {result['error']}"
    lines = [f"Models: {', '.join(result['graphs'])}",
             f"Observed: {sorted(result['observed'], key=str)}",
             f"Unobserved: {sorted(spec['unobserved'], key=str) or 'none'}",
             "(A node a model doesn't mention is treated as unconnected in that model.)",
             ""]
    for p in result["pairs"]:
        a, b = p["a"], p["b"]
        GA, GB = result["graphs"][a], result["graphs"][b]
        lines.append(f"=== {a} vs {b} ===")
        if p["equivalent"] is True:
            lines.append("Markov equivalent: YES - same skeleton and v-structures. "
                         "No observational data can distinguish these; only an "
                         "intervention can.")
        elif p["equivalent"] is False:
            lines.append("Markov equivalent: NO")
        else:
            lines.append("Markov equivalence: not checked (unobserved nodes present); "
                         "relying on the observed-variable tests below.")
        lines.append("")

        lines.append("Observational tests (smallest conditioning set first):")
        if not p["obs"]:
            lines.append("  none - no conditional independence among observed "
                         "variables separates these models.")
        for i, t in enumerate(p["obs"][:MAX_LISTED], 1):
            ind, dep = (a, b) if t["indep_in_a"] else (b, a)
            Gdep = GB if t["indep_in_a"] else GA
            cond = f" | {_fmt_set(t['z'])}" if t["z"] else ""
            lines.append(f"  {i}. {t['x']} _||_ {t['y']}{cond}")
            lines.append(f"     {ind}: independent    {dep}: dependent")
            if t["path"]:
                lines.append(f"     open path in {dep}: {format_path(Gdep, t['path'])}")
        if len(p["obs"]) > MAX_LISTED:
            lines.append(f"  ... {len(p['obs']) - MAX_LISTED} more not shown")
        lines.append("")

        lines.append("Interventional tests (change X, watch Y):")
        if not p["int"]:
            lines.append("  none - every intervention has the same predicted reach "
                         "in both models.")
        for i, t in enumerate(p["int"][:MAX_LISTED], 1):
            yes, no = (a, b) if t["changes_in_a"] else (b, a)
            lines.append(f"  {i}. do({t['x']}) -> watch {t['y']}    "
                         f"{yes}: changes    {no}: no change")
        if len(p["int"]) > MAX_LISTED:
            lines.append(f"  ... {len(p['int']) - MAX_LISTED} more not shown")
        lines.append("")

    lines.append("Caveats:")
    lines.append("  - Failing to detect a dependence is not evidence of independence. "
                 "A test that comes back 'independent' supports the model predicting "
                 "independence only if the test had enough data to see the effect.")
    lines.append("  - These tests distinguish the models you wrote down. If the truth "
                 "is a model not on the list, both can fail.")
    return "\n".join(lines)


# ---------------------------------------------------------------------------
# Selftest harness (vectors added across tasks).
# ---------------------------------------------------------------------------

def _check(name, got, expected):
    if got != expected:
        raise AssertionError(f"{name}: expected {expected!r}, got {got!r}")
    print(f"ok  {name}")


def run_selftest():
    # Task 1: shim + helpers
    g = DAG([("A", "B"), ("B", "C"), ("B", "D"), ("D", "C")])
    _check("ancestors(C)", ancestors(g, "C"), {"A", "B", "D"})
    _check("descendants(A)", descendants(g, "A"), {"B", "C", "D"})
    _check("isolated node preserved", "X" in DAG([("A", "B")], nodes=["X"]), True)
    _check("acyclic", is_directed_acyclic_graph(g), True)
    _check("cyclic", is_directed_acyclic_graph(DAG([("A", "B"), ("B", "A")])), False)

    # Task 2: vendored d-separation (vectors adapted from networkx 3.6.1
    # networkx/algorithms/tests/test_d_separation.py, BSD-3).
    path = DAG([(0, 1), (1, 2)])
    _check("path dsep {1}", is_d_separator(path, {0}, {2}, {1}), True)
    _check("path dsep {}", is_d_separator(path, {0}, {2}, set()), False)

    fork = DAG([(0, 1), (0, 2)])
    _check("fork dsep {0}", is_d_separator(fork, {1}, {2}, {0}), True)
    _check("fork dsep {}", is_d_separator(fork, {1}, {2}, set()), False)

    collider = DAG([(0, 2), (1, 2)])
    _check("collider dsep {}", is_d_separator(collider, {0}, {1}, set()), True)
    _check("collider open on {2}", is_d_separator(collider, {0}, {1}, {2}), False)

    asia = DAG([
        ("asia", "tuberculosis"), ("smoking", "cancer"), ("smoking", "bronchitis"),
        ("tuberculosis", "either"), ("cancer", "either"), ("either", "xray"),
        ("either", "dyspnea"), ("bronchitis", "dyspnea"),
    ])
    _check("asia dsep", is_d_separator(
        asia, {"asia", "smoking"}, {"dyspnea", "xray"}, {"bronchitis", "either"}), True)

    large = DAG([("A", "B"), ("C", "B"), ("B", "D"), ("D", "E"), ("B", "F"), ("G", "E")])
    _check("large_collider not sep {}", is_d_separator(large, {"B"}, {"E"}, set()), False)
    zmin = find_minimal_d_separator(large, "B", "E")
    _check("large_collider min sep", zmin, {"D"})
    _check("large_collider min is sep", is_d_separator(large, "B", "E", zmin), True)

    cf = DAG([("A", "B"), ("B", "C"), ("B", "D"), ("D", "C")])
    _check("chain_fork min sep", find_minimal_d_separator(cf, "A", "C"), {"B"})

    nosep = DAG([("A", "B")])
    _check("no separating set", find_minimal_d_separator(nosep, "A", "B"), None)

    nosep2 = DAG([("A", "B"), ("C", "A"), ("C", "B")])
    _check("no sep (confounded)", find_minimal_d_separator(nosep2, "A", "B"), None)

    # Task 3: backdoor logic.
    conf = DAG([("E", "T"), ("E", "Y"), ("T", "Y")])
    _check("confounder adj set", find_adjustment_set(conf, "T", "Y", conf.nodes), {"E"})

    frontdoor = DAG([("U", "T"), ("U", "Y"), ("T", "M"), ("M", "Y")])
    fd_observed = frontdoor.nodes - {"U"}
    _check("frontdoor not backdoor-identifiable",
           find_adjustment_set(frontdoor, "T", "Y", fd_observed), None)

    mgraph = DAG([("U1", "T"), ("U1", "Z"), ("U2", "Z"), ("U2", "Y"), ("T", "Y")])
    m_observed = mgraph.nodes - {"U1", "U2"}  # {T, Y, Z}
    _check("m-graph empty adj set",
           find_adjustment_set(mgraph, "T", "Y", m_observed), set())
    _check("m-graph adjusting collider is invalid",
           validate_adjustment_set(mgraph, "T", "Y", {"Z"})[0], False)
    _check("confounder proposed set valid",
           validate_adjustment_set(conf, "T", "Y", {"E"})[0], True)
    _check("classify mediator",
           "mediator" in classify_nodes(frontdoor, "T", "Y")["M"], True)

    # Task 4: stdin spec -> report (string assertions on the confounder case).
    spec = read_spec(json.dumps({
        "edges": [["Engagement", "Notif"], ["Engagement", "Retention"],
                  ["Notif", "Retention"]],
        "treatment": "Notif", "outcome": "Retention",
        "unobserved": ["Engagement"], "adjustment_set": ["Engagement"],
    }))
    report = format_report(spec, analyze(spec))
    _check("report flags unobserved adj infeasible", "not identifiable" in report.lower(), True)
    _check("report names the proposed set", "Engagement" in report, True)

    # Task 4 (review fixes): input-validation error branches.
    _check("cycle error", "error" in analyze(read_spec(json.dumps(
        {"edges": [["A", "B"], ["B", "A"]], "treatment": "A", "outcome": "B"}))), True)
    _check("ghost unobserved error", "error" in analyze(read_spec(json.dumps(
        {"edges": [["A", "B"]], "treatment": "A", "outcome": "B",
         "unobserved": ["GHOST"]}))), True)
    # Backdoor path engine (backdoor_paths + is_path_blocked): the OPEN/BLOCKED
    # report column rests on this hand-rolled path-blocking rule, distinct from
    # the vendored d-separator. Guard it directly -- especially the
    # collider-opened-by-a-descendant case, which nothing else exercises.
    confg = DAG([("C", "T"), ("C", "Y")])
    _check("path open: confounder unconditioned",
           is_path_blocked(confg, ["T", "C", "Y"], set()), False)
    _check("path blocked: confounder conditioned",
           is_path_blocked(confg, ["T", "C", "Y"], {"C"}), True)

    colg = DAG([("A", "T"), ("A", "Col"), ("Y", "Col"), ("Col", "D")])
    bdp = ["T", "A", "Col", "Y"]
    _check("path blocked: collider unconditioned",
           is_path_blocked(colg, bdp, set()), True)
    _check("path open: collider conditioned",
           is_path_blocked(colg, bdp, {"Col"}), False)
    _check("path open: collider's descendant conditioned",
           is_path_blocked(colg, bdp, {"D"}), False)
    _check("backdoor_paths finds the collider path",
           bdp in backdoor_paths(colg, "T", "Y"), True)

    # Model comparison.
    ab = DAG([("A", "B")])
    ba = DAG([("B", "A")])
    _check("A->B ~ B->A equivalent", markov_equivalent(ab, ba), True)
    obs_t, int_t = compare_pair(ab, ba, {"A", "B"})
    _check("A->B vs B->A: no observational test", obs_t, [])
    _check("A->B vs B->A: do(A) distinguishes",
           {(t["x"], t["y"], t["changes_in_a"]) for t in int_t},
           {("A", "B", True), ("B", "A", False)})

    chain = DAG([("X", "M"), ("M", "Y")])
    forkm = DAG([("M", "X"), ("M", "Y")])
    collm = DAG([("X", "M"), ("Y", "M")])
    _check("chain ~ fork equivalent", markov_equivalent(chain, forkm), True)
    _check("chain !~ collider", markov_equivalent(chain, collm), False)
    obs_t, _ = compare_pair(chain, collm, {"X", "M", "Y"})
    _check("chain vs collider: both independencies distinguish",
           {(t["x"], t["y"], t["z"], t["indep_in_a"]) for t in obs_t},
           {("X", "Y", frozenset({"M"}), True), ("X", "Y", frozenset(), False)})
    _check("smallest conditioning set listed first", len(obs_t[0]["z"]), 0)

    # Latent confounder vs direct effect: indistinguishable observationally,
    # distinguished by intervening on X.
    spec_c = read_compare_spec(json.dumps({
        "models": {"Confounded": {"edges": [["U", "X"], ["U", "Y"]]},
                   "Direct": {"edges": [["X", "Y"]]}},
        "unobserved": ["U"]}))
    res_c = analyze_compare(spec_c)
    pair = res_c["pairs"][0]
    _check("latent: no observational test", pair["obs"], [])
    _check("latent: do(X)->Y distinguishes",
           [(t["x"], t["y"], t["changes_in_a"]) for t in pair["int"]],
           [("X", "Y", False)])
    _check("latent: equivalence not claimed", pair["equivalent"], None)

    # Node mentioned in only one model is unconnected in the other.
    res_n = analyze_compare(read_compare_spec(json.dumps({
        "models": {"P": {"edges": [["Q", "R"], ["S", "R"]]},
                   "Q2": {"edges": [["Q", "R"]]}}})))
    _check("node absent from a model is unconnected there",
           any(t["x"] == "R" and t["y"] == "S" or t["x"] == "S" and t["y"] == "R"
               for t in res_n["pairs"][0]["obs"]), True)

    rep = format_compare_report(spec_c, res_c)
    _check("compare report mentions intervention", "do(X)" in rep, True)
    _check("compare cycle error", "error" in analyze_compare(read_compare_spec(json.dumps({
        "models": {"A": {"edges": [["A", "B"], ["B", "A"]]},
                   "B": {"edges": [["A", "B"]]}}}))), True)

    print("ALL SELFTESTS PASSED")


def main(argv):
    if "--selftest" in argv:
        run_selftest()
        return
    text = sys.stdin.read()
    if not text.strip():
        print("ERROR: no input on stdin", file=sys.stderr)
        sys.exit(1)
    try:
        if "models" in json.loads(text):
            spec = read_compare_spec(text)
            print(format_compare_report(spec, analyze_compare(spec)))
            return
        spec = read_spec(text)
    except (ValueError, KeyError, TypeError) as e:
        print(f"ERROR: invalid spec: {e}", file=sys.stderr)
        sys.exit(1)
    print(format_report(spec, analyze(spec)))


if __name__ == "__main__":
    main(sys.argv[1:])
