"""Build the Amazon question bank from the public company-wise CSVs.

Source: https://github.com/snehasishroy/leetcode-companywise-interview-questions (amazon/)
Frequency in those files is relative to the most asked question in each window (100% = most asked).
Pattern labels are ours: explicit overrides first, then LeetCode topic tags as a fallback.
"""
import csv
import json
import os

from amazon_patterns import P

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(os.path.dirname(HERE), "data", "amazon")

# id lists per pattern (explicit, reviewed by hand). Anything missing falls back to LeetCode tags.
OVERRIDE = {
    "hash": "1 217 242 49 128 387 383 349 205 1207 771 1512 3120 2965 645 1002 1189 2657 219 202 169 229 1152 36 3020 3043",
    "prefix": "560 238 303 724 1480 2574 1732 3737 3754 3756 3660 396 528 1184",
    "two_ptr": "392 15 16 18 11 26 27 80 283 75 167 977 88 42 344 2161 2149 2974",
    "window": "30 3 76 424 904 567 438 209 643 1004 1658 1151 1838 1652 3413 1703 485",
    "mono_deque": "239 1438 2762",
    "bs_index": "33 34 35 74 81 153 162 540 704 278 240 658 4 1539",
    "bs_answer": "875 1011 1482 1283 410 1552 1648 69",
    "intervals": "56 57 252 253 435 986 759 1288 2271 1094",
    "matrix": "48 54 59 73 566 2661 2643",
    "array_tricks": "228 41 268 287 31 189 66 1920 1929 969 3942 2938 1752",
    "string_sim": "6 8 12 13 14 28 38 43 67 273 443 557 796 859 1768 1903 171 3304 3612 3614 1967 2405 2384",
    "palindrome": "5 9 125 680",
    "linked_list": "2 19 21 25 61 82 92 141 142 143 148 160 206 234 328 876 2130 138",
    "stack": "20 150 224 394 155 232 735 1047 1209 1614 678 32 1021",
    "mono_stack": "739 503 496 84 85 907 456 402 2281",
    "heap_topk": "215 347 692 973 451 767 621 3462",
    "heap_two": "23 295 857",
    "tree_dfs": "543 124 236 100 101 572 110 111 437 113 1315 337 968 1373 222 144 94 3558",
    "tree_bfs": "102 103 199 662 987 863 2385",
    "bst": "98 701 109 1008",
    "tree_build": "105 297 1028 2196",
    "grid_dfs": "733 200 130 417 547 1971 1559 133 399 802 1236 1319",
    "bfs_short": "127 994 752 433 3629 1306 1871 1345",
    "topo": "310 207 210 2050 1494 2115",
    "dsu": "721 305",
    "shortest_w": "787 1584 3620 3928",
    "backtrack": "17 22 46 47 51 78 79 90 40 131 37",
    "dp_1d": "118 1235 70 198 213 53 121 152 509 790 376 2272 2262 2770",
    "dp_grid": "62 63 64 120 174 931 741 1463 3459 3225",
    "dp_knap": "322 416 518",
    "dp_seq": "300 1143 72 97 139 10 44 132 354 1691 3920",
    "dp_adv": "312 1478 3699 3751 3753 1340 403",
    "greedy": "55 45 134 135 763 881 1665 1326 861 2144 1846 1674 3914 3752 3633 3635 605 122 1833 1823 3644 179",
    "design": "146 460 706 359 981 1797 3408 1429 895",
    "trie": "212 211 1268 3093",
    "bits": "136 137 260 190 371",
    "math": "2235 7 50 29 204 258 319 788 1344 1492",
    "sorting": "164 2418 953",
    "advanced": "493 3872",
    "sql": "1757 175 176 1070 1068 1211 595 1280 180 1141 1934 1581 570 1661 182 1164",
}

TAG_ORDER = [
    ("database", "sql"), ("trie", "trie"), ("design", "design"), ("union-find", "dsu"),
    ("topological-sort", "topo"), ("shortest-path", "shortest_w"), ("backtracking", "backtrack"),
    ("monotonic-stack", "mono_stack"), ("monotonic-queue", "mono_deque"), ("heap-priority-queue", "heap_topk"),
    ("sliding-window", "window"), ("binary-search", "bs_index"), ("dynamic-programming", "dp_1d"),
    ("greedy", "greedy"), ("stack", "stack"), ("linked-list", "linked_list"), ("binary-search-tree", "bst"),
    ("binary-tree", "tree_dfs"), ("tree", "tree_dfs"), ("breadth-first-search", "bfs_short"),
    ("depth-first-search", "grid_dfs"), ("graph", "grid_dfs"), ("two-pointers", "two_ptr"),
    ("prefix-sum", "prefix"), ("bit-manipulation", "bits"), ("matrix", "matrix"), ("math", "math"),
    ("hash-table", "hash"), ("string", "string_sim"), ("sorting", "sorting"), ("array", "array_tricks"),
]

ID2PAT = {int(i): k for k, v in OVERRIDE.items() for i in v.split()}
assert all(k in P for k in OVERRIDE), "unknown pattern key in OVERRIDE"

