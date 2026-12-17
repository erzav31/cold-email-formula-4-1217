import os

ENTRY = """SUBJECT (pick 1):
1. {{first_name}}, quick idea for {{company}}
2. {{company}} + {{pain_in_3_words}}?
3. Saw {{trigger}} - worth a look?
4. 15 min to cut {{metric}} by {{%}}?

Hi {{first_name}} - saw {{trigger: launch/hiring/post}} at {{company}}. Most {{role}}s say {{pain}} eats {{hours_or_$}}/week once {{growth_trigger}} hits.

We help teams like {{similar_company}} {{outcome}} with {{product}}: {{proof, e.g. cut X 32% in 30 days, no new headcount}}. No rip-and-replace - live in {{timeframe}}, works with {{tool_they_use}}.

Open to a 15-min look Tue or Thu morning? Reply "send" and I'll share a 2-min teardown for {{company}} - no deck, and no pitch call unless you ask.

- {{your_name}}, {{title}}
P.S. Wrong person? Tell me who owns {{pain}} and I'll close the loop.

FOLLOW-UP (day 3, same thread):
{{first_name}}, floating this up - worth sending that 2-min teardown for {{company}}? A yes/no is plenty; no reply and I'll assume timing's off and stop. - {{your_name}}"""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
print(len(ENTRY))
