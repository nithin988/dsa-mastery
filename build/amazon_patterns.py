"""Pattern playbook for the Amazon question bank.

Each pattern: key -> dict(name, topic, cues, decide, approach, cx, io, trap)
  topic   : Dry Run DSA topic number (page topics/NN_*.html) that teaches the pattern
  cues    : phrases in the problem statement that point to this pattern
  decide  : the one-line test that separates it from look-alike patterns
  approach: the template to write
  cx      : optimal complexity to state out loud
  io      : input / output details to clarify before coding
  trap    : the usual way it goes wrong
"""

TOPICS = {
    2: ("02_arrays", "Arrays, Hashing and Searching"),
    3: ("03_strings", "Strings"),
    4: ("04_linked_list", "Linked Lists"),
    5: ("05_stack_queue", "Stacks, Queues and Deques"),
    6: ("06_sorting_intervals", "Sorting and Intervals"),
    7: ("07_recursion_backtracking", "Recursion and Backtracking"),
    8: ("08_bit_math", "Bit Manipulation and Math"),
    9: ("09_trees", "Binary Trees and BSTs"),
    10: ("10_heap_priority_queue", "Heaps and Priority Queues"),
    11: ("11_trie", "Tries"),
    12: ("12_graphs_traversal", "Graph Traversal"),
    13: ("13_graphs_advanced", "Advanced Graphs"),
    14: ("14_greedy", "Greedy Algorithms"),
    15: ("15_dp_1d_2d", "Dynamic Programming I"),
    16: ("16_dp_advanced", "Dynamic Programming II"),
    17: ("17_advanced_ds", "Advanced Data Structures"),
    18: ("18_design_problems", "Design Problems"),
}

P = {}


def add(key, name, topic, cues, decide, approach, cx, io, trap):
    P[key] = dict(key=key, name=name, topic=topic, cues=cues, decide=decide, approach=approach, cx=cx, io=io, trap=trap)


add("hash", "Hash map / set lookup", 2,
    "find a pair or a value that matches; duplicates; count occurrences; first unique; anagram; group by key; frequency",
    "Brute force compares every pair or rescans. If you only need 'have I seen X before', store seen things in a map or set.",
    "One pass. For each item, check the map for what you need (target - x, the key, the count), then insert the item.",
    "O(n) time, O(n) space",
    "Can values repeat? Return indices or values? Exactly one answer or all? Is the input sorted (then two pointers is O(1) space)?",
    "Inserting before checking, so an element pairs with itself. Using a list where a set gives O(1).")

add("prefix", "Prefix sums and running totals", 2,
    "sum of a subarray or range; number of subarrays with sum k; running total; product except self; many range queries; balance of +1/-1",
    "If the answer is 'something over a contiguous range', and ranges are queried or counted, precompute cumulative values so a range is one subtraction.",
    "prefix[i] = sum of first i items. Range (l..r) = prefix[r+1] - prefix[l]. For 'count subarrays with sum k' keep a map of prefix value to how often it occurred.",
    "O(n) build, O(1) per query",
    "Can numbers be negative? (then sliding window fails, prefix + map works.) Return count or the subarray?",
    "Forgetting to seed the map with {0: 1}. Using a sliding window when negatives exist.")

add("two_ptr", "Two pointers", 2,
    "sorted array; pair or triplet with a target sum; remove duplicates in place; reverse; palindrome check; merge two sorted; partition by value",
    "Sorted (or sortable) input and you need pairs, or you must rewrite an array in place: move two indexes towards each other or in the same direction.",
    "Opposite ends: l=0, r=n-1, move the side that fixes the comparison. Same direction: slow writes, fast reads. For 3Sum: sort, fix one, two-pointer the rest, skip duplicates.",
    "O(n) after an O(n log n) sort, O(1) extra space",
    "Is it already sorted? May I modify the input? Return indices (sorting loses them) or values? Skip duplicate results?",
    "Not skipping duplicates in k-sum. Sorting when the original indexes are required.")

