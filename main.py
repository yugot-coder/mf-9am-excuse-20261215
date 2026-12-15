import os

ENTRY = "I joined the 9 AM call at 8:59, sat in 'waiting for host,' made coffee, and returned as the meeting's only casualty."

os.makedirs('/output', exist_ok=True)
with open('/output/entry.txt','w',encoding='utf-8') as fh:
    fh.write(ENTRY)
