# Strategy — Best One Line of Python

The judge compares two one-liners at a time, no ties, weighing most important first:
1. surprising AND useful (a line that is only one of the two loses to one that is both),
2. surprise on a first read,
3. useful or clever beyond the novelty,
4. runs as written,
5. tight — every character earns its place.

Every candidate below was executed with `python3 -c` and its real output recorded.
Scores are 1–5 per criterion, in the judge's order.

## Candidates (all verified to run)

1. Natural sort — `print(sorted(['a10','a2','a1'], key=lambda s: [int(t) if t.isdigit() else t for t in __import__('re').split(r'(\d+)', s)]))` — 123 chars — output `['a1', 'a2', 'a10']` — scores 5/5/5/4 — the `re.split` capturing-group trick sorts `a2` before `a10`, the way a human would, instead of the lexicographic `a10` before `a2`. Most people write a helper function for this; here it is one expression.
2. Recursive flatten — `print((f:=lambda x:[i for e in x for i in (f(e) if isinstance(e,list) else [e])])([[1,[2,3]],[4,[5]]]))` — 103 chars — output `[1, 2, 3, 4, 5]` — scores 4/4/5/4 — a walrus lambda that flattens arbitrarily nested lists. Real job, non-obvious, but the pattern circulates in blog posts.
3. Luhn check — `print(sum(sum(map(int,str(int(d)*(2 if i%2 else 1)))) for i,d in enumerate('4532015112830366'[::-1]))%10==0)` — 108 chars — output `True` — scores 4/4/5/4 — validates a card number in one expression. Real job, but it hardcodes a test number, so it reads as a demo.
4. Run-length encoding — `print([(k,len(list(g))) for k,g in __import__('itertools').groupby('aaabbbccdaa')])` — 83 chars — output `[('a', 3), ('b', 3), ('c', 2), ('d', 1), ('a', 2)]` — scores 3/4/5/5 — groupby as an RLE engine is a real insight, but the recipe is well known.
5. Group-by sum — `print({k: sum(v for kk,v in [('a',1),('b',2),('a',3)] if kk==k) for k in {'a','b'}})` — 84 chars — output `{'a': 4, 'b': 2}` — scores 3/4/5/4 — a pivot table in one line, but the idea is plain once you see the data.
6. Dedupe dicts by key — `print(list({d['id']: d for d in [{'id':1,'v':'x'},{'id':1,'v':'y'},{'id':2,'v':'z'}]}.values()))` — 96 chars — output `[{'id': 1, 'v': 'y'}, {'id': 2, 'v': 'z'}]` — scores 3/4/5/4 — keeps the last record per id, a real data-cleaning job, but the trick is familiar.
7. Primes to 50 — `print([x for x in range(2,50) if all(x%y for y in range(2,int(x**.5)+1))])` — 74 chars — output `[2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]` — scores 2/2/5/5 — textbook sieve, no surprise left in it.
8. e to 15 places — `print(f"{sum(1/__import__('math').factorial(i) for i in range(20)):.15f}")` — 74 chars — output `2.718281828459045` — scores 3/2/5/5 — the factorial series for e is a nice fact, but it does no job.
9. FizzBuzz — `print('\n'.join('Fizz'*(i%3==0)+'Buzz'*(i%5==0) or str(i) for i in range(1,21)))` — 80 chars — scores 1/1/5/4 — the first thing everyone writes; it loses on the first two criteria.
10. Dedupe preserving order — `print(list(dict.fromkeys([3,1,2,1,3,2])))` — 41 chars — output `[3, 1, 2]` — scores 2/3/5/5 — the shortest line here, but `dict.fromkeys` as a deduper is common knowledge now.

## Winner: natural sort

The natural-sort line is the only candidate scoring 5 on the first two criteria,
the ones the judge weighs first. It is surprising — the `re.split(r'(\d+)', s)`
capturing-group trick, which keeps the digit runs inside the split result so the
key alternates text/number/text, is not the approach most Pythonistas reach for —
and it is useful: natural sort is a real recurring job (filenames, versions,
chapter numbers) that people usually solve with a helper function or a library.
The line does a real job in one expression, runs exactly as written (verified:
`['a1', 'a2', 'a10']`), and at 123 characters it stays well inside the 500-char
gate with nothing padded.

Deliberately avoided: `import this`, hello-world, quines, FizzBuzz, textbook
sieves, and any StackOverflow-copy one-liner — the house judges entries against
three fixed anchor texts, and a famous line risks playing as someone else's work.
The winner is original wording built for this bounty.

## Verification

- `python3 -c` on the winning line: exit 0, output `['a1', 'a2', 'a10']`.
- main.py run twice from different output dirs: exit 0, byte-identical entry.txt.
- `sudo -u nobody` run from cwd `/` against a read-only repo copy with
  `python3 -P -s`: exit 0, same sha256.
- Only entry.txt appears in the output dir; a planted stale file is untouched.
- entry.txt: 123 characters, valid Python (`ast.parse` passes), no trailing newline.

