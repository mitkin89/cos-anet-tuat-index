# Altorientalische Parallelen zur Bibel – Verweisindex zu COS, TUAT, ANET und AOT²

[English](README.md) · **Deutsch**

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24748776.svg)](https://doi.org/10.5281/zenodo.24748776)

Dieses Repository ist ein Verweisindex. Zu jedem Vers der hebräischen Bibel nennt es die altorientalischen Texte, die die großen Textsammlungen damit verbinden, und zu jedem dieser Texte Band und Seite, wo eine Übersetzung steht:

| Sammlung | Inhalt dieses Index |
| --- | --- |
| *The Context of Scripture* (COS), hg. W. W. Hallo und K. L. Younger, Bd. I–IV | 5.664 Bibelverweise vom Rand der COS-Seiten, zu 445 Texten, in 928 Kapiteln aus 38 biblischen Büchern; jeweils COS-Seite, Randbuchstabe, Stelle im Text, ein kurzes Stichwort und die Art des Bezugs |
| *Ancient Near Eastern Texts Relating to the Old Testament* (ANET), hg. J. B. Pritchard | ANET-Seiten zu 114 COS-Texten, nach einer Konkordanz |
| *Texte aus der Umwelt des Alten Testaments* (TUAT, TUAT.NF, Ergänzungslieferung) | Katalog mit 3.161 Einträgen (Band, Seite, Titel, Übersetzer, Editions- und Museumsnummern); zu 205 COS-Texten die Stelle der deutschen Übersetzung; 736 Bibelstellen, die TUAT selbst nennt |
| *Altorientalische Texte zum Alten Testament*, 2. Aufl., hg. H. Greßmann (1926, AOT²) | Seiten zu 57 COS-Texten (gemeinfrei, Digitalisat bei archive.org) |
| Freie Online-Editionen | 443 Links zu hethiter.net (CTH), ETCSL, ORACC, CDLI, papyri.info und Livius.org |

**Der Index enthält keine Übersetzungen.** COS, ANET und TUAT sind urheberrechtlich geschützt; hier steht nur, wo ein Text und ein Verweis zu finden sind, die Titel der Texte und eigene Stichwörter (je 3–10 Wörter), die die Parallele beschreiben. Zum Lesen braucht man den gedruckten Band (oder AOT² und die hier verlinkten freien Editionen).

Der Index entstand für die freie Desktop-Bibliothek [Safran](https://github.com/mitkin89/Safran); dort erscheint er neben dem Bibeltext (Reiter „ANET“), auf Deutsch oder Englisch. Der TUAT-Katalog behält die deutschen Titel der Bände.

## Inhalt

| Pfad | Inhalt |
| --- | --- |
| `data/cos-bible-references.json` / `.csv` | eine Zeile je Randverweis: `book`, `chapter`, `verse_from`, `verse_to`, `cos`, `page`, `margin`, `column` / `column_en`, `passage`, `keyword` / `keyword_en`, `kind` / `kind_en` |
| `data/cos-texts.json` / `.csv` | die COS-Texte: `cos`, `title`, `language`, `genre`, `volume`, `anet_pages`, `anet_title`, `tuat` (IDs in `tuat-texts`), `aot2` (Seiten) |
| `data/tuat-texts.json` / `.csv` | der TUAT-Katalog: `id`, `series` (z. B. `TUAT III/4`, `TUAT.NF 7`), `page`, `title`, `translator`, `section`, `heading`, `editions`, `cos`, `cos_excerpt`, `links` |
| `data/tuat-bible-references.json` / `.csv` | Bibelstellen, die TUAT in Einleitungen oder Anmerkungen nennt: `book`, `chapter`, `verse_from`, `verse_to`, `tuat`, `page`, `note` / `note_en` |
| `abbreviations.json` | Siglen von Editionen und Sammlungen (KTU, RS, EA, CTH, BM, P. Oxy. …) mit Erklärung auf Deutsch (`de`) und Englisch (`en`) |
| `scripts/sync_safran.py` | exportiert die Daten aus Safran (`app/anet-data.js`, `app/tuat-data.js`) |

### Felder

- **Buchnamen** wie bei [Sefaria](https://www.sefaria.org) (`Genesis`, `I Kings`, `Song of Songs` …).
- **Verse:** `verse_from` = 0 heißt ganzes Kapitel; `verse_to` = 999 heißt bis zum Kapitelende.
- **`cos`** ist die COS-Textnummer (z. B. `1.93`, `2.155`); `page` die COS-Seite mit dem Randverweis.
- **`margin`** ist der Randbuchstabe auf dieser Seite; **`column`** sagt, ob er am linken oder rechten Rand steht oder in der Einleitung (`links`, `rechts`, `Einleitung`; in `column_en`: `left`, `right`, `introduction`).
- **`passage`** ist die Stelle, die COS angibt: Abschnitt oder Zeile der COS-Übersetzung (`(4)`) oder Stelle im Original (`Cyl. A i.15-21`, `KTU 1.19`). Leer, wenn COS keine nennt.
- **`keyword`** und **`kind`** (`Motiv`, `Wort`, `Person`, `Ort`, `Divination`, `Recht` …) sind die eigene Beschreibung der Parallele in diesem Index; **`keyword_en`** und **`kind_en`** dasselbe auf Englisch. Felder mit `_en` sind die englische Fassung des deutschen Feldes davor.
- **`cos_excerpt`** in `tuat-texts`: COS-Texte, von denen TUAT nur einen Teil bietet.

## Vorgehen

- Die Randverweise von COS I–IV (Bibelstelle, Dokument, Seite, Randbuchstabe, Spalte und Stellenmarke) wurden aus den Bänden gelesen (mit Claude, Anthropic, 2026) und am Seitenbild geprüft. Aufgenommen sind nur die Verweise am Rand; Verse, die nur in Fußnoten oder im Register stehen, fehlen. Die Stellen stehen so, wie COS sie angibt (überwiegend hebräische Verszählung).
- Stichwort und Art des Bezugs sind eigene Kurzbeschreibungen, auf Deutsch geschrieben und ins Englische übersetzt.
- Die ANET-Seiten (Pritchard, 3. Aufl.) stammen aus der COS–ANET-Konkordanz von biblicalia (bombaxo.com).
- Der TUAT-Katalog (Band bzw. Lieferung, Seite, Nummer, Titel, Übersetzer, Editionsnummern) wurde aus den Inhaltsverzeichnissen und Textköpfen der Bände gelesen. Die Zuordnung zu den COS-Dokumenten (gleicher Text) ist eigene Arbeit. Die Bibelstellen, die TUAT selbst nennt, stammen aus Einleitungen und Anmerkungen; für TUAT.NF 1–2 sind sie mit dem Bibelstellenregister abgeglichen.
- Links zu freien Editionen: CTH-Nummern zu hethiter.net; sumerische Literatur zum ETCSL (eigene Zuordnung nach Titel); neuassyrische Königsinschriften und Staatsverträge zu ORACC (RINAP, RIAo, SAA 2); Museumsnummern, Amarna- und Mari-Briefe zur Tafelseite im CDLI (über den freien CDLI-Katalog); griechische Papyri zu papyri.info; achämenidische Königsinschriften zu Livius.org. AOT²-Seiten: eigene Zuordnung nach Inhaltsverzeichnis und Textangaben (Digitalisat bei archive.org, gtu_32400005669209_1).

Der Index ist ein Arbeitsmittel, keine kritische Edition. Korrekturen gern als Issue oder Pull Request.

## Zitieren

Bitte die verwendete Version zitieren (siehe `CITATION.cff`), z. B.:

> Itkin, Igor Mendel: Altorientalische Parallelen zur Bibel – Verweisindex zu COS, TUAT, ANET und AOT². Version 1.0.0, 2026. https://doi.org/10.5281/zenodo.24748776

## Lizenz

Der Index (Daten, Stichwörter, Abkürzungen, Skript) steht unter [CC BY 4.0](LICENSE.md). Die Werke, auf die er verweist, behalten ihre eigenen Rechte.
