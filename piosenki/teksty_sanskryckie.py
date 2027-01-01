"""Odczyt tekstów sanskryckich (Sutra Serca) z tabel sanskrit_* i tibetan_*.

Kształt odpowiedzi jest taki sam jak w hue-nexus, skąd skopiowano tabele i stronę.
"""


def _rows(conn, table, columns, order, slug=None):
    # Nazwy tabel i kolumn są stałymi z tego pliku; od użytkownika pochodzi tylko slug.
    where = " WHERE text_slug = %s" if slug is not None else ""
    sql = f"SELECT {', '.join(columns)} FROM {table}{where} ORDER BY {order}"
    rows = conn.execute(sql, (slug,) if slug is not None else ()).fetchall()
    return [dict(zip(columns, row)) for row in rows]


def _without(row, *keys):
    return {key: value for key, value in row.items() if key not in keys}


def load_sanskrit_text(conn, slug):
    columns = ["slug", "title_pl", "title_sanskrit", "description_pl"]
    text = conn.execute(
        f"SELECT {', '.join(columns)} FROM sanskrit_texts WHERE slug = %s AND is_published",
        (slug,),
    ).fetchone()
    if text is None:
        return None

    versions = _rows(conn, "sanskrit_text_versions",
                     ["code", "label_pl", "language_tag", "layer", "display_order"],
                     "display_order", slug)
    segments = _rows(conn, "sanskrit_text_segments",
                     ["ordinal", "slug", "heading_pl", "scope", "scope_label_pl", "note_pl"],
                     "ordinal", slug)
    readings = _rows(conn, "sanskrit_segment_readings",
                     ["segment_ordinal", "version_code", "content", "is_absent"],
                     "segment_ordinal, version_code", slug)
    assets = _rows(conn, "sanskrit_segment_assets",
                   ["segment_ordinal", "asset_order", "kind", "asset_path", "alt_text_pl", "source_slug"],
                   "segment_ordinal, asset_order", slug)
    version_sources = _rows(conn, "sanskrit_text_version_sources",
                            ["version_code", "source_slug", "role"],
                            "version_code, source_slug", slug)
    lines = _rows(conn, "tibetan_lines",
                  ["segment_ordinal", "line_code", "label_pl", "display_order", "source_slug",
                   "source_page", "source_line", "prefix", "tibetan_text", "transliteration_pl"],
                  "segment_ordinal, display_order", slug)
    syllables = _rows(conn, "tibetan_syllables",
                      ["segment_ordinal", "line_code", "ordinal", "glyph", "separator_after",
                       "transliteration_pl", "note_pl"],
                      "segment_ordinal, line_code, ordinal", slug)
    used = {row["source_slug"] for row in version_sources + assets + lines}
    sources = [row for row in _rows(conn, "sanskrit_sources", ["slug", "name", "url", "citation"], "slug")
               if row["slug"] in used]

    by_ordinal = {row["ordinal"]: {**row, "readings": {}, "assets": []} for row in segments}
    for row in readings:
        by_ordinal[row["segment_ordinal"]]["readings"][row["version_code"]] = {
            "content": row["content"], "is_absent": row["is_absent"],
        }
    for row in assets:
        by_ordinal[row["segment_ordinal"]]["assets"].append(_without(row, "segment_ordinal"))

    by_line = {(row["segment_ordinal"], row["line_code"]): {**row, "syllables": []} for row in lines}
    for row in syllables:
        by_line[row["segment_ordinal"], row["line_code"]]["syllables"].append(
            _without(row, "segment_ordinal", "line_code")
        )

    return {
        "text": dict(zip(columns, text)),
        "versions": versions,
        "segments": list(by_ordinal.values()),
        "sources": sources,
        "version_sources": version_sources,
        "tibetan_lines": list(by_line.values()),
    }
