"""Build data/amazon/amazon-dsa-sheet.xlsx from the same data as amazon.html.

Run from the repo root:  python build/amazon_sheet.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from openpyxl import Workbook  # noqa: E402
from openpyxl.formatting.rule import CellIsRule, DataBarRule, FormulaRule  # noqa: E402
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side  # noqa: E402
from openpyxl.utils import get_column_letter  # noqa: E402
from openpyxl.worksheet.datavalidation import DataValidation  # noqa: E402

from amazon_data import build  # noqa: E402
from amazon_patterns import P, TOPICS  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "data", "amazon", "amazon-dsa-sheet.xlsx")
SITE = "https://nithin988.github.io/dsa-mastery/topics/"

HEAD_FILL = PatternFill("solid", fgColor="1E3A5F")
HEAD_FONT = Font(bold=True, color="FFFFFF")
THIN = Side(style="thin", color="D0D7E2")
BORDER = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)
WRAP = Alignment(wrap_text=True, vertical="top")
LINK = Font(color="1F5FBF", underline="single")


def header(ws, row, titles, widths=None):
    for c, t in enumerate(titles, 1):
        cell = ws.cell(row=row, column=c, value=t)
        cell.fill, cell.font, cell.border = HEAD_FILL, HEAD_FONT, BORDER
        cell.alignment = Alignment(wrap_text=True, vertical="center")
    if widths:
        for c, w in enumerate(widths, 1):
            ws.column_dimensions[get_column_letter(c)].width = w
    ws.row_dimensions[row].height = 30


def main():
    qs = build()
    n = len(qs)
    wb = Workbook()

    # ---------------------------------------------------------------- Start here
    ws = wb.active
    ws.title = "Start here"
    ws.sheet_view.showGridLines = False
    ws.column_dimensions["A"].width = 3
    ws.column_dimensions["B"].width = 30
    ws.column_dimensions["C"].width = 100
    ws["B2"] = "Amazon interview sheet: spot the pattern, solve it optimally"
    ws["B2"].font = Font(bold=True, size=16, color="1E3A5F")
    ws["B3"] = (f"{n} questions reported most often for Amazon in the last three months, grouped by the pattern that solves them. "
                "Frequency is candidate-reported and relative (100% = most reported in that window). A tendency, not official Amazon data.")
    ws["B3"].alignment = WRAP
    ws.merge_cells("B3:C3")
    ws.row_dimensions[3].height = 34
    r = 5
    ws.cell(row=r, column=2, value="How to use this workbook").font = Font(bold=True, size=13)
    for k, (a, b) in enumerate([
        ("Question bank", "Every question with pattern, topic, level, tier and four frequency windows. Filter on any column. Pick Yes in the Solved column, rate your Confidence 1-5 and keep notes."),
        ("Pattern playbook", "One row per pattern: how to spot it, how to decide, the template, the complexity to say, the input/output questions to ask, the usual trap. Counts and progress update by themselves."),
        ("Cue finder", "A lookup of phrases that appear in problem statements. Search for a word from the question and read off the pattern."),
        ("Weight", "Where Amazon's weight is: share of total frequency per pattern, tier 1 count and progress."),
        ("Study plan", "A four-week order that builds the basics first, with live progress per pattern."),
        ("Interview method", "The 6-step method, the constraints-to-complexity table and the input/output checklist."),
    ]):
        ws.cell(row=r + 1 + k, column=2, value=a).font = Font(bold=True)
        c = ws.cell(row=r + 1 + k, column=3, value=b)
        c.alignment = WRAP
        ws.row_dimensions[r + 1 + k].height = 32
    r = 13
    ws.cell(row=r, column=2, value="Tiers").font = Font(bold=True, size=13)
    for k, (a, b) in enumerate([("Tier 1", "3-month frequency 50% and above: do these first."),
                                ("Tier 2", "37.5% to 49%: next."),
                                ("Tier 3", "25% to 37%: finish the list, or skim for the pattern only.")]):
        ws.cell(row=r + 1 + k, column=2, value=a).font = Font(bold=True)
        ws.cell(row=r + 1 + k, column=3, value=b)
    ws.cell(row=18, column=2, value="Source").font = Font(bold=True, size=13)
    ws.cell(row=19, column=2, value="Question list")
    ws.cell(row=19, column=3, value="https://github.com/snehasishroy/leetcode-companywise-interview-questions (amazon/, three-months.csv)")
    ws.cell(row=20, column=2, value="Course site")
    ws.cell(row=20, column=3, value="https://nithin988.github.io/dsa-mastery/ (every pattern has a topic page with animations and code)")
    ws.cell(row=21, column=2, value="Labels")
    ws.cell(row=21, column=3, value="Pattern labels, cues and tiers are ours. Questions marked Premium need a LeetCode subscription.")

    # ---------------------------------------------------------------- Question bank
    qb = wb.create_sheet("Question bank")
    cols = ["Solved", "#", "Question", "Pattern", "Course topic", "Level", "Tier", "30 days %", "3 months %", "6 months %", "All time %",
            "Premium", "LeetCode tags", "Confidence (1-5)", "Notes / my approach"]
    header(qb, 1, cols, [9, 7, 46, 34, 30, 9, 6, 10, 11, 11, 10, 9, 38, 12, 50])
    for i, q in enumerate(qs, 2):
        tfile, tname = TOPICS[q["topic"]]
        vals = [None, q["id"], q["title"], q["pname"], f'{q["topic"]:02d} {tname}', q["diff"], q["tier"], q["f30"], q["f3"], q["f6"],
                q["fall"], "Premium" if q["paid"] else "", ", ".join(q["tags"]), None, None]
        for c, v in enumerate(vals, 1):
            cell = qb.cell(row=i, column=c, value=v)
            cell.border = BORDER
            if c in (13, 15):
                cell.alignment = WRAP
        qb.cell(row=i, column=3).hyperlink = q["url"]
        qb.cell(row=i, column=3).font = LINK
        for c in (8, 9, 10, 11):
            qb.cell(row=i, column=c).number_format = '0.0"%"'
    last = n + 1
    qb.freeze_panes = "D2"
    qb.auto_filter.ref = f"A1:O{last}"
    dv = DataValidation(type="list", formula1='"Yes,Revisit"', allow_blank=True)
    qb.add_data_validation(dv)
    dv.add(f"A2:A{last}")
    dv2 = DataValidation(type="whole", operator="between", formula1="1", formula2="5", allow_blank=True)
    qb.add_data_validation(dv2)
    dv2.add(f"N2:N{last}")
    qb.conditional_formatting.add(f"F2:F{last}", CellIsRule(operator="equal", formula=['"Easy"'], font=Font(color="15803D", bold=True)))
    qb.conditional_formatting.add(f"F2:F{last}", CellIsRule(operator="equal", formula=['"Medium"'], font=Font(color="A16207", bold=True)))
    qb.conditional_formatting.add(f"F2:F{last}", CellIsRule(operator="equal", formula=['"Hard"'], font=Font(color="B91C1C", bold=True)))
    qb.conditional_formatting.add(f"G2:G{last}", CellIsRule(operator="equal", formula=["1"], fill=PatternFill("solid", bgColor="FDE2E2")))
    qb.conditional_formatting.add(f"I2:I{last}", DataBarRule(start_type="num", start_value=0, end_type="num", end_value=100, color="5B8DEF"))
    qb.conditional_formatting.add(f"A2:O{last}", FormulaRule(formula=['$A2="Yes"'], fill=PatternFill("solid", bgColor="E3F6EA")))

    # ---------------------------------------------------------------- Pattern playbook
    pb = wb.create_sheet("Pattern playbook")
    order = sorted(P, key=lambda k: -sum(q["f3"] for q in qs if q["pattern"] == k))
    cols = ["Pattern", "Course topic", "Questions", "Solved", "Progress", "How to spot it (words in the question)", "Decide: why this and not a look-alike",
            "Template to write", "Say out loud (complexity)", "Ask about input and output", "Common trap"]
    header(pb, 1, cols, [34, 28, 10, 8, 10, 50, 50, 60, 28, 46, 44])
    rng = f"'Question bank'!$D$2:$D${last}"
    sol = f"'Question bank'!$A$2:$A${last}"
    for i, k in enumerate(order, 2):
        p = P[k]
        tfile, tname = TOPICS[p["topic"]]
        row = [p["name"], f'{p["topic"]:02d} {tname}', f'=COUNTIF({rng},$A{i})', f'=COUNTIFS({rng},$A{i},{sol},"Yes")',
               f'=IF(C{i}=0,0,D{i}/C{i})', p["cues"], p["decide"], p["approach"], p["cx"], p["io"], p["trap"]]
        for c, v in enumerate(row, 1):
            cell = pb.cell(row=i, column=c, value=v)
            cell.alignment = WRAP
            cell.border = BORDER
        pb.cell(row=i, column=1).font = Font(bold=True)
        pb.cell(row=i, column=2).hyperlink = SITE + tfile + ".html"
        pb.cell(row=i, column=2).font = LINK
        pb.cell(row=i, column=5).number_format = "0%"
        pb.row_dimensions[i].height = 118
    pb.freeze_panes = "B2"
    pb.auto_filter.ref = f"A1:K{len(order) + 1}"
    pb.conditional_formatting.add(f"E2:E{len(order) + 1}", DataBarRule(start_type="num", start_value=0, end_type="num", end_value=1, color="2DD4BF"))

    # ---------------------------------------------------------------- Cue finder
    cf = wb.create_sheet("Cue finder")
    header(cf, 1, ["If the question says...", "Think", "Course topic", "Say"], [46, 38, 30, 34])
    cue_rows = []
    for k, p in P.items():
        for ph in p["cues"].split(";"):
            ph = ph.strip()
            if ph:
                cue_rows.append((ph, p["name"], f'{p["topic"]:02d} {TOPICS[p["topic"]][1]}', p["cx"]))
    cue_rows.sort(key=lambda r: r[0].lower())
    for i, row in enumerate(cue_rows, 2):
        for c, v in enumerate(row, 1):
            cell = cf.cell(row=i, column=c, value=v)
            cell.border = BORDER
            cell.alignment = WRAP
    cf.freeze_panes = "A2"
    cf.auto_filter.ref = f"A1:D{len(cue_rows) + 1}"

    # ---------------------------------------------------------------- Weight
    wt = wb.create_sheet("Weight")
    header(wt, 1, ["Pattern", "Questions", "Tier 1", "Total 3-month frequency", "Share of weight", "Easy", "Medium", "Hard", "Solved", "Progress"],
           [34, 11, 8, 14, 12, 8, 9, 8, 8, 10])
    tf = f"'Question bank'!$I$2:$I${last}"
    tier = f"'Question bank'!$G$2:$G${last}"
    lvl = f"'Question bank'!$F$2:$F${last}"
    for i, k in enumerate(order, 2):
        nm = P[k]["name"]
        row = [nm, f'=COUNTIF({rng},$A{i})', f'=COUNTIFS({rng},$A{i},{tier},1)', f'=SUMIFS({tf},{rng},$A{i})',
               f"=D{i}/SUM($D$2:$D${len(order) + 1})", f'=COUNTIFS({rng},$A{i},{lvl},"Easy")', f'=COUNTIFS({rng},$A{i},{lvl},"Medium")',
               f'=COUNTIFS({rng},$A{i},{lvl},"Hard")', f'=COUNTIFS({rng},$A{i},{sol},"Yes")', f"=IF(B{i}=0,0,I{i}/B{i})"]
        for c, v in enumerate(row, 1):
            cell = wt.cell(row=i, column=c, value=v)
            cell.border = BORDER
        wt.cell(row=i, column=5).number_format = "0.0%"
        wt.cell(row=i, column=10).number_format = "0%"
        wt.cell(row=i, column=4).number_format = "0.0"
    tot = len(order) + 2
    wt.cell(row=tot, column=1, value="Total").font = Font(bold=True)
    for c in (2, 3, 4, 6, 7, 8, 9):
        L = get_column_letter(c)
        cell = wt.cell(row=tot, column=c, value=f"=SUM({L}2:{L}{tot - 1})")
        cell.font = Font(bold=True)
        cell.border = BORDER
    wt.cell(row=tot, column=10, value=f"=IF(B{tot}=0,0,I{tot}/B{tot})").number_format = "0%"
    wt.cell(row=tot, column=4).number_format = "0.0"
    wt.conditional_formatting.add(f"E2:E{tot - 1}", DataBarRule(start_type="num", start_value=0, end_type="max", color="5B8DEF"))
    wt.freeze_panes = "B2"

    # ---------------------------------------------------------------- Study plan
    sp = wb.create_sheet("Study plan")
    plan = [
        ("Week 1: arrays and strings", ["hash", "prefix", "two_ptr", "window", "array_tricks", "matrix", "string_sim", "palindrome"],
         "Hashing and the two-pointer/window family appear in most screens. Be able to write each template from memory."),
        ("Week 2: search, stacks, lists, intervals, heaps", ["bs_index", "bs_answer", "stack", "mono_stack", "mono_deque", "linked_list", "intervals", "sorting", "heap_topk", "heap_two"],
         "Say the invariant out loud. Binary search on the answer and monotonic stack are the two patterns people miss."),
        ("Week 3: trees and graphs", ["tree_dfs", "tree_bfs", "bst", "tree_build", "grid_dfs", "bfs_short", "topo", "dsu", "shortest_w", "trie", "backtrack"],
         "Define what each recursive call returns. For graphs name the state before you write the BFS."),
        ("Week 4: DP, greedy, design, the rest", ["dp_1d", "dp_grid", "dp_knap", "dp_seq", "dp_adv", "greedy", "design", "bits", "math", "sql", "advanced"],
         "State the DP in one sentence before coding. Do the design questions (LRU, LFU) until they are mechanical."),
    ]
    header(sp, 1, ["Week", "Pattern", "Questions", "Tier 1", "Solved", "Progress", "Focus"], [34, 36, 11, 8, 8, 10, 80])
    i = 2
    for wk, keys, focus in plan:
        first = True
        for k in keys:
            nm = P[k]["name"]
            row = [wk if first else None, nm, f'=COUNTIF({rng},$B{i})', f'=COUNTIFS({rng},$B{i},{tier},1)',
                   f'=COUNTIFS({rng},$B{i},{sol},"Yes")', f"=IF(C{i}=0,0,E{i}/C{i})", focus if first else None]
            for c, v in enumerate(row, 1):
                cell = sp.cell(row=i, column=c, value=v)
                cell.border = BORDER
                cell.alignment = WRAP
            sp.cell(row=i, column=1).font = Font(bold=True)
            sp.cell(row=i, column=6).number_format = "0%"
            first = False
            i += 1
    sp.conditional_formatting.add(f"F2:F{i - 1}", DataBarRule(start_type="num", start_value=0, end_type="num", end_value=1, color="2DD4BF"))
    sp.freeze_panes = "A2"

    # ---------------------------------------------------------------- Interview method
    im = wb.create_sheet("Interview method")
    im.sheet_view.showGridLines = False
    im.column_dimensions["A"].width = 3
    im.column_dimensions["B"].width = 30
    im.column_dimensions["C"].width = 110
    im["B2"] = "The 6-step method"
    im["B2"].font = Font(bold=True, size=14, color="1E3A5F")
    steps = [
        ("1. Restate and fix the I/O", "Repeat the problem. Ask about input type and size, duplicates, negatives, sorted or not, empty input, and exactly what to return (index, value, count, all answers) and in what format."),
        ("2. Read the constraints", "They tell you the target complexity before you have an idea (table below)."),
        ("3. Brute force first", "Say the obvious solution and its cost. Ask what it recomputes: the repeated work points at the pattern."),
        ("4. Match the cues", "Use the Cue finder. Words like sorted, contiguous, shortest, all combinations, prerequisites, k-th, stream name the pattern."),
        ("5. Code the template", "Write the skeleton from the Pattern playbook, then fill in the rule. Name variables for what they mean. State time and space when done."),
        ("6. Test with edges", "Empty, one item, all equal, sorted, max size, negatives. Walk one example by hand. Offer the follow-up (streaming, memory, parallel)."),
    ]
    for k, (a, b) in enumerate(steps, 3):
        im.cell(row=k, column=2, value=a).font = Font(bold=True)
        c = im.cell(row=k, column=3, value=b)
        c.alignment = WRAP
        im.row_dimensions[k].height = 34
    im["B11"] = "Constraints to complexity"
    im["B11"].font = Font(bold=True, size=14, color="1E3A5F")
    for k, (a, b) in enumerate([
        ("n <= 20", "O(2^n) or O(n * 2^n): backtracking, bitmask DP."),
        ("n <= 100", "O(n^3): interval DP, Floyd-Warshall."),
        ("n <= 1,000 to 5,000", "O(n^2): 2D DP, nested loops, LCS and edit distance."),
        ("n <= 100,000", "O(n log n): sort, heap, binary search, segment tree. Or O(n): hash, window, stack, two pointers."),
        ("n >= 1,000,000", "O(n) or O(log n): one pass, math, binary search on a sorted structure."),
        ("Sorted input or 'log n'", "Binary search or two pointers."),
        ("'All combinations' or 'all subsets'", "Backtracking: the output itself is exponential."),
        ("Grid or graph, fewest steps", "BFS. Weighted edges: Dijkstra."),
    ], 12):
        im.cell(row=k, column=2, value=a).font = Font(bold=True)
        im.cell(row=k, column=3, value=b).alignment = WRAP
    im["B22"] = "Input and output checklist (ask before you code)"
    im["B22"].font = Font(bold=True, size=14, color="1E3A5F")
    for k, (a, b) in enumerate([
        ("Type and size", "Integers or strings? How large can n be? Value range? Memory limit?"),
        ("Duplicates", "Can values repeat? Should duplicate answers be skipped?"),
        ("Order", "Sorted? Can I sort or modify the input? Do I need to keep original indices?"),
        ("Negatives and zero", "Negatives break sliding window (use prefix sums). Zero breaks division."),
        ("Empty and single", "What to return for an empty input? One element?"),
        ("Return", "Index, value, count, boolean or all answers? One valid answer or a specific one (smallest, lexicographic)?"),
        ("Output format", "List, list of lists, string, in-place? Order of the answers?"),
        ("Ties and overflow", "How to break ties? 32-bit overflow? Modulo?"),
        ("Follow-ups", "Streaming data? Many queries? Distributed? Space O(1)?"),
    ], 23):
        im.cell(row=k, column=2, value=a).font = Font(bold=True)
        im.cell(row=k, column=3, value=b).alignment = WRAP

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    wb.save(OUT)
    print("wrote", OUT, "-", n, "questions,", len(order), "patterns,", len(cue_rows), "cue phrases")


if __name__ == "__main__":
    main()
