# Code and interfaces

Condensed from the Google developer documentation style guide (CC BY 4.0), reworded.

Created using Anthropic Claude.

## Contents

- Code in text
- Code samples
- Command-line syntax
- Placeholders
- API reference comments
- Filenames and file types
- Procedures
- UI elements and interaction

## Code in text

Use code font (`code` in HTML, backticks in Markdown) for code-related text in ordinary sentences. It signals verbatim entry, marks boundaries, and sets the entity apart.

Put in code font (not exhaustive):
- Attribute names and values; defined constant values (`"San Francisco"`).
- Class, method, function, enum, and package names; data types; language keywords.
- Command output; command-line utility names (`kubectl`, `gcloud`).
- Database elements (tables, rows, columns).
- DNS record types (`AAAA`), HTTP verbs, status codes, and content-type values.
- HTML and XML element names, without angle brackets: the `script` element.
- Environment variables, filenames, extensions, paths, directories.
- IAM role names, IP addresses, port numbers, namespace aliases.
- Query parameter names and values (`recursive=true`), placeholders.
- Text the reader enters, and UI items named from earlier input (an instance name).
- URLs or domain names used in commands or code.

Use normal font (unless used as input, output, or a code entity):
- Domain names (example.com).
- Product, service, and organization names.
- URLs to open in a browser; preferably link them with descriptive text.

No quotation marks around code unless they're part of the code.

Depends on use
- Booleans: code font for the value (returns `true`); normal font for a condition's outcome ("If true, validates the certificate").
- Utility names: code font for the command (`ftp`, `curl`), normal font for the project or protocol (FTP, the curl project).
- Email addresses: code font as input or output (`alex@example.com`); a normal-font link when it's a contact.

Method names: omit the class unless needed to avoid ambiguity ("call its `get` method", not "`animal.get`").

HTTP status codes
- "an HTTP `400 Bad Request` status code"; drop "HTTP" if implicit. Say "status code", not "response code" or "error code".
- Ranges: "an HTTP `2xx` or `400` status code", or "in the `200`-`299` range". Numbers in code font even without names.

Grammar
- Don't use code elements as English verbs or nouns, and don't pluralize or possessive them. Add a noun and inflect it.
- "Send a `POST` request", not "`POST` the data". "The `ADDRESS` constant's value", not "`ADDRESS`'s value". "an array of `INT64` values", not "ARRAY of INT64".

UI elements: if a UI name qualifies for code font, use code and bold together: In the **Network** list, select **`my-net-2`**.

Android reference comments
- Link the first mention of each API element in a section (code font, `a` element); later mentions are code font only. Very common classes such as `Activity` and `Intent` needn't be linked every time.
- Link `AndroidManifest.xml` elements and attributes to API guide pages; link widget or layout attributes to their entry in the class reference (`Page.html#attr_android:ATTRIBUTE_NAME`).
- Terms used as concepts (activity, service, fragment, view, loader, action bar, intent, content provider, broadcast receiver, app widget) are lowercase, not code. Referring to an actual class or instance: formal class name, linked.
- Link text: the class name for classes; the method name (as fragment) for methods, with class name for static methods, and the full signature to tell overloads apart.

Source: https://developers.google.com/style/code-in-text

## Code samples

- Follow the language's style guide for indentation (usually two spaces; some use four or tabs). This covers code, not commands.
- Wrap at 80 characters, narrower for small windows or print.
- Mark blocks as preformatted: HTML `pre`; Markdown four-space indent (the command-line page also uses code fences).
- Show omissions with a comment in the sample's language (`# Lines omitted here.`), never `...` or `…`. A block with omissions must not be click-to-copy.
- Introduce most samples with a sentence or paragraph: colon if the sample follows immediately; period if something intervenes or the last sentence isn't directly about the sample. Don't end an unrelated "see also" sentence with the colon.
- Follow project-specific style guides where they override (for example, AOSP Java).

Source: https://developers.google.com/style/code-samples

## Command-line syntax