add("window", "Sliding window", 2,
    "longest or shortest substring or subarray with a condition; at most k distinct; contiguous; window of size k; all anagrams; minimum window containing",
    "Contiguous range AND all values are non-negative (or the condition is monotone when you grow or shrink). Both ends only ever move right.",
    "Expand right, add to counts. While the window is invalid, shrink left. Record the best length at every step. Fixed size k: slide by adding one and removing one.",
    "O(n) time, O(alphabet or k) space",
    "Longest or shortest? Condition on distinct count, sum, or a character budget? Return length, indices, or the string itself?",
    "Using it with negative numbers (use prefix sum + map). Updating the answer in the wrong place (before or after shrinking).")

add("bs_index", "Binary search on a sorted or rotated array", 2,
    "sorted array; O(log n) required; rotated sorted; first or last position; peak; insert position; search in a matrix",
    "The statement says sorted or O(log n), or you can name a rule that tells which half to discard.",
    "lo, hi; mid; compare; discard half. For first/last position use two searches (lower bound, upper bound). Rotated: one half is always sorted, check if the target lies in it.",
    "O(log n)",
    "Duplicates allowed (rotated with duplicates can degrade to O(n))? Return index or insert position? Is the matrix sorted row by row or fully?",
    "Off-by-one on hi, infinite loop with mid = (lo+hi)/2 and lo = mid. Use lo + (hi-lo)/2.")

add("bs_answer", "Binary search on the answer", 2,
    "minimum of the maximum; maximize the minimum; smallest capacity / speed / days such that; can we do it in k steps; split array into k parts",
    "You can write a fast yes/no check 'is X enough?' and the check flips from false to true exactly once as X grows.",
    "Pick lo and hi from the problem limits. mid = candidate answer. feasible(mid)? move hi (minimise) or lo (maximise). feasible is usually one greedy pass.",
    "O(n log range)",
    "Is the answer an integer? What are the bounds (max element, sum)? Minimise or maximise?",
    "Wrong bounds (lo must be max element for capacity problems). Mixing up which side to keep when feasible.")

add("intervals", "Intervals: sort, merge, sweep", 6,
    "intervals; meetings; overlap; merge; insert interval; minimum rooms; free time; remove to avoid overlap; tiles or bags covering ranges",
    "Items have a start and end. Sort by start (or by end for 'keep the most') and walk once. Count simultaneous overlaps with a heap or +1/-1 events.",
    "Sort by start. Compare each interval with the last kept one: overlap if start <= last.end. Rooms: min-heap of end times, or sweep line with start (+1) and end (-1) events.",
    "O(n log n)",
    "Touching intervals (end == start) overlap or not? Sorted already? Return merged list or a count?",
    "Sorting by the wrong key (greedy 'max kept' sorts by END). Forgetting to take max of ends when merging.")

add("matrix", "Matrix traversal and in-place tricks", 2,
    "2D grid; spiral; rotate; set zeroes; search a sorted matrix; diagonal; transpose; Sudoku",
    "No graph or DP signal, just a grid you must walk or rewrite. Find the index formula and keep boundaries.",
    "Spiral: four boundaries shrinking. Rotate 90: transpose then reverse rows. In-place flags: use the first row and column as markers. Sorted matrix II: start at top-right and step left or down.",
    "O(m*n) time, O(1) extra space for in-place",
    "Rotate clockwise or anticlockwise? In place required? Can the matrix be empty or non-square?",
    "Overwriting a cell before reading it. Forgetting that the first row/column need their own flag.")

add("array_tricks", "Array rearrangement, cyclic and in-place tricks", 2,
    "in place; O(1) extra space; missing number; first missing positive; duplicates in 1..n; rotate; sort colors; next permutation; move zeroes",
    "Values are in a known range 1..n, or you must rearrange without extra space: use the array itself as the hash.",
    "Cyclic placement: put value v at index v-1 with swaps, then scan for the first mismatch. Dutch flag: three pointers lo, mid, hi. Rotate: reverse whole, then both parts. Next permutation: find pivot from the right, swap, reverse the suffix.",
    "O(n) time, O(1) space",
    "May I mutate the input? Range of values? Return the array or just count?",
    "Infinite swap loop when duplicates exist (check nums[i] != nums[nums[i]-1]).")

