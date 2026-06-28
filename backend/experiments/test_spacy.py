from backend.services.weak_verb_analyzer import analyze_weak_verbs

text = """
Worked on Java backend development.
Helped build REST APIs.
Assisted the team in React development.
Responsible for database management.
Participated in testing.
Supported deployment.
"""

result = analyze_weak_verbs(text)

print("=" * 80)
print("WEAK VERB ANALYSIS")
print("=" * 80)

print("Weak Verbs Found:", result["count"])

for item in result["suggestions"]:
    print(f"{item['replace']}  ->  {item['with']}")