# String Catalog completeness check

The app keeps every interface string in one String Catalog (`.xcstrings`). `scripts/check-strings.py` is the check that runs before each build of the app. It fails when:

- a key has no translated, non-empty value in one of the languages,
- the placeholders of a string (`%@`, `%d`, `%1$@`) differ from one language to another,
- a key is used in the Swift sources and absent from the catalog,
- a key is in the catalog and never used in the sources.

## Run it

```sh
python3 scripts/check-strings.py path/to/Localizable.xcstrings path/to/Sources
python3 scripts/check-strings.py path/to/Localizable.xcstrings path/to/Sources --languages en,fr
```

Give one or more source folders. Without `--languages` the ten languages of the app are checked: en, fr, es, de, zh-Hans, it, pt-BR, ja, ko, nl. The script needs Python 3.9 or later and nothing else. It prints one line per problem and exits with 1, or prints the number of complete keys and exits with 0.

## How keys are found

A key is a dotted name in a string literal, such as `"settings.title"`. Names of SF Symbols and of files look the same, so a name counts as a key only when its first segment is a namespace the catalog already uses and it does not end like a file name.

The String Catalog of the app is not published in this repository.