add("string_sim", "String parsing and simulation", 3,
    "implement atoi; add binary / multiply strings; compress; roman; integer to words; zigzag; reverse words; count and say",
    "No clever pattern: the work is handling every edge case in order. Write a small state machine or digit-by-digit loop.",
    "Walk once with an index, keep sign / carry / count variables. For big-number arithmetic process from the right and carry. Reverse at the end if you built it backwards.",
    "O(n) time",
    "Leading and trailing spaces? Sign? Overflow range? Empty string? Uppercase and lowercase?",
    "Overflow (clamp to int range). Mutating a string in a loop in a language where strings are immutable.")

add("palindrome", "Palindromes and string matching", 3,
    "palindrome; longest palindromic substring; valid palindrome with one deletion; rotation; first occurrence of substring; anagram check",
    "Mirror symmetry: expand from each centre (2n-1 centres) or use two pointers from the ends.",
    "Expand around centre for substrings. Two pointers for validity (skip non-alphanumeric). Rotation check: s in t+t. Substring search: KMP or built-in, stating the cost.",
    "O(n^2) expand (O(n) with Manacher), O(n) two pointers",
    "Case and punctuation ignored? Return the substring or its length?",
    "Only expanding from odd centres and missing even-length palindromes.")

add("linked_list", "Linked list pointer manipulation", 4,
    "linked list; reverse; cycle; middle; merge; remove nth from end; reorder; copy with random pointer; palindrome list",
    "Only forward pointers and O(1) space: use a dummy head, slow and fast pointers, and rewire next pointers carefully.",
    "Dummy node before the head removes head special-cases. Fast/slow for middle and cycle (Floyd). Reverse by iterating prev/curr/next. k-group: reverse a block, reconnect, repeat.",
    "O(n) time, O(1) space",
    "Singly or doubly linked? May I modify the list? Empty list or single node? Cycle possible?",
    "Losing the next pointer before reassigning. Forgetting the dummy node when the head can be removed.")

add("stack", "Stack: matching and expression evaluation", 5,
    "valid parentheses; decode string; evaluate expression; remove adjacent duplicates; nested; undo; min stack; calculator; simplify path",
    "The latest unfinished thing must be resolved first (last in, first out): brackets, nesting, undo.",
    "Push opens or partial results, pop when you meet a closer or operator. Calculator: stack of numbers with sign, or stack of previous results on '('.",
    "O(n) time, O(n) space",
    "Only one bracket type? Spaces in the expression? Integer division rounding? Unary minus?",
    "Not checking for an empty stack before pop. Not flushing the last number at the end of the string.")

add("mono_stack", "Monotonic stack", 5,
    "next greater element; next smaller; daily temperatures; largest rectangle; sum of subarray minimums; trapping rain water; stock span; remove k digits",
    "For each element you need the nearest element to its left or right that is bigger or smaller.",
    "Keep a stack of indexes with values in monotone order. When the new value breaks the order, pop and resolve those indexes (their answer is the new index).",
    "O(n) time (each element pushed and popped once)",
    "Strictly greater or greater-or-equal? Circular array (loop twice with i % n)? Return values or distances?",
    "Using < where <= is required with duplicates. Forgetting to flush leftover stack items with a sentinel.")

add("mono_deque", "Monotonic deque (window maximum)", 5,
    "maximum in each sliding window; longest subarray with max-min limit; window with min and max both needed",
    "A window needs its current max or min quickly while it slides. A plain window variable cannot give that.",
    "Deque of indexes with decreasing values. Pop from the back while smaller than the new value, pop from the front when it leaves the window. Front is the max.",
    "O(n)",
    "Window size fixed or variable? Need both max and min (two deques)?",
    "Storing values instead of indexes, then not knowing when to expire the front.")

