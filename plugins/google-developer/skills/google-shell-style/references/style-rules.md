# Style rules

The [Google Shell Style Guide](https://google.github.io/styleguide/shellguide.html), section by
section. Rules for new code; when modifying a file, stay with its existing style. Where an example
in the guide is wrong or incomplete, the note is in [modern-practice.md](modern-practice.md).

## Contents

Background · Files · Environment · Comments · Formatting · Features and bugs · Naming ·
Calling commands · Consistency

## Background

### Which shell

- Bash is the only shell language permitted for executables.
- Start with `#!/bin/bash` and minimal flags. Set options with `set`, so that `bash script_name`
  behaves the same.
- No need to stay POSIX compatible or avoid bashisms.
- Exception: where the target forces it, such as a legacy OS or a constrained environment that
  only has Bourne shell.

### When to use shell

- Only for small utilities and simple wrappers.
- Acceptable when mostly calling other programs with little data manipulation.
- Not when performance matters.
- Over 100 lines, or with non-straightforward control flow: rewrite in a structured language now.
- Judge complexity by whether people other than the author can maintain it.
- To migrate, see the [Deshell playbook](https://github.com/google/deshell/blob/main/playbook.md).

## Files and invocation

### File extensions

| File | Extension |
|---|---|
| Executable renamed by a build rule | `.sh` (source `foo.sh`, rule `foo`) |
| Executable added directly to `PATH` | none |
| Other executables | either |
| Library | `.sh`, and not executable |

### SUID and SGID

Forbidden on shell scripts. Use `sudo`.

## Environment

All error messages go to stderr. A helper for this is recommended:

```bash
err() {
  echo "[$(date +'%Y-%m-%dT%H:%M:%S%z')]: $*" >&2
}
```

## Comments

### File header

Every file has a top comment with a brief overview. Copyright and author are optional.

### Function comments

Required for any function that is not both obvious and short, and for every library function.
A reader should be able to use it without reading the code.

```bash
#######################################
# Delete a file and report the result.
# Globals:
#   BACKUP_DIR (read)
# Arguments:
#   Path of the file to delete.
# Outputs:
#   Writes errors to stderr.
# Returns:
#   0 if deleted, non-zero on error.
#######################################
```

- Description; globals used and modified; arguments; output to stdout or stderr; returns, when
  other than the exit status of the last command.

### Implementation comments

Comment tricky, non-obvious or important parts. Do not comment everything.

### TODO comments

For temporary or good-enough code. `TODO` in capitals, then the name, email or other identifier of
the person with the most context (usually you). It is not a promise that they will fix it.

```bash
# TODO(username): Handle the unlikely edge cases (bug ####)
```

## Formatting

### Indentation

2 spaces, never tabs. Blank lines between blocks. The one exception: the body of a `<<-`
here-document is tab indented. Keep the existing indentation of existing files.

### Line length and long strings

Maximum 80 characters. Write longer literals as a here-document or with embedded newlines:

```bash
cat <<END
I am an exceptionally long
string.
END

long_string="I am an exceptionally
long string."
```

A word over 80 characters that cannot be split (a path, a URL) is allowed: put it on its own line
or in a variable, so it stays searchable. The rest of that line still wraps as usual.

### Pipelines

On one line if it fits. Otherwise one segment per line, `\` for continuation, the pipe at the start
of the new line, indented 2 spaces. The same applies to `||` and `&&` chains.

```bash
command1 \
  | command2 \
  | command3
```

Comments go before the whole pipeline. If both grow large, move details into a helper function.

### Control flow

`; then` and `; do` on the line with `if`, `for`, `while`, `until`, `select`. `else` on its own
line. `fi` and `done` on their own lines, aligned with the opening statement. Declare loop
variables `local` inside functions. Include `in "$@"` in `for` loops for clarity.

```bash
local dir
for dir in "${dirs_to_cleanup[@]}"; do
  if [[ -d "${dir}/${SESSION_ID}" ]]; then
    rm "${dir}/${SESSION_ID}/"* || error_message
  else
    mkdir -p "${dir}/${SESSION_ID}" || error_message
  fi
done
```

### Case statement

```bash
case "${expression}" in
  a)
    variable="…"
    some_command "${variable}"
    ;;
  b) flag='true' ;;
  *)
    err "Unexpected expression '${expression}'"
    ;;
