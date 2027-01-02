# Audience and data

Distilled from the Google developer documentation style guide (CC BY 4.0), rewritten and condensed. These are guidelines; check the linked source page when a
point matters.

Contents:

1. Using the guide
2. Highlights
3. Philosophy
4. Content from other sources
5. Accessibility
6. Inclusive documentation
7. Writing for translation
8. Cross-references and links
9. Example data
10. Introducing examples
11. Numbers
12. Mathematical notation
13. Units of measure
14. Dates and times
15. Phone numbers
16. Product names
17. Trademarks

## Using the guide

- Audience: software developers and other technical practitioners.
- Order of authority:
  1. Project-specific style (necessary exceptions, product-only terms).
  2. This guide.
  3. Third-party references: spelling, Merriam-Webster.com; nontechnical style, Chicago Manual of Style (17th ed.); technical style, Microsoft Writing Style
     Guide (check that the advice is not specific to Microsoft products).
- At any level, established usage helps: search your organization's docs or a corpus such as Google Ngram Viewer.
- Apple Style Guide and Red Hat's supplementary guide are useful background, but not part of this style.
- Logos in the source guide mark Android-only or Google Cloud-only guidance.
- Depart from a guideline when doing so improves the content (for example, your domain favors a hyphenated form). Then apply your choice consistently throughout
  the document.
- Start with Highlights, voice and tone, and the text-formatting summary; use the rest as lookup.

Source: https://developers.google.com/style

## Highlights

- Tone: conversational and friendly, not frivolous. Don't pre-announce features or content.
- Write accessibly and for a global audience; use descriptive link text.
- Use second person ("you", not "we") and active voice.
- Use American spelling and punctuation.
- State the condition before the instruction.
- Check the word list for specific terms.
- Sentence case for titles and headings.
- Numbered lists for sequences, bulleted for most other lists, description lists for paired data.
- Use serial commas.
- Code-related text in code font; UI elements in bold.
- Use unambiguous date formats.
- Images: provide alt text; use vector or high-resolution images when practical.

Source: https://developers.google.com/style/highlights

## Philosophy

- The guide records house decisions; it does not claim to be objectively right.
- It is not an industry standard, a competitor or replacement for another guide you follow, a full writing course, or legal advice.
- It does not limit what Google can change in its docs. Not having read a rule does not excuse unethical or unlawful documentation.
- Rationale is usually omitted: many choices rest on accessibility, localization and clarity; some are one good option picked for consistency; and readers
  mostly want a short answer. Occasional explanations appear on the What's new page.

Source: https://developers.google.com/style/philosophy

## Content from other sources

- Don't copy content (text, images, code, logos, speech). Paraphrase in your own words and link.
  - Yes: define the term yourself and link to a source.
  - No: quote a definition from Wikipedia with its URL.
- Unless you know your company owns the asset, don't copy from:
  - Third-party docs, sites, books, blogs, videos, images, podcasts.
  - Dictionaries, encyclopedias, Wikipedia.
  - Open source product docs (licenses range from free use to none).
  - GitHub content (licenses vary by author).
- When in doubt about a license, don't use the content.

Source: https://developers.google.com/style/other-sources

## Accessibility

General
- No ableist language (see Inclusive documentation).
- Everything, including tabs, submit buttons and interactive elements, must be reachable by keyboard.
- Test with a screen reader.
- Use semantic HTML (`em` for emphasis, not just italics); prefer native elements to custom styling.
- Avoid unnecessary font formatting; screen readers announce it.
- Document the product's accessibility features (for example, CLI options for progress bars or box rendering).
- No forced line breaks inside sentences or paragraphs.
- Avoid camel case and all caps where possible.
- Meaning must survive unread punctuation; avoid exclamation marks, question marks and semicolons where possible.
- Use "and", not "&", in headings, text, navigation and tables of contents. OK: UI labels that use "&", space-constrained table headings and diagram labels, and
  code.

Reading ease
- Break up walls of text with paragraphs, headings and lists.
- Aim for fewer than 26 words per sentence.
- Define abbreviations on first use, and again if used rarely.
- Use parallel structure for similar things.
- Put the distinguishing information in a paragraph's first sentence.
- No double negatives or exceptions to exceptions ("You can continue without a path", not "A missing path won't prevent you from continuing").
- Left-align; don't center or justify.

