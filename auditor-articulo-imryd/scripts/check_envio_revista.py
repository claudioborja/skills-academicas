#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'editor-en-jefe/scripts'))
from archivos_seguros import atomic_write, validate_outputs


CHECKS = {
    "titulo": re.compile(r"(?m)^#\s+.+"),
    "resumen": re.compile(r"(?im)^#{1,6}\s+(resumen|abstract)\b"),
    "palabras_clave": re.compile(r"(?i)\b(palabras clave|keywords)\b"),
    "introduccion": re.compile(r"(?im)^#{1,6}\s+introducci[oó]n\b"),
    "metodos": re.compile(r"(?im)^#{1,6}\s+(m[eé]todos?|metodolog[ií]a)\b"),
    "resultados": re.compile(r"(?im)^#{1,6}\s+resultados\b"),
    "discusion": re.compile(r"(?im)^#{1,6}\s+discusi[oó]n\b"),
    "conclusiones": re.compile(r"(?im)^#{1,6}\s+conclusiones?\b"),
    "referencias": re.compile(r"(?im)^#{1,6}\s+(referencias|bibliograf[ií]a|references)\b"),
    "limitaciones": re.compile(r"(?i)\blimitaci[oó]n|limitaciones|limitations?\b"),
    "conflicto_interes": re.compile(r"(?i)\b(conflicto de inter[eé]s|conflicts? of interest)\b"),
}


def run(text: str) -> list[dict]:
    result = []
    for key, pattern in CHECKS.items():
        ok = bool(pattern.search(text))
        severity = "alta" if key in {"resumen", "introduccion", "metodos", "resultados", "discusion", "referencias"} and not ok else "media"
        result.append({"check": key, "ok": ok, "severity": "baja" if ok else severity})
    return result


def run_profile(text: str, profile: dict) -> list[dict]:
    allowed = {"secciones", "resumen_max_palabras", "revision_manual"}
    if not isinstance(profile, dict) or not profile or profile.keys() - allowed:
        raise ValueError("El perfil debe declarar comprobaciones con claves admitidas.")

    sections = profile.get("secciones", [])
    if not isinstance(sections, list) or any(
        not isinstance(key, str) or key not in CHECKS for key in sections
    ) or len(sections) != len(set(sections)):
        raise ValueError("secciones debe ser una lista de claves admitidas sin duplicados.")

    manual = profile.get("revision_manual", [])
    if not isinstance(manual, list) or any(
        not isinstance(item, str) or not item.strip() or len(item.splitlines()) != 1
        for item in manual
    ):
        raise ValueError("revision_manual debe ser una lista de requisitos de una línea.")

    items = [dict(item) for item in run(text) if item["check"] in sections]
    for item in items:
        item["severity"] = "baja" if item["ok"] else "alta"
        item["estado"] = "ok" if item["ok"] else "revisar"

    if "resumen_max_palabras" in profile:
        limit = profile["resumen_max_palabras"]
        if type(limit) is not int or limit < 1:
            raise ValueError("resumen_max_palabras debe ser un entero positivo.")
        items.append({
            "check": "resumen_max_palabras", "ok": None, "estado": "pendiente",
            "severity": "media", "limite": limit,
        })

    items.extend(
        {"check": item.strip(), "ok": None, "estado": "pendiente", "severity": "media"}
        for item in manual
    )
    if not items:
        raise ValueError("El perfil debe incluir al menos una comprobación.")
    return items


def render(items: list[dict], source: str) -> str:
    lines = ["# Checklist de envío a revista", "", f"- Fuente: `{source}`", "", "| Ítem | Estado | Severidad |", "| --- | --- | --- |"]
    for item in items:
        state = item.get("estado", "ok" if item["ok"] else "revisar")
        check = item["check"].replace("|", r"\|")
        if "limite" in item:
            state += f" (máximo de {item['limite']} palabras)"
        lines.append(f"| {check} | {state} | {item['severity']} |")
    return "\n".join(lines) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description="Checklist mecánico de envío de artículo científico.")
    parser.add_argument("input")
    parser.add_argument("--perfil", type=Path, help="Perfil JSON de requisitos de la revista")
    parser.add_argument("--out")
    parser.add_argument("--json-out")
    parser.add_argument('--overwrite', action='store_true', help='Autorizar reemplazo de informes, nunca de entradas')
    args = parser.parse_args()
    try:
        inputs = [args.input, args.perfil] if args.perfil else [args.input]
        validate_outputs(inputs, [args.out, args.json_out], args.overwrite)
    except ValueError as exc:
        parser.error(str(exc))
    path = Path(args.input)
    if args.perfil:
        try:
            text = path.read_text(encoding="utf-8", errors="replace")
            items = run_profile(text, json.loads(args.perfil.read_text(encoding="utf-8")))
        except (ValueError, OSError) as exc:
            parser.error(str(exc))
    else:
        items = run(path.read_text(encoding="utf-8", errors="replace"))
    report = render(items, str(path))
    if args.out:
        atomic_write(args.out, report, overwrite=args.overwrite)
    else:
        sys.stdout.write(report)
    if args.json_out:
        atomic_write(args.json_out, json.dumps(items, ensure_ascii=False, indent=2), overwrite=args.overwrite)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
