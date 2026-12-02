# Ancient Near Eastern parallels to the Bible – reference index to COS, TUAT, ANET and AOT²

**English** · [Deutsch](README.de.md)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24748776.svg)](https://doi.org/10.5281/zenodo.24748776)

This repository is a reference index. For each verse of the Hebrew Bible it lists the ancient Near Eastern texts that the standard collections connect with it, and for each of those texts it gives the volume and page where a translation can be found:

| Collection | Content of this index |
| --- | --- |
| *The Context of Scripture* (COS), ed. W. W. Hallo and K. L. Younger, vols. I–IV | 5,664 Bible references from the margins of COS, to 445 texts in 928 chapters of 38 biblical books; for each: COS page, margin letter, passage in the text, a short keyword and the kind of relation |
| *Ancient Near Eastern Texts Relating to the Old Testament* (ANET), ed. J. B. Pritchard | ANET pages for 114 COS texts, from a concordance |
| *Texte aus der Umwelt des Alten Testaments* (TUAT, TUAT.NF, Ergänzungslieferung) | catalogue of 3,161 entries (volume, page, title, translator, edition and museum numbers); for 205 COS texts the place of the German translation; 736 Bible passages that TUAT itself names |
| *Altorientalische Texte zum Alten Testament*, 2nd ed., ed. H. Greßmann (1926, AOT²) | pages for 57 COS texts (public domain, digitised at archive.org) |
| Free online editions | 443 links to hethiter.net (CTH), ETCSL, ORACC, CDLI, papyri.info and Livius.org |

**The index contains no translations.** COS, ANET and TUAT are protected by copyright; this repository only records where a text and a reference are found, the titles of the texts, and keywords of its own (3–10 words each) describing the parallel. To read a text you need the printed volume (or AOT² and the free editions linked here).

The index was prepared for the free desktop library [Safran](https://github.com/mitkin89/Safran), where it is shown next to the Bible text (tab “ANET”), in German or English. The TUAT catalogue keeps the German titles of the volumes.

## Contents

| Path | Content |
| --- | --- |
| `data/cos-bible-references.json` / `.csv` | one row per margin reference: `book`, `chapter`, `verse_from`, `verse_to`, `cos`, `page`, `margin`, `column` / `column_en`, `passage`, `keyword` / `keyword_en`, `kind` / `kind_en` |
| `data/cos-texts.json` / `.csv` | the COS texts: `cos`, `title`, `language`, `genre`, `volume`, `anet_pages`, `anet_title`, `tuat` (ids in `tuat-texts`), `aot2` (pages) |
| `data/tuat-texts.json` / `.csv` | the TUAT catalogue: `id`, `series` (e.g. `TUAT III/4`, `TUAT.NF 7`), `page`, `title`, `translator`, `section`, `heading`, `editions`, `cos`, `cos_excerpt`, `links` |
| `data/tuat-bible-references.json` / `.csv` | Bible passages named by TUAT in introductions or notes: `book`, `chapter`, `verse_from`, `verse_to`, `tuat`, `page`, `note` / `note_en` |
| `abbreviations.json` | sigla of editions and collections (KTU, RS, EA, CTH, BM, P. Oxy. …) with their meaning in German (`de`) and English (`en`) |
| `scripts/sync_safran.py` | exports the data from Safran (`app/anet-data.js`, `app/tuat-data.js`) |

### Fields

- **Book names** follow [Sefaria](https://www.sefaria.org) (`Genesis`, `I Kings`, `Song of Songs` …).
- **Verses:** `verse_from` = 0 means the whole chapter; `verse_to` = 999 means to the end of the chapter.
- **`cos`** is the COS text number (e.g. `1.93`, `2.155`); `page` is the page in COS with the margin reference.
- **`margin`** is the margin letter on that page; **`column`** says whether it stands in the left or right margin, or in the introduction (`links`, `rechts`, `Einleitung`; in `column_en`: `left`, `right`, `introduction`).
- **`passage`** is the place in the text that COS marks: a section or line of the COS translation (`(4)`), or a place in the original (`Cyl. A i.15-21`, `KTU 1.19`). Empty if COS gives none.
- **`keyword`** and **`kind`** (`Motiv`, `Wort`, `Person`, `Ort`, `Divination`, `Recht` …) are this index's own description of the parallel, in German; **`keyword_en`** and **`kind_en`** give the same in English (`Motif`, `Word`, `Person`, `Place`, `Divination`, `Law` …). Fields ending in `_en` are English versions of the German field before them.
- **`cos_excerpt`** in `tuat-texts`: COS texts of which TUAT gives only part.

## Method

- The margin references of COS I–IV (biblical reference, document, page, margin letter, column and line marker) were read from the volumes (with Claude, Anthropic, 2026) and checked against the page images. Only references printed in the margin are included; verses that appear only in footnotes or in the register are left out. References are given as COS gives them (mostly Hebrew verse numbering).
- The keywords and the kind of relation were written for this index in German and translated into English.
- The ANET pages (Pritchard, 3rd ed.) come from the COS–ANET concordance by biblicalia (bombaxo.com).
- The TUAT catalogue (volume or fascicle, page, number, title, translator, edition numbers) was read from the tables of contents and text headers of the volumes. The mapping to the COS documents (same text) is our own. The Bible passages that TUAT itself cites come from its introductions and notes; for TUAT.NF 1–2 they were checked against the index of biblical passages.
- Links to free editions: CTH numbers to hethiter.net; Sumerian literature to ETCSL (our own mapping by title); Neo-Assyrian royal inscriptions and state treaties to ORACC (RINAP, RIAo, SAA 2); museum numbers, Amarna and Mari letters to the tablet page in CDLI (via the open CDLI catalogue); Greek papyri to papyri.info; Achaemenid royal inscriptions to Livius.org. AOT² pages: our own mapping from its table of contents and text headers (scan at archive.org, gtu_32400005669209_1).

The index is a working tool, not a critical edition. Corrections are welcome as issues or pull requests.

## Citation

Please cite the release you use (see `CITATION.cff`), e.g.:

> Itkin, Igor Mendel: Ancient Near Eastern parallels to the Bible – reference index to COS, TUAT, ANET and AOT². Version 1.0.0, 2026. https://doi.org/10.5281/zenodo.24748776

## License

The index (data, keywords, abbreviations, script) is licensed under [CC BY 4.0](LICENSE.md). The works it refers to keep their own rights.