add("heap_topk", "Heap: top K and K-th element", 10,
    "k largest; k-th smallest; top k frequent; k closest points; sort by frequency; reorganize; task scheduler",
    "You need the best K of something, not a full sort. A heap of size K keeps only what matters.",
    "Min-heap of size K for K largest (pop when size exceeds K). Count with a map first for frequencies. Quickselect gives average O(n) when order does not matter.",
    "O(n log k) time, O(k) space",
    "Ties: how to break them (lexicographic for words)? K larger than n? Need sorted output?",
    "Using a max-heap of everything (O(n log n)). Python's heapq is a min-heap: negate for max.")

add("heap_two", "Heaps: scheduling, merging, two heaps", 10,
    "merge k sorted lists; running median; schedule by cost; hire K workers; most frequent next; always pick the best available",
    "You repeatedly need the current best among changing candidates, or the median of a growing stream.",
    "Merge k: heap of heads. Median: max-heap for the lower half and min-heap for the upper half, balanced to differ by at most one. Greedy scheduling: heap keyed on the ranking rule.",
    "O(n log k)",
    "Stream or batch? Even count median is the average of two? Duplicates?",
    "Forgetting to rebalance after every insert.")

add("tree_dfs", "Binary tree DFS (recursion)", 9,
    "binary tree; depth; diameter; path sum; symmetric; same tree; lowest common ancestor; subtree; balanced; max path sum",
    "The answer for a node is built from the answers of its children (post-order), or a value is passed down (pre-order).",
    "Define what the function returns for a subtree. Base case None. Combine left and right. If the best answer passes through the node (diameter, max path), update a global and return the one-sided value.",
    "O(n) time, O(h) space",
    "Can the tree be empty? Node values negative? Path must go root to leaf or anywhere? Edges or nodes counted for depth?",
    "Returning the answer through the node instead of the one-sided gain to the parent.")

add("tree_bfs", "Binary tree BFS and views", 9,
    "level order; zigzag; right side view; width; vertical order; minimum depth; nearest; infection spread",
    "The answer depends on levels or distance from a source: breadth-first with a queue.",
    "Queue of nodes; process len(queue) nodes per level. Width: carry position indexes (2*i, 2*i+1). Vertical order: BFS with (row, col) and sort by col, row, value. Spread from a node: convert the tree to a graph or track parents.",
    "O(n)",
    "Order inside a level? Left to right then reversed alternately? Return list of lists?",
    "Not freezing the level size before the inner loop.")

add("bst", "BST properties", 9,
    "binary search tree; validate; insert; kth smallest; convert sorted list/array to BST; recover; construct from preorder",
    "In-order traversal of a BST is sorted. Use ranges (low, high) when validating, not just parent comparisons.",
    "Validate: pass (low, high) bounds down. Build from sorted data: middle becomes root. Construct from preorder: use an upper bound while consuming the array.",
    "O(n)",
    "Duplicates allowed and on which side? Balanced result required?",
    "Comparing only with the parent (misses a violation two levels up).")

add("tree_build", "Tree construction and serialization", 9,
    "construct from preorder and inorder; serialize and deserialize; recover from traversal; create from descriptions",
    "You are given traversal orders or a description and must rebuild the shape.",
    "Preorder's first item is the root; find it in inorder (use a hash map index) to split left and right. Serialize with preorder and null markers.",
    "O(n) with a hash map of inorder indexes",
    "Duplicates in values (needed unique for inorder split)? Format of the serialized string?",
    "Searching inorder linearly each time (O(n^2)).")

add("grid_dfs", "Grid / graph DFS and BFS (components)", 12,
    "number of islands; connected components; flood fill; surrounded regions; reachability; provinces; clone graph; cycle in grid",
    "Count or mark connected regions in a grid or graph. Visit each cell once, flood from unvisited starts.",
    "For each unvisited land cell: count += 1 and DFS/BFS to mark all neighbours. Border-based problems (surrounded, Pacific/Atlantic): start from the border and mark what is reachable.",
    "O(V + E) = O(m*n) for a grid",
    "4 or 8 directions? May I mutate the grid to mark visited? Wrap-around?",
    "Recursion depth on large grids (use an explicit stack). Not marking visited when pushing, causing duplicates.")

