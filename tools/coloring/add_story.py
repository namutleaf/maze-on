"""python3 add_story.py page.json key name — put a page into STORY_PICS in index.html (replaces the same key)."""
import sys, json, re, os
src, key, name = sys.argv[1:4]
j = json.load(open(src))
html = os.path.join(os.path.dirname(__file__), '..', '..', 'index.html')
s = open(html).read()
entry = "{ key: '%s', name: '%s', seeds: %s,\n    d: '%s' }" % (key, name, json.dumps(j['seeds'], separators=(',', ':')), j['d'])
pat = re.compile(r"\{ key: '%s', name: '[^']*', seeds: \[\[.*?\]\],\n    d: '[^']*' \}" % re.escape(key), re.S)
if pat.search(s):
    s = pat.sub(lambda m: entry, s, count=1)
else:
    end = "' }\n];\nconst COLOR_TIERS"
    assert s.count(end) == 1, 'STORY_PICS end not found'
    s = s.replace(end, "' },\n  " + entry + "\n];\nconst COLOR_TIERS")
open(html, 'w').write(s)
print('ok', key)
