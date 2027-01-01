# Portability and maintenance

Choose which Make you support, say so, and test with the oldest one.

## Key ideas

- macOS ships GNU Make 3.81, which lacks features that current advice assumes.
- Target names are an interface: CI, documents and people call them.
- Leftover files can hide missing rules that a fresh clone reveals.

## How to apply

- State the minimum version in the header.
- Search for callers before renaming a target.
- Try `-n`, a second run and `-j4` after changes.

## Watch out for

- Adopting `.RECIPEPREFIX` or `.ONESHELL` while some users have 3.81.
- A passing parallel run does not prove the dependencies are complete.

## Related

- [make-targets-and-the-file-system](make-targets-and-the-file-system.md)

## Sources

- https://pubs.opengroup.org/onlinepubs/9799919799/utilities/make.html
- https://tech.davis-hansson.com/p/make/

_Created using Anthropic Claude._
