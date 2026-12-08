# ladybird-filter-lists

CLI for managing [Ladybird](https://ladybird.org) content-blocking filter lists (EasyList, EasyPrivacy, uBlock, ...).

## Install

```bash
pip install ladybird-filter-lists
```

## Commands

```bash
ladybird-filters list                    # installed lists
ladybird-filters known                   # known lists + URLs
ladybird-filters install easylist        # install a known list
ladybird-filters install <url>           # install from URL
ladybird-filters remove easylist
ladybird-filters update                  # re-download all installed
```

Lists are stored in the active profile's `ContentBlocking/Lists/` directory, so Ladybird picks them up on next start.

## License

BSD-2-Clause.
EOF