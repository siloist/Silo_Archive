# Silo's Archive

these are the Markdown versions of Silo's Works, as found in original website [http://silo.net/](http://silo.net/)

we just corrected some double space.

## Why Markdown?

Markdown text format is easy to edit and to convert into ANY other format (PDF, rtf, html, doc)

Read [http://en.wikipedia.org/wiki/Markdown](http://en.wikipedia.org/wiki/Markdown) if you don't know about it

## Why on GitHub?
We are planning to convert ALL Silo's books into Markdown format.
Using GitHub we can allow others to help and keep track of all changes.

## Layout

```
llms.txt        index for LLMs (llmstxt.org): one line per work and language
catalog.yaml    every work: id, type, year, original language, path of each translation
it/ en/ es/ fr/ the texts, one directory per language (ISO 639-1)
  books/ letters/ speeches/ lectures/ notes/    the same type names in every language
sources/        the original .rtf, .doc, .epub and .pdf files each text was converted from
scripts/        catalog.py builds catalog.yaml and llms.txt
```

Files are named `<year>-<slug>.md` (books: `<slug>.md`), in ASCII, without spaces.
The `permalink` of each text is the address it has always had: renaming a file does not change it.

Every text starts with the same front matter:

```yaml
title: Guided Experiences
work: experiencias-guiadas     # same key in every translation of the work
type: book                     # book | letter | speech | lecture | notes
year: 1980                     # only where the source states it
lang: en
original_lang: es
permalink: /en/books/guided-experiences/
edit: true
source: sources/en/Experiencias_en.rtf   # the original, when there is one
```

Texts taken from silo.net also keep its old `id`, `group`, `date` and `place`.

`catalog.yaml` and `llms.txt` are generated: after changing the front matter of a text, run `python3 scripts/catalog.py`.

## Checks

A GitHub Action runs two scripts on every pull request. Run them before you push:

```
pip install -r scripts/requirements.txt
python3 scripts/check.py            # front matter, permalinks, footnotes, emphasis, doubled passages, originals
python3 scripts/catalog.py --check  # catalog.yaml and llms.txt are up to date
```

## Collaboration
this project is maintained at [https://github.com/Siloist/Silo_Archive](https://github.com/siloist/Silo_Archive) by Stefano Cecere <https://github.com/stefanocecere/>
