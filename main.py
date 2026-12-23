import os

ENTRY = """DIY Santal 33-Inspired Perfume, Beginner Recipe (100 g batch)
Ingredients (grams, total = exactly 100.0 g):
- 78.0 g alcohol carrier (perfume-grade ethanol)
- 8.0 g sandalwood oil
- 4.0 g cedarwood oil
- 3.0 g papyrus accord
- 2.5 g iris absolute
- 1.5 g violet leaf absolute
- 1.5 g ambrox (pre-dissolved)
- 1.0 g leather accord
- 0.5 g cardamom oil
Steps:
1. Sanitize amber glass beaker and tools.
2. Add 78.0 g alcohol.
3. Add cardamom (0.5), violet leaf (1.5), iris (2.5); stir 30 s.
4. Add papyrus (3.0), cedar (4.0); stir to uniform.
5. Add sandalwood (8.0), the heart; stir slowly.
6. Add ambrox (1.5); stir.
7. Add leather (1.0) last; stir 1 min (total = 100.0 g).
8. Bottle in dark amber glass, cap tight.
Macerate 3 weeks dark, shaking daily in week 1. Rest 1 week, then filter fine and bottle.
Patch-test inner elbow; wait 24 h before wearing. Flammable alcohol - keep from flame/heat.
"""

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
print(f"wrote {len(ENTRY)} chars to {out_dir}/entry.txt")