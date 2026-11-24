#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
rellenar_plan_aula_word.py (v2)

Rellena los Content Controls del Plan de Aula (.docm) usando la API
de Microsoft Word (pywin32).

Corrección v2:
- Word no acepta '\n' en Range.Text; se convierte a '\r' (nuevo párrafo).
- Manejo de errores por campo: si uno falla, los demás continúan.

Uso:
    python rellenar_plan_aula_word.py --diagnose <plantilla.docm>
    python rellenar_plan_aula_word.py <plantilla.docm> <datos.json> <salida.docm>
"""

import json
import sys
from pathlib import Path

try:
    import win32com.client as win32
except ImportError:
    print("❌ Falta pywin32. Instala con:  pip install pywin32")
    sys.exit(1)

WD_FORMAT_XML_DOCUMENT_MACRO_ENABLED = 13
WD_DO_NOT_SAVE_CHANGES = 0


def _get_word_app():
    word = win32.Dispatch("Word.Application")
    word.Visible = False
    word.DisplayAlerts = False
    return word


def _normalizar_para_word(texto: str) -> str:
    """
    Word Range.Text no acepta '\n'. Convertir cualquier salto a '\r'
    (que Word interpreta como 'nuevo párrafo').
    """
    if texto is None:
        return ""
    # Unificar todos los saltos a '\n' primero
    texto = texto.replace("\r\n", "\n").replace("\r", "\n")
    # Luego '\n' → '\r' (nuevo párrafo en Word)
    return texto.replace("\n", "\r")


def _acortar(texto: str, n: int = 60) -> str:
    """Devuelve un preview para el log."""
    texto = texto.replace("\r", " | ").replace("\n", " | ")
    return texto[:n] + ("…" if len(texto) > n else "")


def diagnostico(ruta_plantilla: Path):
    print(f"\n🔍 Diagnóstico de: {ruta_plantilla}\n")
    word = _get_word_app()
    try:
        doc = word.Documents.Open(str(ruta_plantilla.resolve()), ReadOnly=True)
        try:
            ccs = doc.ContentControls
            print(f"📄 Content Controls encontrados: {ccs.Count}\n")
            for i in range(1, ccs.Count + 1):
                cc = ccs.Item(i)
                tag = cc.Tag or "(sin tag)"
                titulo = cc.Title or "(sin título)"
                print(f"  {i:2d}. Tag   : {tag}")
                print(f"      Título: {titulo}")
                print()
        finally:
            doc.Close(SaveChanges=WD_DO_NOT_SAVE_CHANGES)
    finally:
        word.Quit()


def rellenar(ruta_plantilla: Path, ruta_salida: Path, campos: dict):
    if not ruta_plantilla.exists():
        raise FileNotFoundError(f"No existe la plantilla: {ruta_plantilla}")

    print(f"📂 Abriendo plantilla: {ruta_plantilla.name}")
    word = _get_word_app()

    try:
        doc = word.Documents.Open(str(ruta_plantilla.resolve()))
        try:
            ccs = doc.ContentControls
            total = ccs.Count
            rellenados = 0
            errores = []
            no_encontrados = set(campos.keys())

            for i in range(1, total + 1):
                cc = ccs.Item(i)
                tag = cc.Tag
                if not tag or tag not in campos:
                    continue

                try:
                    texto_normalizado = _normalizar_para_word(campos[tag])
                    cc.Range.Text = texto_normalizado
                    rellenados += 1
                    no_encontrados.discard(tag)
                    print(f"  ✓ {tag:40s}  →  {_acortar(campos[tag])}")
                except Exception as e:
                    errores.append((tag, str(e)))
                    print(f"  ✗ {tag:40s}  →  ERROR: {e}")

            print(f"\n💾 Guardando como: {ruta_salida.name}")
            ruta_salida.parent.mkdir(parents=True, exist_ok=True)
            doc.SaveAs(
                str(ruta_salida.resolve()),
                FileFormat=WD_FORMAT_XML_DOCUMENT_MACRO_ENABLED,
            )
        finally:
            doc.Close(SaveChanges=WD_DO_NOT_SAVE_CHANGES)
    finally:
        word.Quit()

    print(f"\n✅ Archivo generado: {ruta_salida}")
    print(f"   Campos rellenados: {rellenados} / {total}")
    if errores:
        print(f"\n   ⚠️  Errores durante el relleno:")
        for tag, msg in errores:
            print(f"      - {tag}: {msg}")
    if no_encontrados:
        print(f"\n   ⚠️  Tags del JSON no encontrados en la plantilla:")
        for t in sorted(no_encontrados):
            print(f"      - {t}")


def main():
    if len(sys.argv) == 3 and sys.argv[1] == "--diagnose":
        diagnostico(Path(sys.argv[2]))
        sys.exit(0)

    if len(sys.argv) != 4:
        print(__doc__)
        sys.exit(1)

    plantilla = Path(sys.argv[1])
    ruta_json = Path(sys.argv[2])
    salida = Path(sys.argv[3])

    with open(ruta_json, "r", encoding="utf-8") as f:
        campos = json.load(f)

    rellenar(plantilla, salida, campos)


if __name__ == "__main__":
    main()