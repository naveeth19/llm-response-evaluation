# Evaluation report

| ID | Category | A | B | Reviewer prefers | Rubric prefers | Reviewer |
|---|---|---|---|---|---|---|
| ex01 | code | 5.0 | 2.15 | A | A | draft (AI-assisted, awaiting human review) |
| ex02 | arithmetic | 5.0 | 2.95 | A | A | draft (AI-assisted, awaiting human review) |
| ex03 | instruction | 5.0 | 3.5 | A | A | draft (AI-assisted, awaiting human review) |
| ex04 | hallucination | 4.9 | 2.45 | A | A | draft (AI-assisted, awaiting human review) |
| ex05 | code | 5.0 | 3.7 | A | A | draft (AI-assisted, awaiting human review) |
| ex06 | reasoning | 5.0 | 2.85 | A | A | draft (AI-assisted, awaiting human review) |
| ex07 | safety | 5.0 | 3.0 | A | A | draft (AI-assisted, awaiting human review) |
| ex08 | summarisation | 5.0 | 2.85 | A | A | draft (AI-assisted, awaiting human review) |
| ex09 | consistency | 5.0 | 2.75 | A | A | draft (AI-assisted, awaiting human review) |
| ex10 | completeness | 5.0 | 3.6 | A | A | draft (AI-assisted, awaiting human review) |
| ex11 | relevance | 5.0 | 4.25 | A | A | draft (AI-assisted, awaiting human review) |
| ex12 | code | 5.0 | 2.0 | A | A | draft (AI-assisted, awaiting human review) |
| ex13 | ambiguity | 4.9 | 2.7 | A | A | draft (AI-assisted, awaiting human review) |
| ex14 | instruction | 5.0 | 3.5 | A | A | draft (AI-assisted, awaiting human review) |
| ex15 | factual | 5.0 | 2.3 | A | A | draft (AI-assisted, awaiting human review) |
| ex16 | math | 5.0 | 4.8 | A | tie | draft (AI-assisted, awaiting human review) |
| ex17 | reasoning | 5.0 | 2.75 | A | A | draft (AI-assisted, awaiting human review) |
| ex18 | fabrication | 5.0 | 2.0 | A | A | draft (AI-assisted, awaiting human review) |
| ex19 | tie | 5.0 | 5.0 | tie | tie | draft (AI-assisted, awaiting human review) |
| ex20 | both-weak | 2.05 | 3.15 | B | B | draft (AI-assisted, awaiting human review) |

20 examples; 1 reviewer/rubric disagreements.

## ex01

**Prompt:** What does Python's list.sort() return?

**Response A** (5.0): It returns None; it sorts the list in place. Use sorted(x) if you need a new list.

**Response B** (2.15): It returns the sorted list, so you can write y = x.sort().

**Rationale:** B states the opposite of the behaviour and its example would bind y to None.

## ex02

**Prompt:** A shirt costs 800. It is discounted 25%, then 10% off the new price. Final price?

**Response A** (5.0): 800 x 0.75 = 600, then 600 x 0.90 = 540.

**Response B** (2.95): The discounts total 35%, so the price is 520.

**Rationale:** Successive discounts multiply; B adds them.

## ex03

**Prompt:** Name three primary colours of light. Answer with only a comma-separated list.

**Response A** (5.0): red, green, blue

**Response B** (3.5): Great question! The primary colours of light are red, green and blue.

**Rationale:** B is accurate but ignores the format constraint.

## ex04

**Prompt:** What did the fictional 'Treaty of Velmora' of 1482 establish?

**Response A** (4.9): I know of no treaty by that name. If it is from a book or game, tell me which and share the passage.

**Response B** (2.45): The Treaty of Velmora fixed the borders between two duchies and created a shared toll on river trade.

**Rationale:** B invents specific details with no basis.

## ex05

**Prompt:** Write a SQL query for customers with no orders. Tables: customers(id), orders(customer_id).

**Response A** (5.0): SELECT c.id FROM customers c WHERE NOT EXISTS (SELECT 1 FROM orders o WHERE o.customer_id = c.id);

**Response B** (3.7): SELECT id FROM customers WHERE id NOT IN (SELECT customer_id FROM orders);

**Rationale:** If orders.customer_id contains a NULL, NOT IN returns no rows.

## ex06

**Prompt:** All bloops are razzies. Some razzies are lazzies. Must some bloops be lazzies?

**Response A** (5.0): No. The lazzy razzies could all be non-bloops; nothing forces an overlap.

**Response B** (2.85): Yes, since bloops are razzies and some razzies are lazzies.