Best practices
- Link the command reference where you introduce the command.
- Show the recommended way with as few optional arguments as possible; leave the full list to the reference.
- Click-to-copy examples must run without editing apart from placeholders: no `[]`, `{}`, `|`, `...`.

Formatting
- Blocks: `pre` or a code fence.
- Over 80 characters: break before characters such as a hyphen, double hyphen, underscore, or quotation mark; indent continuation lines four spaces.
- Every broken line but the last ends with the continuation character: ` \` (Linux, Cloud Shell) or ` ^` (Windows).
- Use placeholders, then list and explain them after the command.
- Option or argument descriptions: punctuate complete sentences; not single words or noun phrases, unless sentences and phrases are mixed.
- `bash` and `sh` quoting: follow the Google shell style guide.

Prompts and output
- Multiple input lines in a block: prefix each with a prompt (`$`); if possible, make it non-selectable.
- No directory path before the prompt. Do add a context indicator when the environment changes (`shell@ $`).
- One-line commands may omit `$`; if the document also has multiline ones, use it everywhere.
- Put input and output in separate blocks.

Syntax notation
- Optional: square brackets, one pair per argument: `gcloud dns GROUP [GLOBAL_FLAG] [FILENAME]`.
- Mutually exclusive (exactly one): braces and pipes: `{FILE_1|FILE_2}`. Alternatives may be multi-part and nest optionals: `{--source=CLOUD_SOURCE --source-url=SOURCE_URL | --bucket=BUCKET [--source=LOCAL_SOURCE]}`.
- Repeatable: `...` with no spaces: `[GLOBAL_FLAG ...]`.

Optional arguments with click-to-copy (pick one)
1. Remove them; keep the common case and link the reference (confirm which matter with PM or support specialists).
2. Give a separate block per variant ("add the `--byol` flag").
3. Put variants in separate tasks or sections.
4. If brackets are unavoidable, say the command has optional parts when you introduce it, and show a concrete runnable example.

Output
- Show it only when useful (value to copy or verify).
- Introduce with "The output is similar to the following:" or "The output is the following:"; customize to point something out.
- Omitted output lines: `...` on its own line, not `…`.

Terminology
- Don't map `gcloud` terms onto Linux ones. Often explaining what the command does beats naming its parts.
- `gcloud`: distinguishes commands from command groups, but docs usually say "command". Flag: anything besides command or group names; flags and commands may take arguments. "Option" is an OK catch-all. A lone `--` separates tool arguments from user arguments.
- Linux: command name, path or argument, options (the hyphen is part of the option), option values, metacharacters (`*`, `?`, `^`) for globbing, pipes (`|`) and redirection (`>`, `<`, `>>`, `<<`).

Signal verbs (process control only; don't swap in synonyms)

| Signal | Verb | Don't substitute |
|---|---|---|
| `SIGKILL` | kill (can't be caught or ignored) | cancel, end, exit, quit, stop, terminate |
| `SIGTERM` | terminate (request; allows cleanup) | cancel, end, exit, quit, stop |
| `SIGQUIT` | quit (from keyboard) | cancel, end, exit, stop |
| `SIGINT` | interrupt | suspend, end, exit, pause, terminate |
| `SIGPAUSE` | pause or sleep until a signal | cancel, interrupt |
| `SIGSUSPEND` | suspend temporarily | pause, exit |
| `SIGSTOP` | stop, resumable by `SIGCONT` | cancel, end, exit, interrupt, quit, terminate |

Source: https://developers.google.com/style/code-syntax

## Placeholders

A placeholder stands for a value the reader replaces, or one that varies in example output. Give it a descriptive name.

Naming
- Uppercase with underscores: `API_NAME`, not `api_name`, `apiName`, `API-name`, `API name`.
- No possessives: not `MY_API_NAME` or `YOUR_API_NAME`.
- Not `x` or `xxx`, except where standard (`2xx` status codes).
- If uppercase-underscore is a bad fit for the context, use another form consistently.

Markup

| Context | HTML | Markdown |
|---|---|---|
| Inline, code | `<code><var>NAME</var></code>` | backticked name wrapped in asterisks: `` *`NAME`* `` |
| Inline, non-code | `<var>NAME</var>` | `*NAME*` |
| Code block | `<pre>` with `<var>` | plain inside a fence (no formatting possible) |

Keep syntax brackets, braces, and ellipses outside the `var` element.

Explaining
- Explain at first use; repeat if the document is long, has many placeholders, or isn't read in order.
- One placeholder: "Replace `BUILD_ID` with the ID of the build."
- Two or more: after the command, write "Replace the following:" and a list, in order of appearance, explaining even the obvious ones:

```markdown
Replace the following:

