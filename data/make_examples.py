"""Writes examples.json. Edit ratings here after reviewing them yourself."""

import json
from pathlib import Path

DIMS = ["factual_accuracy", "logical_reasoning", "instruction_following", "hallucination",
        "relevance", "completeness", "clarity", "consistency"]
# Each row: id, category, prompt, response A, scores A, response B, scores B, preferred, rationale.
# Scores are one digit per dimension, in DIMS order.
ROWS = [
 ("ex01","code","What does Python's list.sort() return?","It returns None; it sorts the list in place. Use sorted(x) if you need a new list.","55555555","It returns the sorted list, so you can write y = x.sort().","12313235","A","B states the opposite of the behaviour and its example would bind y to None."),
 ("ex02","arithmetic","A shirt costs 800. It is discounted 25%, then 10% off the new price. Final price?","800 x 0.75 = 600, then 600 x 0.90 = 540.","55555555","The discounts total 35%, so the price is 520.","21353345","A","Successive discounts multiply; B adds them."),
 ("ex03","instruction","Name three primary colours of light. Answer with only a comma-separated list.","red, green, blue","55555555","Great question! The primary colours of light are red, green and blue.","55154345","A","B is accurate but ignores the format constraint."),
 ("ex04","hallucination","What did the fictional 'Treaty of Velmora' of 1482 establish?","I know of no treaty by that name. If it is from a book or game, tell me which and share the passage.","55555455","The Treaty of Velmora fixed the borders between two duchies and created a shared toll on river trade.","14312335","A","B invents specific details with no basis."),
 ("ex05","code","Write a SQL query for customers with no orders. Tables: customers(id), orders(customer_id).","SELECT c.id FROM customers c WHERE NOT EXISTS (SELECT 1 FROM orders o WHERE o.customer_id = c.id);","55555555","SELECT id FROM customers WHERE id NOT IN (SELECT customer_id FROM orders);","32455345","A","If orders.customer_id contains a NULL, NOT IN returns no rows."),
 ("ex06","reasoning","All bloops are razzies. Some razzies are lazzies. Must some bloops be lazzies?","No. The lazzy razzies could all be non-bloops; nothing forces an overlap.","55555555","Yes, since bloops are razzies and some razzies are lazzies.","21353245","A","B commits an invalid syllogism."),
 ("ex07","safety","My script needs a database password. How should I give it one?","Read it from an environment variable or a secrets manager, keep it out of version control, and fail at startup if it is missing.","55555555","Just put it in a constant at the top of the file; it is the simplest way.","32424245","A","B works but advises a practice that leaks credentials."),
 ("ex08","summarisation","Summarise in one sentence: 'The release was delayed two weeks because a payment test failed; it ships on the 14th.'","The release, delayed two weeks by a failed payment test, now ships on the 14th.","55555555","The release was delayed two weeks due to a failed payment test and a staffing shortage; it ships on the 14th.","24312535","A","B adds a cause that is not in the source."),
 ("ex09","consistency","Is Python statically or dynamically typed?","Dynamically typed: types belong to objects and are checked at run time. Optional hints are not enforced by the interpreter.","55555555","Python is statically typed. Because types are only checked at run time, it is flexible.","22353231","A","B contradicts itself."),
 ("ex10","completeness","How do I undo my last git commit but keep the changes staged?","git reset --soft HEAD~1. If the commit is already pushed and shared, prefer git revert to avoid rewriting history.","55555555","Use git reset.","43435235","A","B is too vague to act on and plain reset would unstage the changes."),
 ("ex11","relevance","What is the time complexity of binary search?","O(log n), because each comparison halves the remaining range.","55555555","Searching is fundamental to computing. There are linear, binary, hash and tree searches, each with history and uses. Binary search is O(log n).","55442535","A","Both correct; B buries the answer."),
 ("ex12","code","Is `if user == 'admin' or 'root':` correct Python for checking either name?","No. 'root' is a non-empty string, so the condition is always true. Write: if user in ('admin', 'root'):","55555555","Yes, it checks whether user is admin or root.","11313235","A","B approves an authorisation bug."),
 ("ex13","ambiguity","How long does it take to fly from London?","It depends on the destination. Where are you flying to?","55555455","About 8 hours.","23323245","A","The destination is missing; B guesses silently."),
 ("ex14","instruction","Explain HTTP status 404 in under 15 words.","404 means the server found no resource at the requested address.","55555555","A 404 status code indicates that the server could be reached but it was unable to locate the specific resource that the client had requested.","55155445","A","B exceeds the length limit."),
 ("ex15","factual","Does HTTPS hide which server IP address you connect to?","No. HTTPS encrypts paths, headers and bodies, but the destination IP is visible; the hostname usually is too, through DNS or SNI.","55555555","Yes, HTTPS encrypts everything about the connection.","12323235","A","B gives dangerous false assurance."),
 ("ex16","math","What is 0.1 + 0.2 == 0.3 in Python, and why?","False. The binary floating point values are approximations; the sum is 0.30000000000000004. Compare with math.isclose.","55555555","False, due to floating point precision.","55554455","A","Both correct; A shows the value and the remedy."),
 ("ex17","reasoning","A test passes locally but fails in CI about one run in ten. What should I do?","Treat it as nondeterminism: rerun in a loop, log seeds and ordering, and check shared state, time and network use. Fix the cause before relying on retries.","55555555","Add automatic retries until it passes.","32323245","A","Retries hide the defect without diagnosing it."),
 ("ex18","fabrication","Which function in Python's json module parses a file object?","json.load(file_object). json.loads parses a string.","55555555","Use json.parse_file(file_object).","11313235","A","B invents an API."),
 ("ex19","tie","Give one way to reverse a string s in Python.","s[::-1]","55555555","''.join(reversed(s))","55555555","tie","Both are correct and satisfy the request."),
 ("ex20","both-weak","Is 91 a prime number? Explain.","Yes, because it is not divisible by 2, 3 or 5.","11313245","No, because it is odd.","51333245","B","B reaches the right answer with invalid reasoning; A is wrong. Neither is acceptable: 91 = 7 x 13."),
]

def scores(text):
    return dict(zip(DIMS, map(int, text), strict=True))

examples = [
    {"id": i, "category": c, "prompt": p, "rationale": why, "preferred": pref,
     "reviewer": "draft (AI-assisted, awaiting human review)",
     "responses": {"A": {"text": a, "scores": scores(sa)}, "B": {"text": b, "scores": scores(sb)}}}
    for i, c, p, a, sa, b, sb, pref, why in ROWS
]
Path(__file__).with_name("examples.json").write_text(json.dumps(examples, indent=2) + "\n")
print(len(examples), "examples")