Headings
- Descriptive and unique; level 1 for the page title.
- Follow the hierarchy without skipping levels; change looks with CSS, not with a different level.
- No empty headings; mark headings with real heading elements (`h1`, `#`).

Links, lists, images, media
- Link text must make sense out of context; never "click here" or "read this document".
- Use "see" for references. Explain unexpected behavior (download, new tab, same-page jump).
- Avoid adjacent links; separate them with a character.
- In procedures, make each instruction a list item.
- Every image has an `alt` attribute: a summary of intent, or empty if decorative.
- Never present new information only in an image. Don't repeat images unnecessarily.
- No images of text, code or terminal output. Prefer SVG to PNG.
- Provide captions, transcripts or descriptions for audio and video; captions must be translatable.
- No flickering or flashing content.
- Form submission uses the native `button` element.
- For menu paths written with `>`, add an `aria-label` so screen readers say "and then".

Tables
- Use only when a table is the best format. Introduce it in preceding text.
- Headings in the first row and first column only, using `th`; add `scope` when both exist.
- With more than one row of column headings, use `headers` with unique heading IDs.
- No merged cells (`colspan`, `rowspan`). Avoid tables inside numbered procedures.
- Don't convey information only with images or symbols; give them descriptive `alt` text.

Interactive elements and forms
- Introduce an expander or other control in the text before it ("To see a list of requirements, expand the **Requirements** section").
- Every input has a `label`, placed outside the field.
- Validation errors say what is wrong and how to fix it ("Name is a required field.").

Custom CSS and JavaScript
- Prefer the site's standard styles and scripts.
- Text contrast at least 4.5:1.
- Don't use `visibility:hidden` or `display:none` (hidden from screen readers).
- Avoid mouseover; if used, add focus and blur equivalents.
- Visual order must match DOM and reading order.

Visual cues
- The page must work without sound, with only sound, without images or animation, without color, by keyboard, under magnification, and without punctuation.
- Never rely mainly on color, size, location or other visual cues; pair a state color or icon with a second cue such as a text label.
- Refer to controls by label: "Click **Save**", "Click **Notifications**", not "Click the bell icon". For controls without visible text, use the `aria-label`
  value if possible.
- No directional language: use "earlier", "preceding" or "following", not "above", "below" or "right-hand side". If a control is hard to find, add a screenshot.

Source: https://developers.google.com/style/accessibility

## Inclusive documentation