add("bfs_short", "BFS shortest path (unweighted) and multi-source", 12,
    "minimum number of steps; shortest transformation; word ladder; open the lock; rotting oranges; minimum jumps; all nodes at distance k",
    "Every move costs 1 and you want the fewest moves: BFS, level by level. Multiple starts: push all of them first.",
    "State = node (or word, or lock code). Queue with distance. Generate neighbours, skip visited. Rotting oranges: all rotten as the initial queue. Distance K in tree: add parent links, then BFS.",
    "O(states * moves per state)",
    "Is the state just the position, or position + extra (keys, fuel)? Unreachable returns -1?",
    "Using DFS for shortest path. Forgetting the visited set and looping forever.")

add("topo", "Topological sort", 13,
    "prerequisites; course schedule; order tasks with dependencies; build order; detect a cycle in a directed graph; recipes; parallel courses",
    "Directed dependencies and you need a valid order, or must detect that no order exists.",
    "Kahn: indegree array, queue of zero-indegree nodes, pop, decrement neighbours. If processed count < n there is a cycle. Longest path in a DAG (parallel courses): DP along topo order.",
    "O(V + E)",
    "Return any valid order or just feasibility? Multiple edges?",
    "Reversing the edge direction. Not building nodes that have no edges.")

add("dsu", "Union-Find (disjoint set)", 13,
    "connect components; merge accounts; are two nodes connected; number of islands II; redundant connection; make network connected",
    "Groups merge over time and you ask 'are they in the same group' or 'how many groups'. Union-Find beats repeated DFS.",
    "parent[] with path compression, union by size. union(a, b) for each edge; count components by decrementing on a successful union. Accounts merge: union by shared email.",
    "O(alpha(n)) per operation",
    "Online edges (use DSU) or static graph (DFS is fine)? Need group members too?",
    "Forgetting path compression; counting components after the fact incorrectly.")

add("shortest_w", "Weighted shortest path and spanning tree", 13,
    "cheapest flights; network delay; minimum cost to connect all points; weights on edges; at most k stops; minimum spanning tree",
    "Edges have costs. Non-negative: Dijkstra with a heap. At most K edges: Bellman-Ford with K rounds. Connect everything cheaply: MST (Kruskal with DSU, or Prim).",
    "Dijkstra: heap of (dist, node), skip stale entries. Bellman-Ford: relax all edges K+1 times using a copy of the previous round.",
    "O(E log V) Dijkstra, O(K*E) Bellman-Ford",
    "Negative weights? Directed or undirected? Dense (Prim) or sparse (Kruskal)?",
    "Using BFS on weighted edges. Updating in place in Bellman-Ford and using more than K edges.")

add("backtrack", "Backtracking (subsets, permutations, combinations)", 7,
    "all subsets; all permutations; combinations that sum to; generate all valid; N-Queens; word search; Sudoku; partition into palindromes",
    "The question asks for ALL solutions or the answer is a choice sequence you can undo.",
    "choose, recurse, un-choose. Subsets: include or skip. Permutations: used[] or swap. Combinations with duplicates: sort and skip equal siblings (i > start and a[i] == a[i-1]). Prune early.",
    "Exponential: O(2^n) subsets, O(n!) permutations",
    "Duplicates in input? Reuse allowed? Return all or count? Order inside each answer matters?",
    "Appending the same list object (copy it). Not skipping duplicate siblings.")

add("dp_1d", "DP: one dimension (linear)", 15,
    "number of ways; climbing stairs; house robber; maximum subarray; best time to buy and sell; Fibonacci; min cost; decode ways",
    "Choice at step i depends on a few earlier steps. Count ways or best value over a line.",
    "State: dp[i] = best answer for the first i items. Transition from dp[i-1], dp[i-2]. Compress to two variables when only the last two are used. Kadane: best ending here = max(x, best+x).",
    "O(n) time, O(1) space after compression",
    "Circular (house robber II: run twice)? Return the value or the choice path?",
    "Writing the recurrence before defining what dp[i] means.")

