"""Робота 14: перевірка конфігурації JSON Schema.

Запуск (з кореня репозиторію):
    python praktyka/14-mini-proekt/validate.py                       — config з роботи 4
    python praktyka/14-mini-proekt/validate.py praktyka/14-mini-proekt/bad_config.json
"""
import json
import sys
from pathlib import Path

from jsonschema import Draft202012Validator

# Щоб українські літери й символи ✅ ❌ виводились у терміналі Windows
try:
    sys.stdout.reconfigure(encoding="utf-8")
except (AttributeError, ValueError):
    pass

TEKA = Path(__file__).resolve().parent
SKHEMA = TEKA / "config.schema.json"
ZA_ZAMOVCHUVANNIAM = TEKA.parent / "04-konfihuratsiya" / "config.json"

# Якщо шлях передали в командному рядку, перевіряємо його, інакше конфіг з роботи 4
shliakh = Path(sys.argv[1]) if len(sys.argv) > 1 else ZA_ZAMOVCHUVANNIAM
skhema = json.loads(SKHEMA.read_text(encoding="utf-8"))
dani = json.loads(shliakh.read_text(encoding="utf-8"))

# Валідатор збирає всі помилки одразу, а не зупиняється на першій
validator = Draft202012Validator(skhema)
pomylky = sorted(validator.iter_errors(dani), key=lambda e: list(e.absolute_path))

print(f"Файл: {shliakh.name}")
if not pomylky:
    print("✅ конфігурація відповідає схемі")
    sys.exit(0)

print(f"❌ помилок: {len(pomylky)}")
for p in pomylky:
    # absolute_path показує, де саме помилка, наприклад database.name
    de = ".".join(str(x) for x in p.absolute_path) or "(корінь)"
    print(f"  • {de}: {p.message}")
sys.exit(1)