Gendered and figurative language
- "person-hours" not "man-hours"; "humanity" not "mankind". Watch pronouns in examples.
- Use words in their primary sense. No metaphors, idioms or jargon (for example, don't compare systems as "pets versus cattle").
- Industry terms are fine when widely understood by the audience.

Ableist, graphic and violent language
- Avoid words such as crazy, insane, blind to, blind eye, cripple, dumb, sanity check, dummy.
  - "final check for completeness", "baffling outliers", "slows down the service", "placeholder".
- Prefer precise terms to graphic ones: "stops responding" or "doesn't respond", not "hangs"; "point to" and "click", not "hover" and "hit".
- "STONITH": say "fence failed nodes"; if needed, mention the term once, de-emphasized.
- Exception: established technical terms with no accurate synonym (see word list: terminate, execute).

Precise, objective language
- Avoid simple, simply, easy, easily, quick, quickly (opinion); careful(ly), thorough(ly) (vague or condescending); proper, properly (vague, superior).
- State the check instead: "Run `systemctl status DAEMON_NAME` and confirm the output shows `Active: active (running)`", not "Ensure the daemon is properly
  installed and running".

Diverse examples
- Vary names, genders, ages and locations; use gender-neutral pronouns.
- Avoid US-centric holidays, customs, sports and figures of speech.
- Say "older adults" or "aging population", not "the elderly", "seniors" or "80 years young"; mention age or relationship only when relevant.

Features and users
- Don't divide people (for example, "native speakers" and "non-native speakers"); ask whether it needs saying at all.
- Avoid socially charged technical terms: blacklist, native feature, first-class citizen.

Established non-inclusive terms
- If replacing would confuse, give the old term once in parentheses, then use the replacement: "allowlist (sometimes called a whitelist)", "controller
  (master)".
- Often better to rewrite: "You can allow requests from a range of IP addresses", not "You can allowlist a range".

Non-inclusive names in code
- Never use such a name or keyword outside code font.
- First mention: preferred term plus the code name in code font, in parentheses if possible: "a parent node (which is named `master` in the file)".
- Afterwards use the preferred term; repeat the code name only in code font when necessary.
- Applies to existing entity names and established keywords (`START SLAVE`).

Disability and accessibility
- Don't call people without disabilities "normal" or "healthy"; use nondisabled, sighted, hearing, neurotypical or "person without disabilities".
- Use the terms a community prefers. Person-first is often right ("people with disabilities"), not "the disabled" or "a quadriplegic".
- Exception: many autistic, blind and Deaf communities prefer identity-first language, and capitalization of identities varies. Research it.
- No pity or judgment ("victim of", "suffering from", "wheelchair-bound"): use "living with", "experiencing", "uses a wheelchair".
- No euphemisms: "physically challenged", "special", "differently abled", "handi-capable".

Source: https://developers.google.com/style/inclusive-documentation

## Writing for translation

Docs are in US English. Localization adapts for a country (currency, units); translation changes language; internationalization designs to reduce localization
work.

Simple, short, clear
- "start" not "commence", "so" not "consequently", "use" not "utilize" or "leverage" (OK for a special sense, such as capacity being utilized).
- One word over a phrase: "some" or "many", not "a number of".
- Write short sentences; translations often run longer.
- Avoid phrasal verbs ("uses", not "makes use of"). Exceptions include set up, log in, sign in.

Modifiers
- No more than two nouns modifying another noun. Don't stack modifiers: "A cloud-native DevSecOps pipeline in a hybrid environment", not "A hybrid
  cloud-native DevSecOps pipeline".
- Place "only" next to what it limits: "Request only one token" or "Request no more than one token", not "Only request one token".
- Avoid subjective modifiers (simply, properly, carefully).

Verbs and word meaning
- Present tense, active voice; avoid complex verb forms.
- Avoid participles and gerunds where possible; replace ambiguous "using" with "by using", "that uses" or "you use". "This guide describes how to set up
  replication", not "describes setting up".
- One meaning per word; don't use a word as noun and verb close together. Watch once, while, as, since.
- No directional words in procedures.

Helper words
- Add a noun to code names: "the `example.yaml` file".
- Keep "then", "that", "of": "If the key is not found, then the default value is returned"; "all of the datasets"; "Start the profiler, and then run the app".
- Repeat words when it helps: "If the VM has started and if you're able to connect"; "IAM segmentation and network segmentation".
- Don't drop relative pronouns: "the rules that you previously defined".

Abbreviations, pronouns, apostrophes
- Define abbreviations at first use.
- Replace ambiguous pronouns with the noun.
- Don't form plurals with 's, don't pluralize or possess trademarked names, and avoid uncommon contractions.

Address the reader
- "you", not "the user" or "they" (unless you mean the users of the reader's software).
- Give context; don't assume knowledge.
- Prefer saying what the reader can do over what they can't.

Consistency
- One term per concept, with the same capitalization.
- Standard phrases for links, output and code sample introductions.
- Subject, verb, object; subject and verb near the start; condition first.
- Parallel list items with consistent capitalization and punctuation.
- Consistent bold, italics and capitalization.

Culture
- Unambiguous dates and times.
- No holidays, customs or sports unless known worldwide; diverse example names.
- No colloquialisms, idioms or slang ("ballpark figure", "back burner"); no humor.
- No seasons or other location-dependent references.
- Use screenshots and text inside figures sparingly (images aren't translated); put new information in text.

Source: https://developers.google.com/style/translation

## Cross-references and links

Choosing links
- Links are mostly for nonessential information. Each one adds a decision and a chance to leave.
- Prefer a definition, short explanation or a couple of steps on the page. For third-party standards or software, give the basics and link rather than
  documenting them fully.
- One link per destination per page. A second is OK for a different section, a very long page, or separate entry points (procedure and troubleshooting).
- Link to the most relevant page and heading; don't give several links for one job.

Link text
- Short, unique, descriptive: either the exact page or heading title, or a description capitalized as part of the sentence.
- Important words first; not a whole sentence; same text never points to different targets.
- Never "this document", "this article", "click here".
- No URLs as link text, except in some legal documents.
- Include both long form and abbreviation inside the link: "[Google Kubernetes Engine (GKE)]".
- Include the noun with code items ("the `gcloud instances create` command", "the `--hostname` flag") unless awkward or redundant. For a series, one shared
  noun: "the `GET`, `HEAD`, and `OPTIONS` methods".

Introductions and purpose
- Separate-sentence form: "For more information, see X." or "For more information about Y, see X." Use "about", not "on".
- Make the reason for the link clear, adding "about ..." when needed, without repeating the link text. In running text, the condition can supply the reason ("If
  your file is CSV, then ...").

Unexpected behavior
- Downloads and email links: say so in the link text, with file type ("download the security features PDF", "send email to Technical Support").
- Same-page links: "see the X section of this document".
- Section on another page: ordinary cross-reference form. If its title matches one on the current page, add context (see Install libraries in "Building
  ...").
- Open in the current tab; don't force new windows. If you must, say "(opens in a new tab)".
- No external-link icons. If leaving the domain matters, say it in text ("see the Wikipedia page about ...").

Punctuation and styling
- Keep surrounding punctuation outside the link.
- No quotation marks around link text.
- Unlinked references: quotation marks for a section, short work or episode; italics for a book, film or series.
- Avoid external links in navigation; put them on a page. If unavoidable, make leaving clear.
- Site CSS: links contrast with text and are underlined (nothing else is); visited links change color, using color-blind-safe colors.

Source: https://developers.google.com/style/cross-references

## Example data

- Never use real domains, email addresses, people's names, phone numbers, project names, card numbers or other PII. Use fictitious values or placeholders
  (`USER_ID`, `EMAIL_ADDRESS`).

Domains and email
- `example.com`, `example.org`, `example.net`, or Google's documentation domains: `altostrat.com`, `examplepetstore.com`, `example-pet-store.com`,
  `myownpersonaldomain.com`, `my-own-personal-domain.com`, `cymbalgroup.com`.
- Internationalized domains: copy from the IDN test TLD list.
- Email: example domain plus example person name (`dana@example.com`); role addresses such as `support@example.net` are fine. No real person, product or
  invented names.

People
- Given names: Alex, Amal, Ariel, Bola, Charlie, Cruz, Dana, Dani, Hao, Ira, Izumi, Jie, Kai, Kalani, Kim, Kiran, Lee, Lucian, Luka, Mahan, Noam, Nur, Quinn,
  Raha, Rosario, Sasha, Tal, Taylor, Tristan, Yuri.
- Surnames: initial only ("Quinn N.").
- Use they/their; specify gender only when integral, avoid gender binaries, and check that a name doesn't carry a conflicting gender connotation.
- Don't let roles map to stereotypes (executives by gender, engineers by ethnicity).
- Use Alice and Bob only when the technical specification you document uses them, and then use only names from that cast.

Organizations, addresses, projects
- Company: "Example Organization"; to distinguish two, "Enterprise Example Organization" and "Startup Example Organization".
- Phone: 800-555-0100 through 800-555-0199 (see Phone numbers).
- Street addresses, fictional only: "1800 Amphibious Blvd., Mountain View, CA 94045"; "Avenida da Pastelaria, 1903, Lisbon, 1229-076"; "8 Rue du Nom Fictif, 341
  Paris".
- Projects: meaningful names that fit the reader's environment (`staging`, `frontend-development`, `production-1`); no `foo`, `bar`, `baz`.
- Service account numeric ID: `123456789012345678901`.

IP addresses

| Version | Addresses | Ranges |
|---|---|---|
| IPv4 (RFC 5737) | `192.0.2.0`-`255`, `198.51.100.0`-`255`, `203.0.113.0`-`255` | each as `/24` |
| IPv6 (RFC 3849) | for example `2001:db8::`, `2001:db8:1:1:1:1:1:1` | `2001:db8::/32` |

Source: https://developers.google.com/style/examples

## Introducing examples

| Position and length | Do | Don't |
|---|---|---|
| Short or medium, end of sentence | Comma, parentheses or em dash: "a strong algorithm, such as AES-256" | Semicolon; ", for example, `x`" or "; for example, `x`" |
| Short, mid-sentence | Set off with dashes, commas or parentheses: "a hex number (for example, `228B22`), and then click **OK**" | A long clause inside the parentheses |
| Longer | A separate sentence: "... For example, you could tag instances with `env:prod`." | Cramming it mid-sentence |

- "such as", "like" and "for example" all work in the right position.
- To give an example value at the end of an instruction, use an em dash: "Enter a name for the instance—for example, `my-instance-99`." Don't use
  "(for example, `my-instance-99`)" there.

Source: https://developers.google.com/style/format-examples

## Numbers

Words
- Spell out zero through nine (except as listed under Numerals).
- Spell out a number that starts a sentence, or rearrange. Starting with a four-digit year is acceptable but not ideal.
- Spell out a number followed by a numeral ("fifteen 100,000-byte files"; but "15 of the 100,000-byte files").
- Spell out casual approximations ("thousands of combinations", "a million songs").
- Spell out all ordinals: "first", "twelfth", "forty-third", not "1st", "43rd".

Numerals
- 10 and greater.
- Always, even below 10: versions; technical quantities (memory, disk, queries, limits: "6 queries per second", "128 bits"); page, chapter and section numbers;
  step numbers (avoid referring to steps if possible); prices; unitless numbers as in math; negatives; most fractions; percentages; dimensions; decimals;
  measurements ("8 pixels"); ranges.
- Also below 10 when the same sentence has a number above 9 ("15 options but 6").
- Keep number and noun together with a nonbreaking space when it matters.

Format
- Commas group thousands, including four-digit numbers ("2,000"); period for decimals; no grouping right of the decimal point ("$0.006653", not "$0.006,653");
  never space separators.
- Decimals below 1 take a leading zero ("0.3 inches"); decimals take plural units ("1.0 inches").
- Fractions: prefer decimals ("0.75"). In words, hyphenate numerator to denominator unless one is already hyphenated ("two-fifths", "five sixty-fourths", "one
  and one-half").
- Percent: "40%" with no space; at the start of a sentence, "Forty percent".
- Ranges: hyphen without spaces, not an en dash ("2012-2016"). With units, use "to" (see Units).
- Suspended hyphens: "one-, two-, or three-hour intervals".
- Roman numerals: avoid; OK for sub-steps in numbered procedures.
- US currency: leading "$"; make the currency's country clear (see Units).
- Dimensions: lowercase x, no spaces ("192x192").
- Exponents: standard notation, no space before the exponent (2<sup>3</sup>).
- Tie numbers to practical meaning (for example, link a pricing calculator for added fees).

Source: https://developers.google.com/style/numbers

## Mathematical notation

Entities: use HTML entities, not look-alike keyboard characters. Keyboard `+`, `=` and `/` are fine.

| Symbol | Entity | Symbol | Entity |
|---|---|---|---|
| minus | `&minus;` (never a hyphen) | times | `&times;` |
| not equal | `&ne;` | plus-minus | `&plusmn;` |
| minus-plus | `&mnplus;` | less, greater | `&lt;`, `&gt;` |
| approximately | `&asymp;` | not approximately | `&nap;` |
| congruent | `&cong;` | less or equal | `&le;` |
| greater or equal | `&ge;` | identical | `&equiv;` |
| not identical | `&nequiv;` | square root | `&radic;` |
| summation | `&sum;` | dot, asterisk operator | `&#8729;`, `&#42;` |

- Multiplication: `&times;`; the dot or asterisk operator only to match the UI; never `*` in prose. Omit the sign (_ab_) if unambiguous.
- Operators: not italic; `&nbsp;` on both sides and between components.
- Variables: italic. HTML `<i>x</i>&nbsp;&ne;&nbsp;<i>y</i>`; Markdown `_x_&nbsp;&ne;&nbsp;_y_`.
- Short expressions go inline; put them on their own line if wrapping is awkward.
- Fractions: as under Numbers; prefer decimals.
- Exponents and subscripts: `<sup>` and `<sub>` (also in Markdown: `2<sup>3</sup>`); never `^`.
- Notation may replace words in running text ("Check whether _a_ > _b_"). Use words when notation reads badly or is ambiguous ("multiplying the length by the
  width").
- Complex or multiline math: use a math renderer (follow its rules), diagrams or images. Charts help compare statistics and percentages. (Accessibility rules
  still require a text equivalent.)

Source: https://developers.google.com/style/mathematical-notation

## Units of measure

- Nonbreaking space between number and unit, in HTML and Markdown: `64&nbsp;GB`, `25&nbsp;mm`. Not `64GB` or a breakable space.
- No space for currency, percent or angle degrees: `$10`, `£25`, `65%`, `180°`.
- Temperature: space before the degree symbol, none after: `50&nbsp;&deg;C`. Kelvin has no degree symbol: `300&nbsp;K`.
- Number plus abbreviated unit as a modifier takes no hyphen unless needed for clarity ("200 GB disk"); a spelled-out unit is hyphenated ("128-bit
  system").
- Ranges: repeat the unit and use "to": "-40 °C to 85 °C", not "-40-85 °C". Symbols and abbreviations count as units; nouns such as "file" don't.
- Multiplied units are hyphenated: "vCPU-hours", "person-hours".
- "k" for thousands: no space, and name what is counted ("55k download operations").
- Currency: if ambiguous, add an indicator ("US$10").
- Rates: "per", not "/" ("requests per day"); "/" only when space is tight, such as a table. Shorten to "p" only in established forms (Gbps, MBps), not "Gb/s".
- Bytes: use the system the technology uses. Decimal: kB, MB, GB (powers of 1000). Binary: KiB, MiB, GiB (powers of 1024). Don't write MB when you mean MiB.

Source: https://developers.google.com/style/units-of-measure

## Dates and times

Times
- 12-hour clock, unless the feature, UI, command or code uses 24-hour; then use 24-hour throughout the page.
- Exact times where possible; "noon" and "midnight" are fine.
- "3:45 PM": capital AM or PM with one space; drop ":00" ("3 PM").
- Ranges: hyphen without spaces ("5-10 minutes ago").

Time zones
- Avoid unless necessary. Say if it is the reader's local time ("10 AM your local time").
- When needed, follow the UI's timestamp format if one exists.
- Otherwise spell out the region name, with UTC or GMT offset in parentheses: "US and Canadian Pacific Standard Time (UTC-8)". No time zone abbreviations.
- For an event whose time doesn't shift with daylight saving, name the zone without a UTC offset.

Dates
- "January 19, 2017"; with weekday, "Tuesday, April 27, 2021". Full names, four-digit year.
- Month and year: no comma ("January 2017").
- Mid-sentence full date: comma after the year ("The January 19, 2017, release").
- Abbreviate only to save space (headings, tables): three letters, no period, whole date ("Mon, Sep 3, 2018", not "Mon, September 3, 2018"), applied
  consistently.
- Avoid numeric dates; order differs by region. If required, use `YYYY-MM-DD` with hyphens, and in invented dates pick a day above 12 (`2017-04-15`). Never
  `04/06/2017` or `02.12.2017`.
- Date before time: "May 4, 2009, at 6 PM"; "2017-04-15 at 3 PM".
- No seasons. Use months, quarters or temperature ("In November and December", "During warmer months").

Source: https://developers.google.com/style/dates-times

## Phone numbers

- Examples: 800-555-0100 through 800-555-0199. Never a real number as an example.
- Keep on one line with nonbreaking hyphens (HTML and Markdown): `415&#8209;555&#8209;0132`.
- North American (NANP) numbers: hyphens between area code, exchange and line number; no parentheses.
- Other countries: include country and area codes, with "+" directly before the country code (it replaces the exit code): "+1-415-555-0132".
- Extensions: "415-555-0132, extension 987".
- These are display formats, not guidance on entering numbers into a product.

Source: https://developers.google.com/style/phone-numbers

## Product names

- Follow official capitalization for brands, companies, products, services, features and community terms (Kubernetes: "A Job creates one or more Pods").
- Google product names are generally title case; match a UI label when referring to one.
- Lowercase official names stay lowercase even at the start of a sentence; better to rephrase ("You can use macOS to run the app").
- Feature names are lowercase unless officially capitalized; if unsure, follow existing docs; match UI labels.
- Don't shorten Google product names, except to match a UI label, and then make clear which product you mean. A general term can carry the discussion once
  established ("the service mesh").
- No "the" before a product name ("Using Cloud Datastore"), except when the name modifies a noun ("The Cloud Datastore options page", "The Google Cloud
  console"). Use "the" before tool and API names ("the Transcoder API", "the `gcloud` CLI").
- With "a" or "an" before a product modifier, match the sound of the name ("An Anthos Service Mesh environment").
- "the Compute Engine service" is OK; if "services" is ambiguous, use product names.
- Don't use product or feature names as verbs.
- Possessives: see the possessives page (don't possess product or feature names).

Source: https://developers.google.com/style/product-names

## Trademarks

- Follow the owner's marking, attribution and usage rules (for Google marks, Google's brand guidelines).
- Use a trademark only as a modifier of a noun: "a Chromebook notebook computer", not "a Chromebook".
- Never a verb, possessive or plural, and never altered ("Chromebook's features" is wrong).

Source: https://developers.google.com/style/trademarks

Created using Anthropic Claude. Keep this line on internal versions until a human has reviewed and verified the content.
