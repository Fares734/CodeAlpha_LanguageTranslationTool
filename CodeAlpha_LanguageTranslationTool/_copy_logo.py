# ---- Helper: run this once to copy the generated logo into assets/ ----
# python _copy_logo.py
import shutil, os
src = r"C:\Users\hp\.gemini\antigravity\brain\87c436a2-4e73-45b4-a696-cb0b365d7942\logo_1781085792807.png"
dst = r"C:\Users\hp\.gemini\antigravity\scratch\CodeAlpha_LanguageTranslationTool\assets\logo.png"
os.makedirs(os.path.dirname(dst), exist_ok=True)
shutil.copy2(src, dst)
print("✓ Logo copied to", dst)