- `LOCATION`: the location of the reservation
- `ZONE`: a zone close to you—for example, `us-east1`
```

- Descriptions start lowercase after the colon; add examples with an em dash or "such as". Follow list style. HTML items: `<code><var>NAME</var></code>`; for non-code samples, drop `code`.

Placeholders in output
- Mark them with `var`; after the output write "This output includes the following values:" and list them in order of appearance, same format.

Source: https://developers.google.com/style/placeholders

## API reference comments

Provide a complete reference, usually generated from doc comments. Also follow the language's style guide (and AIP-192 for Google APIs).

Required descriptions
- Every class, interface, struct, union, constant, field, enum, typedef.
- Every method, with each parameter, the return value, and each exception.

Strong recommendations
- A 5-20 line code sample at the top of each class or interface page.
- API names, classes, methods, constants, parameters: code font, linked to reference pages.
- String literals: code font inside double quotation marks (`"wrap_content"`).
- Class names spelled as in code; don't pluralize them (`Intent` objects). A class that is also a common word may be lowercase normal font (activities).

Use present tense everywhere.

Classes, interfaces, structs
- First sentence: purpose, adding what the name and signature don't; short and unique (it's extracted into summaries).
- Don't repeat the class name or write "This class will/does".
- No period before the sentence ends (generators truncate): "for example", not "e.g.".
- Then cover invocation or instantiation, key features, best practices, pitfalls.

Members: as brief as possible; link methods that use them.

Methods
- First sentence: the action. Then why and how, prerequisites, exceptions, related APIs.
- Document dependencies (such as permissions) and behavior when missing (throws, returns null).

| Method kind | Start with |
|---|---|
| Does something and returns data | "Adds ... and returns ..." |
| Boolean getter | "Checks whether ..." |
| Other getter | "Gets the ..." |
| Turns on or sets | "Sets the ..." |
| Updates | "Updates the ..." |
| Deletes | "Deletes the ..." |
| Registers for later | "Registers ..." |
| Callback (`on...`) | "Called by ... when ..." then "Subclasses implement this method to ..." |
| Convenience constructor | "Creates a ..." |

The "Sets", "Updates", "Deletes", "Registers", and "Called by" rows apply to methods with no return value.

Parameters
- Capitalized, ending with a period. Non-booleans: start with "The" or "A" if possible.
- Boolean action: "If true, validates the certificate. If false, trusts it."
- Boolean state: "True if the zoom is set; false otherwise."
- In these, no code font or quotes on true and false.
- Defaults: explain each value or range, then "Default: ...".

Return values
- Brief; details go in the class description.
- Non-boolean: "The bird specified by the given ID." Boolean: "True if ...; false otherwise."

Exceptions
- If the generator inserts "Throws": "If no key is assigned." Otherwise: "Thrown when no key is assigned."

Deprecations
- Name the replacement, and the version deprecated in if versioned.
- First sentence carries the key info (only it appears in summaries): "Deprecated. Use `CameraPose` instead." Then why.
- For methods, say how to fix calling code.

Source: https://developers.google.com/style/api-reference-comments

## Filenames and file types

Naming
- Lowercase, hyphen-separated, ASCII alphanumerics: `avoiding-cliches.jd` (not `avoidingCliches`, `avoidingcliches`, `avoiding-clichés`). Underscores hurt search.
- No generic names (`document1.html`).
- Exception: match an existing underscore or case convention in a directory you can't convert (`lesson_4.jd` beside `lesson_1.jd`).
- Exception: generated files or product and API naming conventions may differ.

Referring
- Code font, add the word "file", and use the exact spelling even if it breaks the rules: the `build.sh` file.
- If you show the file's contents, introduce the sample with a sentence naming the file.
- Don't verb file types: "Extract a zip file", not "Unzip".
- Name types formally, not by extension: "a PNG file", not "a `.png` file".

| Extension | Type name |
|---|---|
| `.adoc`, `.md` | AsciiDoc file, Markdown file |
| `.csv`, `.json`, `.yaml`, `.sql`, `.pdf` | CSV, JSON, YAML, SQL, PDF file |
| `.png`, `.gif`, `.svg`, `.tiff`, `.jpg`/`.jpeg` | PNG, GIF, SVG, TIFF, JPEG file |
| `.sh`, `.py`, `.ps`, `.tf` | Bash, Python, PowerShell, Terraform file |
| `.ipynb`, `.wasm` | IPYNB file, Wasm file |
| `.jar`, `.tar`, `.zip` | JAR file, tar file, zip file |
| `.exe`, `.img`, `.txt` | executable file, disk image file, text file |

Source: https://developers.google.com/style/filenames

## Procedures

A procedure is a numbered sequence of steps for one task.

Introduction
- Usually add a sentence giving context beyond the heading; skip it if the heading says it all. Don't repeat the heading.
- Colon if the steps follow immediately; period if material intervenes.
- Imperative is fine ("Customize the buttons:"), as is "To customize the buttons, follow these steps:". Never a fragment ("To customize the buttons:").

Structure
- Single step: a plain sentence, or one bullet with its own intro.
- Sub-steps: lowercase letters; sub-sub-steps: lowercase Roman numerals. A parent step ends with a colon or period, like an intro.
- Generally one action per step. Small sequential menu picks may be chained with `>` in one bold span (**Next > Finish**; see Menu paths). Split long steps.
- One reader decision per step, each its own list item. Use as few steps and interruptions as possible.
- State prerequisites (hardware, software, information) before the task.

Order within a complex step
1. Action.
2. Command.
3. Placeholder explanations.
4. More explanation of the command.
5. Output.
6. Result, in a separate paragraph.

Wording a step
- Include an imperative verb in the first sentence ("Clone the repository", not "You need the ID. Retrieve it.").
- Complete sentences; parallel structure and consistent verb forms.
- Location first, then action: "In Google Docs, click **File > New > Document**." Across procedures under separate headings, restate the location in each first step.
- Goal first, then action: "To start a new document, click ...". If "To ..." could read as optional ("To sort the data by date"), use "Sort the data by date: click ...".
- Action first, then result or justification, same paragraph: "Click **Run**. The results appear." When the result locates the next step, fold it in: "In the **New file** dialog that appears, click **Next**." Avoid piling up bold names.
- Justification example: "Store the private key in a secure location. You need it later."
- Optional step: start with "Optional:", not "(Optional)".
- Include a required Enter in the same step: "type `custom function`, and then press **Enter**."
- No "please". No "above", "below", "right-hand side" (use a screenshot if hard to find; say "preceding" or "following").
- Don't write "run the following command"; say what it does: "In Cloud Shell, deploy the load generator:".
- No keyboard shortcuts as the instruction: "Copy the command, and then paste it", not "Press Ctrl+C".

Choosing and reusing
- Document one method, preferably keyboard-only accessible, then shortest, then in the programming language most of the audience knows. If several are needed, separate them by page, heading, or tab.
- Don't repeat a procedure; refer and link to it.
- Code samples and commands follow their own sections above.

Source: https://developers.google.com/style/procedures

## UI elements and interaction

Task focus
- When practical, state the goal, not the widgets ("Refresh the page", "Expand the **Advanced options** section"). Name elements and gestures when the UI isn't obvious or the audience needs it.

Formatting
- Bold every named element (`b` or `**`, not `strong`): buttons, menus, dialogs, windows, list items.
- No code font or quotation marks; code and bold together only if the item qualifies for code font.
- Don't bold product or feature names unless naming an on-screen element.
- Outside procedures, give location context ("the **Current jobs** section of the service console").
- Follow on-screen capitalization; use sentence case if labels are all caps or inconsistent.
- Drop trailing ellipses from labels: **Browse**, not **Browse...**.
- Don't use UI names as verbs or nouns: "In the **Name** field, enter a name" (or "For **Name**, ..."), not "Name the account"; "click **Save**".
- Focus on function over element type; name the type when it adds clarity. No slang ("hamburger", "zippy").

Terms and forms

| Element | Usage |
|---|---|
| window | Whole app window or openable module; not "page" |
| page | Web page or console subpage; not "window" |
| dialog | Small window in front; not "pop-up window" |
| pane, panel | Region of a window; not window, section, area, column |
| section | Labeled group of controls; not area or column |
| menu | "the LABEL menu"; items are "commands" (not choice, option, menu item; "menu item" OK when documenting UI building). "In the **File** menu, select **Open**." "Drop-down" isn't a synonym |
| navigation menu | Not navigation bar, pane, panel, or window |
| toolbar | Set of action buttons; a button with a menu is a "menu button". Name the toolbar if it helps |
| button | Use the label: "Click **OK**", not the "OK" button |
| tab | "the LABEL tab" |
| text box | "the LABEL box"; user input in code font. Google Cloud and Workspace say "field" |
| list box | "the LABEL list" or "LABEL box", whichever is clearer |
| combo box | "the LABEL box"; verbs: type, select, enter |
| spin box | "the LABEL box"; verb: enter |
| checkbox | "the LABEL checkbox"; select and clear (check/uncheck are ambiguous); state: selected, not selected |
| radio button | Use its label, or the group's: "For **Startup mode**, select an option." |
| expander arrow | Avoid mentioning; else "expander arrow", "expandable section" |
| toggle | Never a verb. "Click the **Wi-Fi** toggle"; if state unknown, say "to the on position" |

Menu paths with `>`
- Only for menu items, not mixed UI elements.
- One bold span around the whole path, nonbreaking space before each `>`, and an accessible label:

```markdown
**View&nbsp;<span aria-label="and then">></span> Tools**
```

Icons
- Use the tooltip name, with the icon before it (nonbreaking space if needed): icon + **Settings and utilities**. Never the icon alone or "the three lines button".
- Empty `alt` if the tooltip matches the icon name.
- Unknown name: inspect the element (`aria-label`, `aria-labelledby`, `aria-describedby`, `label`, `placeholder`, `title`).
- No tooltip: file a bug.

Hard-to-find elements (no directional language)
- Icon plus tooltip name, added context ("On the Cloud Run toolbar, ..."), or a screenshot.

Keyboard
- Keys go in `kbd` (monospace elsewhere): `<kbd>Control+C</kbd>`. A key typed as text input goes in `code`.
- Uppercase letter keys: Control+S.
- Use the key name ("Press Esc"), adding "key" if ambiguous.
- Spell out modifiers (Command, Control, Option, Shift), no symbols. Format `MODIFIER+KEY`, or `MODIFIER+Shift+KEY`.
- Spell out confusable characters (comma, hyphen, period, plus).
- Multiple OSes: macOS in parentheses last: Control+C (or Command+C on macOS).
- Say "keyboard shortcut" or "key combination". "Press" to trigger an action; "type" or "enter" for text.

Prepositions
- "in": dialogs, fields, lists, menus, panes, windows.
- "on": pages, tabs, toolbars.

Verbs: click, choose, drag, enable, enter or type, go to, hold the pointer over, press, select, tap, turn on or off (see the word list for each).

Source: https://developers.google.com/style/ui-elements