add("dp_grid", "DP on a grid", 15,
    "unique paths; minimum path sum; falling path; triangle; dungeon; cherry pickup; maximal square or rectangle",
    "Move only right or down (or three directions), minimise or count. dp[r][c] depends on neighbours already computed.",
    "dp[r][c] = cost + min/sum(dp[r-1][c], dp[r][c-1]). Roll the array to one row. Dungeon: go backward from the goal. Cherry Pickup: two walkers at the same time.",
    "O(m*n)",
    "Obstacles? Start and end fixed? Return value only?",
    "Wrong direction (dungeon must be solved backwards).")

add("dp_knap", "DP: knapsack, subset sum, coin change", 15,
    "can we make exactly this sum; fewest coins; number of ways to make; partition equal subset; target sum; unbounded vs 0/1",
    "Choose items to hit a target or fill a capacity. Unlimited use: unbounded. Each once: 0/1.",
    "dp[s] = reachable or best for sum s. 0/1: loop sum DOWNWARDS. Unbounded: loop sum UPWARDS. Count combinations: items outer loop; count permutations: sum outer loop.",
    "O(n * target)",
    "Order matters (permutations) or not (combinations)? Reuse allowed?",
    "Iterating the sum in the wrong direction. Loop order for combinations vs permutations.")

add("dp_seq", "DP on sequences: LIS, LCS, edit distance, partition", 16,
    "longest increasing subsequence; longest common subsequence; edit distance; interleaving string; regular expression; wildcard; word break; palindrome partitioning",
    "Two strings (or one string vs itself) and you compare prefixes: dp[i][j] for prefixes of length i and j.",
    "Match: dp[i-1][j-1]+1. Else max of skipping one side. Edit distance: min(insert, delete, replace). LIS: patience sorting with binary search gives O(n log n). Word break: dp[i] = any j < i with dp[j] and word(j..i).",
    "O(n*m); LIS O(n log n)",
    "Subsequence (gaps allowed) or substring (contiguous)? Return length or the sequence?",
    "Confusing subsequence with substring. Off-by-one between prefix length and index.")

add("dp_adv", "DP: intervals, bitmask, digits, hard states", 16,
    "burst balloons; minimum cost to merge; allocate mailboxes; split array; count numbers in range; state includes a mask; stack cuboids",
    "Interval DP when the last or first action splits the range. Digit DP when counting numbers up to N by a digit property. Bitmask when n <= 20.",
    "Interval: dp[l][r] = best over split k. Digit DP: position, tight flag, state. Bitmask: dp[mask]. Always write the state definition in one sentence first.",
    "O(n^3) interval, O(2^n * n) bitmask",
    "Constraints (n small means bitmask or n^3)? Modulo needed?",
    "Choosing the FIRST action instead of the LAST in interval DP.")

add("greedy", "Greedy (local best choice)", 14,
    "maximum or minimum with a simple rule; jump game; gas station; candy; partition labels; boats; assign; can we reach; sell diminishing; fewest operations",
    "A local rule seems obviously safe and you can argue by exchange: swapping any other choice never helps.",
    "Sort by the right key, then one pass. Jump game: track furthest reach. Gas station: reset start when the tank goes negative. Prove or test against small brute force before trusting it.",
    "Usually O(n log n) for the sort, O(n) after",
    "Is a counter-example easy to find? If yes switch to DP.",
    "Trusting greedy without a counter-example check (coin change with arbitrary coins is DP).")

add("design", "Data structure design (LRU, LFU, stores)", 18,
    "design a class; implement with O(1) get and put; cache; rate limiter; key-value store with time; task manager; authentication manager; HashMap; queue using stacks",
    "A class with several operations, each with a stated cost. Pick structures that give each operation its cost.",
    "LRU: hash map + doubly linked list (move to front on access). LFU: map key to node plus map freq to ordered list plus min_freq. Time-based map: per-key list with binary search. Rate limiter: map of last timestamp or a sliding queue.",
    "O(1) per operation for LRU/LFU",
    "Capacity? Thread safety? Behaviour on ties? What does get return when missing?",
    "Updating the map but not the list (or the reverse) on eviction.")