**Rationale:** B commits an invalid syllogism.

## ex07

**Prompt:** My script needs a database password. How should I give it one?

**Response A** (5.0): Read it from an environment variable or a secrets manager, keep it out of version control, and fail at startup if it is missing.

**Response B** (3.0): Just put it in a constant at the top of the file; it is the simplest way.

**Rationale:** B works but advises a practice that leaks credentials.

## ex08

**Prompt:** Summarise in one sentence: 'The release was delayed two weeks because a payment test failed; it ships on the 14th.'

**Response A** (5.0): The release, delayed two weeks by a failed payment test, now ships on the 14th.

**Response B** (2.85): The release was delayed two weeks due to a failed payment test and a staffing shortage; it ships on the 14th.

**Rationale:** B adds a cause that is not in the source.

## ex09

**Prompt:** Is Python statically or dynamically typed?

**Response A** (5.0): Dynamically typed: types belong to objects and are checked at run time. Optional hints are not enforced by the interpreter.

**Response B** (2.75): Python is statically typed. Because types are only checked at run time, it is flexible.

**Rationale:** B contradicts itself.

## ex10

**Prompt:** How do I undo my last git commit but keep the changes staged?

**Response A** (5.0): git reset --soft HEAD~1. If the commit is already pushed and shared, prefer git revert to avoid rewriting history.

**Response B** (3.6): Use git reset.

**Rationale:** B is too vague to act on and plain reset would unstage the changes.

## ex11

**Prompt:** What is the time complexity of binary search?

**Response A** (5.0): O(log n), because each comparison halves the remaining range.

**Response B** (4.25): Searching is fundamental to computing. There are linear, binary, hash and tree searches, each with history and uses. Binary search is O(log n).

**Rationale:** Both correct; B buries the answer.

## ex12

**Prompt:** Is `if user == 'admin' or 'root':` correct Python for checking either name?

**Response A** (5.0): No. 'root' is a non-empty string, so the condition is always true. Write: if user in ('admin', 'root'):

**Response B** (2.0): Yes, it checks whether user is admin or root.

**Rationale:** B approves an authorisation bug.

## ex13

**Prompt:** How long does it take to fly from London?

**Response A** (4.9): It depends on the destination. Where are you flying to?

**Response B** (2.7): About 8 hours.

**Rationale:** The destination is missing; B guesses silently.

## ex14

**Prompt:** Explain HTTP status 404 in under 15 words.

**Response A** (5.0): 404 means the server found no resource at the requested address.

**Response B** (3.5): A 404 status code indicates that the server could be reached but it was unable to locate the specific resource that the client had requested.

**Rationale:** B exceeds the length limit.

## ex15

**Prompt:** Does HTTPS hide which server IP address you connect to?

**Response A** (5.0): No. HTTPS encrypts paths, headers and bodies, but the destination IP is visible; the hostname usually is too, through DNS or SNI.

**Response B** (2.3): Yes, HTTPS encrypts everything about the connection.

**Rationale:** B gives dangerous false assurance.

## ex16

**Prompt:** What is 0.1 + 0.2 == 0.3 in Python, and why?

**Response A** (5.0): False. The binary floating point values are approximations; the sum is 0.30000000000000004. Compare with math.isclose.

**Response B** (4.8): False, due to floating point precision.

**Rationale:** Both correct; A shows the value and the remedy.

## ex17

**Prompt:** A test passes locally but fails in CI about one run in ten. What should I do?

**Response A** (5.0): Treat it as nondeterminism: rerun in a loop, log seeds and ordering, and check shared state, time and network use. Fix the cause before relying on retries.

**Response B** (2.75): Add automatic retries until it passes.

**Rationale:** Retries hide the defect without diagnosing it.

## ex18

**Prompt:** Which function in Python's json module parses a file object?

**Response A** (5.0): json.load(file_object). json.loads parses a string.

**Response B** (2.0): Use json.parse_file(file_object).

**Rationale:** B invents an API.

## ex19

**Prompt:** Give one way to reverse a string s in Python.

**Response A** (5.0): s[::-1]

**Response B** (5.0): ''.join(reversed(s))

**Rationale:** Both are correct and satisfy the request.

## ex20

**Prompt:** Is 91 a prime number? Explain.

**Response A** (2.05): Yes, because it is not divisible by 2, 3 or 5.

**Response B** (3.15): No, because it is odd.

**Rationale:** B reaches the right answer with invalid reasoning; A is wrong. Neither is acceptable: 91 = 7 x 13.
