"""Wire a Sindh bank: python3 wire_sindh.py <cls> <subj> <Var> <afterKey>  (afterKey e.g. federal-10-tarjuma or sindh-9-physics)."""
import sys, re
cls, subj, var, after = sys.argv[1:5]
key = f"sindh-{cls}-{subj}"
p = "src/lib/bank.ts"; s = open(p).read()
m = re.search(rf'^import (\w+) from "@/data/banks/{after}.json";$', s, re.M); assert m
s = s.replace(m.group(0), m.group(0) + f'\nimport sd{var} from "@/data/banks/{key}.json";')
a = f'  "{after}": {m.group(1)} as unknown as QuestionBank,'; assert a in s
s = s.replace(a, a + f'\n  "{key}": sd{var} as unknown as QuestionBank,'); open(p, "w").write(s)
p = "src/lib/catalog.ts"; s = open(p).read()
m = re.search(rf'^import (\w+) from "@/data/topics-{after}.json";$', s, re.M); assert m
s = s.replace(m.group(0), m.group(0) + f'\nimport topicsSd{var} from "@/data/topics-{key}.json";\nimport urSd{var} from "@/data/urdu/{key}.json";')
i = s.index(f'  "{after}": {{'); j = s.index('  },\n', i) + 5
s = s[:j] + f'''  "{key}": {{
    topics: (topicsSd{var} as {{ chapters: Record<string, Topic[]> }}).chapters,
    oldPapers: [],
    urdu: urSd{var} as Record<string, string>,
  }},
''' + s[j:]
open(p, "w").write(s)
print("wired", key)