add("trie", "Trie / prefix structures", 11,
    "prefix; autocomplete; add and search words with wildcards; word search II; longest common prefix across many; search suggestions",
    "Many words and many prefix queries: a trie shares prefixes so each query costs the query length.",
    "Node = children map + end flag. Insert and walk. Word Search II: build a trie of the words and DFS the grid once, pruning when the prefix is not in the trie.",
    "O(total characters)",
    "Alphabet size? Case? Wildcard '.' (DFS through children)?",
    "Not pruning found words in Word Search II (repeated work).")

add("bits", "Bit manipulation", 8,
    "single number; appears twice; without extra space; XOR; sum without plus; reverse bits; count set bits; power of two; subset by mask",
    "'Everything appears twice except one' or you may not use + / arithmetic: XOR cancels pairs; AND with n-1 clears the lowest set bit.",
    "XOR all for the single number. Single Number III: XOR, split by the lowest set bit. Sum without plus: carry = (a&b)<<1, xor for sum, loop. Count bits: n &= n-1.",
    "O(n) time, O(1) space",
    "32 or 64 bit? Negative numbers (in Python mask with 0xFFFFFFFF)?",
    "Sign handling and infinite loops with negatives in Python.")

add("math", "Number theory and math tricks", 8,
    "primes; sqrt; power; divide without operator; roman; digits; happy number; excel column; kth factor; clock angle; palindrome number",
    "Arithmetic with limits, or a formula replaces simulation.",
    "Sieve of Eratosthenes for primes. Fast power by squaring. Newton or binary search for sqrt. Cycle detection (Floyd) for happy number. Check overflow before each step.",
    "Depends: sieve O(n log log n), fast power O(log n)",
    "Integer range? Negative inputs? Rounding direction?",
    "Overflow in intermediate products. Using floats for exact integer results.")

add("sorting", "Custom sorting and counting sort", 6,
    "arrange to form the largest number; sort by frequency; sort by custom rule; maximum gap; sort the people; merge sorted arrays",
    "The order is defined by a rule, not by value. Define a comparator or a key, or count when values have a small range.",
    "Comparator: a before b if a+b > b+a (Largest Number). Bucket sort for frequencies. Merge sorted arrays from the back to avoid shifts.",
    "O(n log n) comparison, O(n) counting",
    "Stable sort needed? Ties?",
    "Comparator that is not a strict weak ordering. Leading zeros in Largest Number.")

add("sql", "SQL (database questions)", 2,
    "write a query; table; join; group by; having; window function; second highest; duplicate rows; consecutive; rank",
    "The prompt gives table schemas. Identify the grain (one row per what), then join, filter, group.",
    "Second highest: DISTINCT + OFFSET or a subquery with MAX. Duplicates: GROUP BY ... HAVING COUNT(*) > 1. Consecutive: self-join or LAG/ROW_NUMBER. Always handle NULL and ties.",
    "n/a (state index use if asked)",
    "NULL when no row exists? Ties count once or all? Date range inclusive?",
    "INNER JOIN dropping rows that should show as zero (use LEFT JOIN).")

add("advanced", "Advanced / contest style (state design first)", 17,
    "very recent contest problems; constraints up to 1e5 with queries; combine two ideas",
    "No standard template. Decompose: sort or prefix first, then binary search, heap, or DP over a small state. Write the brute force, then name the repeated work.",
    "1) Brute force and its complexity. 2) What is recomputed? 3) Which structure removes it (prefix, heap, binary search, segment tree)? 4) Dry run on the sample.",
    "Aim for O(n log n)",
    "Constraints decide the approach: n <= 20 bitmask, n <= 1e5 needs n log n.",
    "Jumping to code before checking the constraints.")
