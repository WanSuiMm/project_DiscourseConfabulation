"""Verify that early packets agree with the locked, final allocation and release the last blind answer."""
from build import items, check, keep, jl
from pack import P,pack

pack(1)
folder=P/"R7"
first=items(folder/"part1.jsonl")
full=items(folder/"in.jsonl")
check(len(first)==17 and all(x in full for x in first),"first part mismatch")
deferred=[x for x in full if x not in first]
check(len(deferred)==1,"remaining item")
keep(folder/"part2.jsonl",jl(deferred))