esac
```

- Patterns are indented one level from `case` and `esac`; multi-line actions one more.
- One-line alternative: a space after the `)` and before `;;`.
- Long or multi-command alternative: pattern, actions and `;;` on separate lines.
- No quotes needed around patterns, no `(` before a pattern, avoid `;&` and `;;&`.

### Variable expansion

Strongly recommended, not mandatory. In order of precedence:

1. Stay consistent with the existing code.
2. Quote variables.
3. Do not brace single-character specials and positional parameters (`$1`, `$?`, `$#`) unless
   necessary; `${10}` needs braces. Brace everything else: `"${var}"`.

`"$10"` is `${1}0`, not the tenth parameter. Braces are not quoting; still use double quotes.

### Quoting

- Quote strings containing variables, command substitutions, spaces or metacharacters, unless
  unquoted expansion is required or it is a shell-internal integer.
- Use arrays for lists, especially command-line flags.
- `$?`, `$#`, `$$`, `$!` may be left unquoted. Prefer quoting named internal integers (`PPID`).
- Prefer quoting words (not command options or path names). Never quote literal integers
  (`value=32`); do quote command substitutions that return integers.
- Single quotes mean no substitution; double quotes mean substitution is wanted or tolerated.
- Use `"$@"`, not `$*`, unless you want one joined string, for example in a log message.
- Inside `[[ … ]]`, quoting changes pattern matching (below).

```bash
flag="$(some_command "$@" 'quoted separately')"
declare -a FLAGS
FLAGS=( --foo --bar='baz' )
readonly FLAGS
mybinary "${FLAGS[@]}"
git send-email --to "${reviewers}" ${ccs:+"--cc" "${ccs}"}   # may be empty
grep -c 'pattern' ${1:+"$1"}                                 # may be unset
```

## Features and bugs

### ShellCheck

[ShellCheck](https://www.shellcheck.net/) is recommended for all scripts, large or small.

### Command substitution

`$(command)`, not backticks. It nests without escaping.

### Tests

Prefer `[[ … ]]` to `[ … ]`, `test` and `/usr/bin/[`: no word splitting or pathname expansion
inside, and it supports pattern and regex matching. Do not quote the right side when you want a
pattern or regex.

```bash
[[ "filename" =~ ^[[:alnum:]]+name ]]   # regex: matches
[[ "filename" == f* ]]                  # pattern: matches
[[ "filename" == "f*" ]]                # literal f*: does not match
```

### Testing strings

- Test strings directly; no filler characters such as `"${var}X" == "valueX"`.
- `-z` and `-n` for empty and non-empty, not `== ""` and not a bare `[[ "${var}" ]]`.
- `==` for equality, not `=`.
- `<` and `>` compare lexicographically in `[[ … ]]`: `[[ 22 > 3 ]]` is false. Use `(( … ))` or
  `-lt` and `-gt` for numbers.

### Wildcard expansion

Expand with an explicit path, `./*` not `*`: a file named `-r` or `-f` would become an option.

### Eval

Avoid. It munges input and can set variables you cannot check.

### Arrays

Use arrays for lists, particularly argument lists, expanded as `"${array[@]}"`. A single string of
arguments leads to nested quoting and `eval`. Do not use arrays to build complex data structures;
that is the signal to change language.

```bash
declare -a flags
flags=(--foo --bar='baz')
flags+=(--greeting="Hello ${name}")
mybinary "${flags[@]}"
```

Do not fill arrays or argument lists from unquoted command output, as in `files=($(ls /dir))` or
`mybinary $(get_arguments)`: it is glob expanded and split on whitespace.

### Pipes to while

Piping into `while` runs the loop in a subshell, so variables set there are lost. Use process
substitution, or `readarray` (bash 4+) with process substitution.

```bash
last_line='NULL'
while read -r line; do
  [[ -n "${line}" ]] && last_line="${line}"
done < <(your_command)
echo "${last_line}"
```

`for var in $(…)` splits on whitespace, not lines. Use it only when the output cannot contain
unexpected whitespace.

### Arithmetic

- `(( … ))` and `$(( … ))`. Never `let`, `$[ … ]` or `expr`.
- No `$` needed on variables inside: `$(( hr * 3600 + min ))` (a recommendation).
- Use `(( … ))`, not `[[ … ]]`, for numeric comparison.
- Be careful with `(( … ))` as a standalone statement: a zero result is a failure status, so
  `(( i++ ))` from zero can end a `set -e` script.
- Declare integers where possible: `local -i hundred="$(( 10 * 10 ))"`.

### Aliases

Do not use them in scripts; use functions, which do everything aliases do. An alias in double
quotes expands variables once, when it is defined.

## Naming

### Functions

Lower case with underscores. Libraries may namespace with `::`, except where it breaks things such
as interactive completion. `()` is required; the `function` keyword is optional but must be used
consistently in a project. `{` on the same line as the name, no space before `()`.

```bash
my_func() {
  …
}
mypackage::my_func() {
  …
}
```

### Variables

As for functions. Name loop variables after what they loop over: `for zone in "${zones[@]}"`.

### Constants, environment variables and readonly variables

- Constants and exports: upper case with underscores, declared at the top.
- Prefer `readonly` and `export` to the `declare` equivalents; they can be applied one after the
  other.
- A constant may be set at run time or in a condition; make it `readonly` immediately afterwards.

### Source file names

Lower case, underscores if wanted: `maketemplate` or `make_template`, not `make-template`.

### Local variables

Use `local` for function variables. When the value comes from a command substitution, declare and
assign separately, because `local` replaces the command's exit status with its own.

```bash
local my_var
my_var="$(my_func)" || return
```

### Function location

All functions together, just below the constants. Only includes, `set` and constants come before
them. No executable code between functions.

### main

Scripts with at least one other function need a `main`, placed last. The last non-comment line is
`main "$@"`. A short linear script does not need one.

## Calling commands

### Checking return values

Always check, and give informative errors.

```bash
if ! mv "${file_list[@]}" "${dest_dir}/"; then
  echo "Unable to move ${file_list[*]} to ${dest_dir}" >&2
  exit 1
fi
```

For pipelines, `PIPESTATUS` holds each status, and the next command overwrites it (`[` included).
Copy it first if you act on the parts separately:

```bash
tar -cf - ./* | (cd "${dir}" && tar -xf -)
return_codes=("${PIPESTATUS[@]}")
if (( return_codes[0] != 0 )); then
  do_something
fi
```

### Builtins and external commands

Prefer a builtin to a new process: it is faster, more robust and more portable than `sed` or
`expr`.

```bash
addition="$(( x + y ))"
substitution="${string/#foo/bar}"
if [[ "${string}" =~ foo:([0-9]+) ]]; then
  extraction="${BASH_REMATCH[1]}"
fi
```

## When in doubt, be consistent

One style lets people focus on other issues and allows automation. Many rules amount to "pick one
and stop arguing". Consistency is a tie breaker when there is no technical argument or long-term
direction; it does not justify keeping an old style without weighing the new one.