# the LeetCode tag names shown to learners
TAG_LABEL = {
    "array": "Array", "hash-table": "Hash Table", "string": "String", "dynamic-programming": "DP", "math": "Math",
    "sorting": "Sorting", "greedy": "Greedy", "depth-first-search": "DFS", "binary-search": "Binary Search",
    "breadth-first-search": "BFS", "tree": "Tree", "binary-tree": "Binary Tree", "matrix": "Matrix",
    "two-pointers": "Two Pointers", "bit-manipulation": "Bit Manipulation", "stack": "Stack", "heap-priority-queue": "Heap",
    "graph": "Graph", "prefix-sum": "Prefix Sum", "simulation": "Simulation", "counting": "Counting",
    "linked-list": "Linked List", "backtracking": "Backtracking", "sliding-window": "Sliding Window",
    "union-find": "Union Find", "design": "Design", "trie": "Trie", "monotonic-stack": "Monotonic Stack",
    "database": "Database", "topological-sort": "Topological Sort", "shortest-path": "Shortest Path",
    "binary-search-tree": "BST", "divide-and-conquer": "Divide and Conquer", "recursion": "Recursion",
    "queue": "Queue", "monotonic-queue": "Monotonic Queue", "memoization": "Memoization", "number-theory": "Number Theory",
    "ordered-set": "Ordered Set", "bitmask": "Bitmask", "segment-tree": "Segment Tree", "doubly-linked-list": "Doubly Linked List",
    "string-matching": "String Matching", "geometry": "Geometry", "enumeration": "Enumeration", "combinatorics": "Combinatorics",
    "binary-indexed-tree": "Fenwick Tree", "merge-sort": "Merge Sort", "quickselect": "Quickselect", "radix-sort": "Radix Sort",
    "bucket-sort": "Bucket Sort", "counting-sort": "Counting Sort", "hash-function": "Hash Function", "rolling-hash": "Rolling Hash",
    "randomized": "Randomized", "reservoir-sampling": "Reservoir Sampling", "line-sweep": "Line Sweep", "data-stream": "Data Stream",
    "iterator": "Iterator", "concurrency": "Concurrency", "shell": "Shell", "game-theory": "Game Theory",
    "interactive": "Interactive", "probability-and-statistics": "Probability", "eulerian-circuit": "Eulerian Circuit",
    "minimum-spanning-tree": "MST", "strongly-connected-component": "SCC", "biconnected-component": "Biconnected",
    "brainteaser": "Brainteaser", "suffix-array": "Suffix Array", "rejection-sampling": "Rejection Sampling",
}


def pct(s):
    s = (s or "").strip().rstrip("%")
    try:
        return float(s)
    except ValueError:
        return None


def load_csv(name):
    path = os.path.join(DATA, name)
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def classify(pid, tags):
    if pid in ID2PAT:
        return ID2PAT[pid], "reviewed"
    for tag, key in TAG_ORDER:
        if tag in tags:
            return key, "tag-fallback"
    return "advanced", "tag-fallback"


def tier_of(freq):
    if freq >= 50:
        return 1
    if freq >= 37.5:
        return 2
    return 3


def build():
    """Return (questions, extra) where questions is a list of dicts sorted by 3-month frequency."""
    three = load_csv("three-months.csv")
    six = {r["ID"]: r for r in load_csv("six-months.csv")}
    allt = {r["ID"]: r for r in load_csv("all.csv")}
    month = {r["ID"]: r for r in load_csv("thirty-days.csv")}
    meta = json.load(open(os.path.join(DATA, "meta.json"), encoding="utf-8"))
    out = []
    for r in three:
        pid = int(r["ID"])
        slug = r["URL"].rstrip("/").split("/")[-1]
        m = meta.get(slug) or {}
        tags = m.get("tags", [])
        key, how = classify(pid, tags)
        pat = P[key]
        f3 = pct(r["Frequency %"]) or 0.0
        out.append(dict(
            id=pid, slug=slug, title=r["Title"], url=r["URL"], diff=r["Difficulty"], acc=pct(r["Acceptance %"]),
            f30=pct(month.get(r["ID"], {}).get("Frequency %")), f3=f3, f6=pct(six.get(r["ID"], {}).get("Frequency %")),
            fall=pct(allt.get(r["ID"], {}).get("Frequency %")),
            pattern=key, pname=pat["name"], topic=pat["topic"], how=how, paid=bool(m.get("paid")),
            tags=[TAG_LABEL.get(t, t.replace("-", " ").title()) for t in tags], tier=tier_of(f3),
        ))
    out.sort(key=lambda q: (-q["f3"], {"Easy": 0, "Medium": 1, "Hard": 2}[q["diff"]], q["id"]))
    return out


if __name__ == "__main__":
    qs = build()
    from collections import Counter
    print(len(qs), "questions;", Counter(q["how"] for q in qs))
    print(Counter(q["pname"] for q in qs).most_common())
    print("tiers", Counter(q["tier"] for q in qs), "paid", sum(q["paid"] for q in qs))
    print([ (q["id"], q["title"]) for q in qs if q["how"] == "tag-fallback"])
