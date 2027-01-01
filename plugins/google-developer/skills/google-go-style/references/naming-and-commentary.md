# Decisions: naming, comments, imports (normative, not canonical)

From [Go Style Decisions](https://google.github.io/styleguide/go/decisions). Subordinate to
[style-guide.md](style-guide.md). Used by reviewers for consistency; may change over time.

## Contents

Underscores · Package names · Receivers · Constants · Initialisms · Getters · Variables ·
Repetition · Comments · Doc comments · Examples · Named results · Package comments · Imports

## Underscores

Names generally contain none. Exceptions:

- package names imported only by generated code;
- `Test`, `Benchmark` and `Example` function names in `*_test.go`;
- low-level OS or cgo interop that reuses identifiers, as `syscall` does (very rare).

File names are not identifiers and may contain underscores.

## Package names

- Concise, lowercase letters and digits only (`k8s`, `oauth2`); multi-word names stay unbroken
  (`tabwriter`, not `tabWriter` or `tab_writer`).
- Avoid names that common local variables would shadow: `usercount` rather than `count`.
- No underscores. Rename at import an imported package that has one (usually generated or third
  party).
- Underscore exceptions: `_test` for black-box tests (`linkedlist_test`, not
  `linked_list_test`); underscores plus `_test` for functional or integration test packages
  (`linked_list_service_test`); `_test` for package-level examples.
- Avoid `util`, `utility`, `common`, `helper`, `model`, `testhelper` and the like, which push
  callers to rename.
- A renamed import's local name follows these rules; use the same one across files.
- Exempt: generated protocol buffer APIs, OS interfaces.

## Receiver names

Short (one or two letters), an abbreviation of the type, the same on every method of the type,
never `_` (omit the name if unused). `func (t Tray)`, `func (ri *ResearchInfo)`,
`func (w *ReportWriter)`; not `this`, `self` or the full type name.

## Constant names

- `MixedCaps` like everything else. No `MAX_PACKET_SIZE`, no `kMaxBufferSize`.
- Name the role, not the value: not `const Twelve = 12`. A value with no role beyond itself does
  not need a constant.
- Exempt: generated protocol buffer APIs, OS interfaces.

## Initialisms

Each initialism keeps one case: `URL` or `url`, never `Url`. Capitalize identifiers like `ID` and
`DB` as in prose. In a name with several, each is consistent on its own.

| English | Exported | Unexported |
|---|---|---|
| XML API | `XMLAPI` | `xmlAPI` |
| iOS | `IOS` | `iOS` |
| gRPC | `GRPC` | `gRPC` |
| DDoS | `DDoS` | `ddos` |
| ID | `ID` | `id` |
| DB | `DB` | `db` |
| Txn | `Txn` | `txn` |

Initialisms with a lowercase letter are written as in prose unless the first letter must change
for export; then the whole initialism takes one case. Exempt: generated protocol buffer APIs, OS
interfaces.

## Getters

No `Get` or `get` prefix unless the concept uses the word (HTTP GET): `Counts`, not `GetCounts`.
For expensive or remote work use a word such as `Compute` or `Fetch`, so readers know it may take
time, block or fail. Exempt: generated protocol buffer APIs, OS interfaces.

## Variable names

Length grows with scope and shrinks with frequency of use. Rough guide, not a rule: small scope
1-7 lines, medium 8-15, large 15-25, very large over 25.

- A scope with many variables or similar values may need longer names than its size suggests.
- A specific concept can stay short: `db` is clear in a large scope if there is one database.
- Name what the value is and does here, not where it came from (not necessarily the struct or
  proto field name).
- Start with one word (`count`, `options`); add words only to disambiguate (`userCount`,
  `projectCount`).
- Do not drop letters: `Sandbox`, not `Sbx`, especially if exported.
- Leave types out: `users` not `userSlice`, `userCount` not `numUsers` or `usersInt`. A type-like
  qualifier is fine for two forms of one value (`ageString` and `age`).
- Leave out what context says: inside `UserCount`, `count` will do.

**Single letters** only where the full word is obvious and would otherwise repeat:

- receivers (one or two letters);
- familiar ones: `r` for `io.Reader` or `*http.Request`, `w` for `io.Writer` or
  `http.ResponseWriter`;
- integer loop variables and coordinates (`i`, `x`, `y`);
- short loop scopes (`for _, n := range nodes`).

## Repetition

- **Package and symbol:** `widget.New`, not `widget.NewWidget` (the canonical constructor name
  when the package exports one type named after it); `widget.NewWithName`; `db.Load`, not
  `db.LoadFromDatabase`; `goatteleport.Count`, not `goatteleportutil.CountGoatsTeleported`.
- **Variable and type:** `users`, `name`, `primary`, not `numUsers`, `nameString`,
  `primaryProject`. For two forms use `limitRaw` or `limitStr` beside `limit`.
- **Context and name:** package, receiver type, method name, import path and file name already
  qualify. In package `.../revenue/reporting`, `Report`, not `AdsTargetingRevenueReport`;
  `(p *Project) Name()`, not `ProjectName()`; in `sqldb`, `Connection`, not `DBConnection`.
- Judge from the user's side of the symbol, and shorten local names such as `dbLoadError` to
  `err` when context is enough.

## Comment line length

No fixed limit. Wrap long comments so that they read well in tools that do not wrap; 80 or 100
columns are common but not hard limits. Never wrap a long literal such as a URL where that does
harm. Be consistent within a file. Avoid very long single lines.

## Doc comments

- Every top-level exported name has one, as do unexported types and functions with unobvious
  behaviour.
- Full sentences starting with the name; an article may precede it (`// A Request is ...`).
- Write them for package users. A comment applies to the next symbol, or to a group of struct
  fields.
- Comments on unexported code follow the same form, which eases later export.
- Preview the rendered documentation while developing and reviewing (advice).

## Comment sentences

Complete sentences are capitalized and punctuated (a sentence may start with a lowercase
identifier if clear, best at the start of a paragraph). Fragments need neither. Doc comments are
always complete sentences. End-of-line field comments may be phrases with the field as implied
subject.

## Examples

Packages should document intended use. Try to provide a runnable `Example` in a test file (not in
production source). If that is not feasible, put a formatted snippet in a comment.

## Named result parameters

Think about how the signature reads in Godoc. Name results:

- when two or more share a type: `(left, right *Node, err error)`;
- when the caller must act on one: `(ctx Context, cancel func())`;
- always acceptable when a deferred closure must change the value.

Do not name them when it only repeats (`(node *Node, err error)`), to save declaring a variable,
or to enable naked returns. Naked returns are acceptable only in small functions; be explicit
from medium size up. A named function type (`CancelFunc`) often documents better than a name.

## Package comments

- Immediately above `package`, no blank line; exactly one per package, in one file.
- For `main`, use the binary name as in the build rule: "The seed_generator command ...",
  "Binary ...", "Command ...", "Program ..." or starting with the name, capitalized if first.
- Example invocations help; indent them. A long comment, or a package with no obvious primary
  file, may use `doc.go` containing only the comment and package clause. `/* */` is handy for
  text people will copy.
- File-wide notes for maintainers go after the imports and are not subject to these rules.

## Import renaming

Normally do not rename. Local names follow package-name rules; be consistent.

- Must rename on collision; prefer renaming the more local or project-specific package.
- Must rename generated protobuf packages to drop underscores, with a `pb` suffix
  (`foosvcpb`).
- May rename an uninformative non-generated package (`util`, `v1`), sparingly, not when the
  surrounding code already gives context; better, fix the package.
- To free a common variable name such as `url`, use the `pkg` suffix (`urlpkg`); needed only if
  the package is still used where the variable is in scope.

## Import grouping

In order, as separate blocks: standard library; other (project and vendored); protocol buffers
(`foopb "..."`); side effects (`_ "..."`).

## Blank imports

`import _` only in `main` or in tests that need it, not in libraries (even if they depend on the
effect indirectly). Exceptions: to bypass the `nogo` disallowed-import check, and `embed` in a
file using `//go:embed`. A library that needs a side-effect import in production should document
it.

## Dot imports

Do not use `import .`: it hides where names come from.
