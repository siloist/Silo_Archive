# Silo's Archive

The works of Silo as Markdown files, in Spanish, Italian, English and French. Some texts come from the original website [silo.net](http://silo.net/), the others were converted from the books' own files (RTF, DOC, EPUB, PDF), which are kept in `sources/`.

The list of what is here, work by work and language by language, is [`catalog.yaml`](catalog.yaml). [`llms.txt`](llms.txt) is the same list for language models, with a link to each file.

## Why Markdown?

Markdown is plain text: easy to edit by hand, to compare line by line, and to turn into any other format (PDF, RTF, HTML, DOC). Read [the Wikipedia article](http://en.wikipedia.org/wiki/Markdown) if you do not know it.

## Why on GitHub?

So that others can help and every change is recorded. We plan to convert all of Silo's books.

## Layout

```
catalog.yaml    every work: id, type, year, original language, path of each translation
llms.txt        the same index for LLMs (llmstxt.org), one line per work and language
it/ en/ es/ fr/ the texts, one directory per language (ISO 639-1)
  books/ letters/ speeches/ lectures/ notes/    the same type names in every language
sources/        the original files each text was converted from, one directory per language
scripts/        the checks and the script that builds catalog.yaml and llms.txt
```

Files are named `<year>-<slug>.md` (books: `<slug>.md`), in ASCII and without spaces. The `permalink` of a text is the address it has always had: renaming a file does not change it.

## A text

Every text starts with the same front matter:

```yaml
title: Guided Experiences
work: experiencias-guiadas     # the same key in every translation of the work
type: book                     # book | letter | speech | lecture | notes (index: a page that lists texts)
year: 1980                     # only where the text or its source states it
lang: en
original_lang: es              # left out where it is not known
permalink: /en/books/guided-experiences/
edit: true
source: sources/en/Experiencias_en.rtf   # the original, when there is one
```

Texts that came from silo.net also keep its old `id`, `group`, `date` and `place`; texts converted by a tool say so in `converted_by`.

How the text itself is written:

- **The Markdown is the source of truth.** A work is converted once, read, and from then on edited by hand like any other file. A converter is not run again over a file that is already here, because it would erase corrections.
- **One paragraph per line**, no hard wrapping. `#` is the title of the book; `##`, `###` and below follow its parts, chapters and speeches.
- **Notes are footnotes**: the mark is `[^c3-12]` and the definition `[^c3-12]: text` goes at the end of the chapter that cites it. The label keeps the number of the source; where numbering restarts (the Italian books) `c3` says which run it belongs to. Further paragraphs of a note are indented four spaces.
- **Pause marks** `(*)` in *Experiencias guiadas* and its translations are written `(\*)`, and are kept.
- The words of a converted text are the words of its original. Changes to the words are corrections, and are made in a pull request that says what was wrong and how it is known.

## Adding a text

1. Put the original in `sources/<lang>/`.
2. Convert it; stop on anything the converter does not recognise rather than guess.
3. Compare the result with the original word by word before you commit.
4. Put the file in `<lang>/<type>/`, with the front matter above and `source:` pointing to the original.
5. Run the checks (below) and `python3 scripts/catalog.py`, and open a pull request.

## Checks

A GitHub Action runs two scripts on every pull request. Run them before you push:

```
pip install -r scripts/requirements.txt
python3 scripts/check.py            # front matter, permalinks, footnotes, emphasis, doubled passages, originals
python3 scripts/catalog.py --check  # catalog.yaml and llms.txt are up to date
```

`catalog.yaml` and `llms.txt` are generated: after changing the front matter of a text, run `python3 scripts/catalog.py` and commit both files.

## Open points

What is still unknown or undecided (years of the books, a few titles the sources lack) is listed in [issue #11](https://github.com/siloist/Silo_Archive/issues/11). The directory layout and the front matter were agreed in [issue #2](https://github.com/siloist/Silo_Archive/issues/2).

## Collaboration

This project is maintained at [github.com/siloist/Silo_Archive](https://github.com/siloist/Silo_Archive) by Stefano Cecere <https://github.com/stefanocecere/>.
