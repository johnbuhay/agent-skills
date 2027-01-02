# Language and grammar

Rules distilled, in new wording, from the Google developer documentation style guide (content licensed CC BY 4.0). Check the linked page
when a case is not clear.

Created using Anthropic Claude. Keep this line on internal versions until a person has reviewed and verified the content.

## Contents
- Voice and content: Tone; Excessive claims; Future features; Timeless documentation; Prescriptive documentation; Jargon; Anthropomorphism
- Grammar: Active voice; Tense; Person; Pronouns; Sentence structure; Paragraph structure; Articles; Prepositions; Contractions
- Words: Abbreviations; Capitalization; Pluralization; Possessives; Verbs in reference docs
- Punctuation: Periods; Commas; Colons; Semicolons; Dashes; Hyphens; Ellipses; Parentheses; Quotation marks; Slashes

## Tone
- Be conversational, friendly and respectful, like a knowledgeable friend. Not stiff, pushy, slangy or jokey. Write a bit tighter than you
  speak.
- Some personality is fine, but readers are often in a hurry. Information comes first.
- Write for a global audience: simple, consistent wording and no culture-specific references.
- Avoid:
  - buzzwords and jargon
  - cuteness, wackiness and current pop-culture references
  - metaphors and other figurative or ableist language
  - filler such as "please note" or "at this time"
  - choppy or long-winded sentences, and many sentences with the same opening ("You can", "To do")
  - exclamation marks (see Periods)
  - "let's ..." phrasing
  - "simply", "easy", "it's that simple" or "quickly" in procedures
  - internet slang (tl;dr, ymmv)
  - anything that insults or denigrates a group
- Don't say "please" in instructions.
  - No: "To view the document, please click **View**."
  - Yes: "To view the document, click **View**."
- Register check:
  - Too casual: "Then BOOM, just garbage-collect, and you're golden."
  - Right: "To clean up, call the `collectGarbage` method."
  - Too formal: "Completion of the task requires the following prerequisite: ..."
- Techniques: ask "what am I trying to say?", read awkward sentences aloud, use transitions ("though", "this way") without overusing stiff
  ones ("nonetheless"), ask a colleague. If the tone still isn't right, make sure the information is clear and direct.

Source: https://developers.google.com/style/tone

## Excessive claims
An excessive claim is one about performance or cost that readers can't verify from available data, a security claim that one incident would
disprove, or a subjective or disparaging remark, especially about third-party products.

- Judge the claim against what might be true later, not only today.
- Avoid "best", "simplest", "fastest", "never" and "always". Use "ensure" and "guarantee" only when the outcome can be guaranteed.
- Give the source for specific performance figures.
- Say a feature "helps with" or "is designed for" security, not that it prevents attacks.
  - No: "Our product prevents account takeovers from phishing."
  - Yes: "Using our product is part of a strategy that helps prevent account takeovers from phishing."
- Claims about competitors can be wrong or go stale. Describe the mechanism and link to data.
  - No: "Our product is faster than ExampleCorp's."
  - Yes: "Our product distributes data in memory across a cluster, so it can be faster for this scenario. See the performance comparison."

Source: https://developers.google.com/style/excessive-claims

## Future features
- Don't document or hint at features or products that don't exist yet.
- Don't pre-announce anything unless legal counsel has approved it.

Source: https://developers.google.com/style/future

## Timeless documentation
Describe how the current version works, not how it differs from the past or might change. This cuts maintenance and assumes no knowledge of
earlier versions.

- Avoid in product and reference docs: as of this writing, currently, does not yet, eventually, existing, future, in the future, latest,
  new, newer, now, old, older, presently, at present, soon.
  - No: "These new subcommands let you ..."  Yes: "These subcommands let you ..."
  - No: "The emulator now supports ..."  Yes: "The emulator supports ..."
  - No: "... aren't currently supported"  Yes: "... aren't supported"
- Why: some imply plans ("eventually", "at present"), some are already implied ("currently"), some expire ("soon", "latest"), some assume
  prior knowledge ("new").
- If you must say "new", anchor it to a date or version: "The January 14, 2021 release of BigQuery includes a new resource panel."
- Exceptions:
  - Time-stamped content (release notes, blog posts, press releases) can use time words.
  - Procedures can use them for a change of state: "The VM goes offline soon after you send the shutdown command."

Source: https://developers.google.com/style/timeless-documentation

## Prescriptive documentation
Recommend a path instead of listing options, especially for complex tasks.

- State a clear purpose, and write headings and content to serve it.
- Choose scenarios, procedures and sample commands for the most common use case.
- Avoid "should", which leaves the reader unsure whether something is optional.

| Meaning | Write |
|---|---|
| Required action | "must", or an imperative: "Do the following before you continue." |
| Recommended action | "We recommend ..." or "Google recommends ..." |
| Optional action | "can" |
| Expected outcome | State it: "The process returns 10 items." |
| Possible outcome | "might" or "can": "The process can take about 30 minutes." |
| State of something | Say which: you must set it, the server sets it, or how to change it |

- Exception: "should" is acceptable for a generally recognized recommendation ("You should use a strong password").
- No: "The value should be true."  Yes: "You must set the value to `true`." or "The server sets the value to `true`."
- No: "The button should conform to the size guidelines."  Yes: "Ensure that the button conforms to the size guidelines."
- No: "Here's what you should do."  Yes: "Perform the following steps."

Source: https://developers.google.com/style/prescriptive-documentation

## Jargon
Jargon is a group's specialized or figurative shorthand ("swim lane", "break-glass"), including overloaded words such as "solution",
"support" and "workload". It hurts translation, newcomers and inclusivity. Some is fine when the audience knows it or searches for it.

Before you keep a term:

1. Write around it if search doesn't need it. "Hold a post-mortem" becomes "When the project is finished, review which processes worked."
2. Use a more specific term: "affected area" (blast radius), "import" or "load" (ingest), "pre-built" (off-the-shelf). Always replace or
   avoid terms the word list marks "Don't use".
3. If used once, describe it in plain words with the term in parentheses, or link a trusted definition: "move the task earlier in the
   process (also known as *shifting left*)".
4. If used throughout, define it in parentheses on first use, or link: "a cold standby (a backup system identical to the primary)".
5. If it is a literal in a command or code, use it only to refer to that code item, in code font.
   - No: "Add a user to the whitelist by entering `whitelist adduser EMAIL_ADDRESS`."
   - Yes: "Add a user to the allowlist (`whitelist`) by entering `whitelist adduser EMAIL_ADDRESS`."

Source: https://developers.google.com/style/jargon

## Anthropomorphism
- Don't give software or hardware human qualities. It is figurative and harder to translate.
  - No: "A `Delimiter` object tells the splitter where a string should be broken."
  - Yes: "A `Delimiter` object specifies where to split a string."
  - No: "The PC sees a new device."  Yes: "The PC detects a new device."

Source: https://developers.google.com/style/anthropomorphism

## Active voice
- Make the doer the subject, so readers know whether they, the server or a user acts.
  - No: "The service is queried, and an acknowledgment is sent."
  - Yes: "Send a query to the service. The server sends an acknowledgment."
- Adding "by ..." to a passive sentence is still weaker than recasting it.
- Passive is acceptable, if context keeps the meaning clear, to:
  - emphasize the object: "The file is saved."
  - downplay the actor: "Over 50 conflicts were found in the file." (not "You created over 50 conflicts")
  - skip an irrelevant actor: "The database was purged in January."

Source: https://developers.google.com/style/voice

## Tense
- Use present tense for general behavior.
  - No: "The server will send an acknowledgment."  Yes: "The server sends an acknowledgment."
- Use "will" for something that really happens later: "The file will be archived the next time the backup runs." Asynchronous delivery
  counts: "A message is sent that will notify subscribers."
- Don't use "will" for how a feature will behave after a future release.
- Don't use hypothetical "would".
  - No: "You can send an unsubscribe message. The server would then remove you."
  - Yes: "If you send an unsubscribe message, the server removes you from the list."

Source: https://developers.google.com/style/tense

## Person
- Address the reader as "you", not "we" or "let's". The reader is the one doing the task or deciding.
  - No: "Let's add a description to our table."  Yes: "Consider adding a description to your table."
- Use "user" only for users of the software the reader builds.
  - No: "This document shows the user how to ..."  Yes: "This document shows you how to ..."
- Use the imperative for instructions ("Click **Submit**."). In running text, use it after you establish who is addressed; consider whether
  it belongs in a numbered procedure instead.
- Use third person for what software or end users do, for example facts about API elements.
- "We" is fine for the authoring organization if the referent is clear: "Example Organization provides A and B, but we don't provide C."
- Decide who "you" is (developer, sysadmin) and stay consistent. An audience statement near the top can help.

Source: https://developers.google.com/style/person

## Pronouns
- Make each antecedent unambiguous.
  - No: "If you type text in the field, it doesn't change."
  - Yes: "If you type text in the field, the text doesn't change."
- Follow "this" and "these" with a noun: "Set this value to `true`", not "Set this to `true`".
- Use singular "they" for a person of unknown gender. No generic "he" or "she", "he/she" or "(s)he". Use a gendered pronoun only for a
  person of that gender.
- Keep optional "that" and "which" words when they remove ambiguity.
  - No: "the link you want to open"  Yes: "the link that you want to open"
  - No: "parameters, described below"  Yes: "parameters, which are described below"
- Avoid "I", "we", "us", "our". Exceptions: FAQ questions, a first-person author's comments, and "we" for your organization after you name
  it.
- "that" introduces a restrictive clause, with no comma: "The echidna that has a long snout is furry" (that particular one).
- "which" introduces a nonrestrictive clause, after a comma: "The echidna, which has a long snout, is furry" (all echidnas).
- For people, "who" can replace "that"; if unsure, "that" is generally OK.
- "whose" works for people, animals and things.

Source: https://developers.google.com/style/pronouns

## Sentence structure
- Put the condition, circumstance or goal before the instruction, so readers can skip what doesn't apply.
  - No: "Click **Delete** if you want to delete the document."
  - Yes: "To delete the document, click **Delete**."
  - No: "See [link] for more information."  Yes: "For more information, see [link]."
  - Yes: "If your app is in one of these regions, custom domains might add latency."

Source: https://developers.google.com/style/sentence-structure

## Paragraph structure
- One idea per paragraph, in as few words and sentences as possible.
- Lead with the key point. Readers scan.
- More than 5 or 6 sentences suggests splitting or cutting. Exception: keep a single idea together even if longer. One-sentence paragraphs
  are fine.
- Don't lengthen sentences to reduce the sentence count.
- Left-align. Don't center, justify or right-align.
- Don't force line breaks inside sentences or paragraphs.

Source: https://developers.google.com/style/paragraph-structure

## Articles
- Keep "a", "an" and "the", including in headings and titles. It helps readers and translators.
  - No: "Create VM instance"  Yes: "Create a VM instance"
- For articles before product names, see the product names page. For "a" or "an" before an abbreviation, see Abbreviations.

Source: https://developers.google.com/style/articles

## Prepositions
- Ending a sentence with a preposition is fine when it reads best.
  - No: "the language with which you're interacting"
  - Yes: "the language you're interacting with"
- Include prepositions that add clarity, cut unneeded ones, and don't pile them up.
- For prepositions used with UI elements, see the UI elements page.

Source: https://developers.google.com/style/prepositions

## Contractions
- Use common two-word contractions: "you're", "don't", "there's".
- Prefer negative contractions ("isn't", "can't"). A scanning reader can miss a separate "not".
- To stress a negative, format it ("is _not_"), though emphasis is rarely needed.
- Don't invent contractions ("guides're", or "browser's" for "browser is").
- Don't use three-word contractions ("mightn't've").

Source: https://developers.google.com/style/contractions

## Abbreviations
Covers acronyms, initialisms and shortened words ("acronym" is fine for the first two).

- Use abbreviations only when they save the reader time. Use standard ones.
- "app", "demo" and "sync" are words, not abbreviations: no period. If unsure, check the word list, then ask whether people say it as a
  word.
- Don't abbreviate terms outside the document's main topic: in an IoT doc, write "low Earth orbit", not "LEO".
- Be wary of specialist abbreviations.

Spelling out:

- Spell out an unfamiliar abbreviation on first use, then add it in parentheses: "Border Gateway Protocol (BGP)". Use only the abbreviation
  afterward.
- If it appears once, include the abbreviation only if it is as familiar as the full term.
- If the first use is in a title or heading, you can abbreviate there and spell it out in the first paragraph after it.
- Weigh the audience. Spelling out helps translation and non-native readers. Skip it when readers know the term, or when expanding it
  explains nothing (PDF).
- Rarely need spelling out: AI, API, DVD, HTML, PC, RAM, REST, URL, USB, file formats (PDF, XML) and units (MB, MiB, GB, GiB).
- When introducing one, italicize both the term and abbreviation: "_Border Gateway Protocol (BGP)_".
- Capitalize the long form only if it is a proper noun or conventionally capitalized: "data manipulation language (DML)".
- Include the abbreviation in link text.

Don't use:

- "i.e." or "e.g."; write "that is" or "for example".
- "etc." in most lists (acceptable sometimes; rephrasing is usually better).
- Internet slang (tl;dr, ymmv, RTFM).
- Short forms of common words ("approx.") or symbols for words: "10 times faster", not "10x".
- Abbreviations as verbs: "Use SSH to log in", not "ssh into".

Periods:

- None in acronyms or initialisms.
- Put one after a shortened word, except date and time abbreviations.
- None after short forms spoken as words, or in country, US state or DC abbreviations.

Indefinite articles: choose "a" or "an" by how your audience usually pronounces the term. The word list prefers "a SQL", "a FHIR" and "an
SAP". For plurals, see Pluralization.

Source: https://developers.google.com/style/abbreviations

## Capitalization
- Follow American English rules. Capitalize only for a reason.
- Don't rely on case to carry meaning (Kubernetes "Pod" versus "pod").
- No all caps except official names, all-caps abbreviations and code.
- No camel case except official names and code.
- Capitalize product names as officially written.
- Titles and headings: sentence case (first word, first word after a colon, proper nouns). No final period.
- Referring to a title or heading from a doc that follows this guide: use sentence case even if it is in title case. For other sources, keep
  their capitalization.
- After a colon, start lowercase unless the text is a proper noun, a heading, a quotation, or follows a label such as "Caution" or "Note".
- Sentence case for captions, image labels and callouts, list items, glossary definitions, and all table content.
- Glossary and index terms are lowercase unless otherwise requiring capitals.
- Hyphenated word starting a sentence or heading: capitalize only the first element, unless a later one is a proper noun or adjective.
- Don't name casing styles ("camel case", "snake case"). State the rule and give an example: "no spaces between words, each word
  capitalized, for example `AssertionAccount`".

Source: https://developers.google.com/style/capitalization

## Pluralization
- Use regular US English plurals. Never form a plural with 's.
- Match the verb to the true subject.
  - No: "The efficiency of algorithms depend on ..."  Yes: "... depends on ..."
  - Yes: "The number of entries is accurate."  "The workloads with this label represent ..."
  - No: "Authentication and authorization is handled by ..."  Yes: "... are handled by ..."
  - Yes: "The request payload and header information are logged."
  - Yes: "Either the API keys or service account wasn't authenticated."
- "one or more" takes a plural ("If one or more tests fail"). Rewording can be clearer ("If any one test fails").
- "more than one" takes a singular: "more than one instance".
- Abbreviations: "APIs", "IDEs", not "API's". After s, sh, ch or x add "es": "OSes".
- Match number when expanding: "virtual machines (VMs)", not "virtual machines (VM)".
- Spelled-out units: singular only for exactly one ("1 degree"; "0 degrees", "0.5 degrees").
- Unit abbreviations stay singular ("64 GB"), with a preferably nonbreaking space after the number.
- Don't pluralize product, feature or company trademarks.
- Don't pluralize class names; add a plural noun: "`Intent` objects", not "`Intent`s" or "`Intents`".
- No "(s)" or "(ren)" plurals. Pick singular or plural consistently; if both matter, write "one or more".
  - No: "Find your API key(s)."  Yes: "Find your API key."

Source: https://developers.google.com/style/pluralization

## Possessives
- Singular noun, even ending in s: add 's ("the storage class's quota").
- Plural ending in s: add only an apostrophe ("the models' capabilities").
- Plural not ending in s: add 's.
- If it reads awkwardly, rewrite: "the business data"; "the rule that the FTC issued".
- Don't make a possessive of a product, feature or trademark name, yours or others', when describing function or performance.
  - No: "monitor Google Search's performance"
  - Yes: "monitor Google Search performance" or "the performance of Google Search"
- Company names can take 's ("Google's new office"), but not when used as a trademark.
- Don't make a possessive of a code item.
  - No: "`wordCount`'s return value"
  - Yes: "the `wordCount` method's return value" or "the value returned by `wordCount`"

Source: https://developers.google.com/style/possessives

## Verbs in reference docs
- Start a method description with what the method does (third person, ending in -s), not an imperative for the developer.
  - No: "`tasks.insert`: Create a new task on the list."
  - Yes: "`tasks.insert`: Creates a new task on the list."

Source: https://developers.google.com/style/reference-verbs

## Periods
- End complete sentences with a period, unless they are questions. Lists have their own rules on the lists page. One space between
  sentences.
- No period after headings. For captions and alt text, see their own pages.
- Use a period as the decimal point.
- Keep periods away from URLs and file paths: avoid URLs in text, move the URL off the end of the sentence, or put it on its own line with
  no period. A styled link is less ambiguous. If a period does follow a URL, add no space before it.
- Put periods inside closing quotation marks, even if not part of the quote. No added period if the quote ends in "?" or "!". Literal
  strings are the exception (see Quotation marks).
- Parentheses: period outside when they end a sentence; inside when they hold a whole sentence.
- Abbreviations: see Abbreviations.

Exclamation points:

- Avoid them; they can seem unprofessional or alarming and translate badly.
- Never in concept or reference docs.
- Avoid in procedures: "The VM is created."
- Acceptable: required code syntax (`!=`), exact error or log strings, sparingly for milestones in tutorials, and occasionally in blog
  posts.

Source: https://developers.google.com/style/periods

## Commas
- Use the serial comma: "zones, regions, and multi-regions".
- Put a comma after an introductory word or phrase: "Finally, only groups with parameters appear."
- Two independent clauses joined by and, but, or, nor, for, so or yet: comma before the conjunction, unless both are very short ("Type your
  ID and click OK.").
- Independent plus dependent clause joined by a conjunction: no comma ("Flags are plain variables and can be read directly") unless it
  prevents misreading ("The manager acknowledged the last member who entered, and started the meeting").
- Comma before "which" in a nonrestrictive clause.
- Before a conjunctive adverb ("however", "therefore", "otherwise") use a semicolon, period or dash, and put a comma after it.
  - No: "The variable must have a value otherwise the server returns an error."
  - Yes: "The variable must have a value; otherwise, the server returns an error."
- No comma before "because" unless it starts a nonrestrictive clause. Add one when the clause is an added explanation: "You can reuse the
  key name, because each set of keys is independent."
- For commas in numbers and examples, see the numbers and examples pages.

Source: https://developers.google.com/style/commas

## Colons
- A colon signals that closely related information follows.
- Before a list, the lead-in must be a complete sentence.
  - No: "The fields are:"  Yes: "The fields are defined as follows:"
- Lowercase the next word, except as listed under Capitalization.
- For run-in headings, list and code-sample introductions, see their pages.

Source: https://developers.google.com/style/colons

## Semicolons
Avoid them where possible. Use one:

- to join closely related independent clauses when a period or comma works less well
- before a conjunctive adverb or a phrase such as "that is" that links clauses or an elaboration: "... below the Main Camera; therefore,
  only the stereo cameras are affected."
- to separate long or complex series items that contain their own punctuation: "what matters to users; what is important to fix; and what is
  feasible in the time available"

Source: https://developers.google.com/style/semicolons

## Dashes
- Use an em dash, with no spaces, for a break or interruption in a sentence.
- Type it as `&mdash;`, Option+Shift+hyphen (macOS), left Alt+0151 on the numeric keypad with Num Lock on (Windows), or Compose then
  three hyphens, or Ctrl+Shift+U, 2014, Return (Linux desktop).
- Don't use a hyphen, double hyphen or spaced en dash in place of an em dash.
- Don't use en dashes at all. Use a hyphen or "to" (for example, in ranges).
- Don't use a dash to separate an item from its description. Use a colon or period, or an HTML `<dl>` list for a series.
  - No: "Example - This is an example."  Yes: "Example: This is an example."
  - No: "Appendix A—My first appendix"  Yes: "Appendix A: My first appendix"

Source: https://developers.google.com/style/dashes

## Hyphens
Hyphenate to prevent misreading or to join words read as one unit. It depends on position, clarity and convention. When unsure, check in
order: the document set's convention, the word list, then Merriam-Webster. Depart from the rules when that serves readers.

Prefixes are normally closed ("metadata", "preprocessing"). Hyphenate:

- "self" and "cross": "self-managing", "cross-region"
- before a capitalized word or number: "non-Google", "post-2000"
- to avoid misreading: "de-energize", "intra-index", "re-mark", "re-sign"
- before a term already hyphenated or spaced: "un-Google-like", "non-self-sustaining"
- for consistency within a document: "pre-processing", "post-processing"
- "non" follows the same rules but often needs a hyphen for readability: "nonempty", "nonpublic", but "non-integer", "non-negative"

Compound nouns are normally closed: "webpage", "hostname", "tradeoff", "workaround", even where the dictionary lags the convention.
Exceptions: word-list terms ("multi-region", "style sheet"; noun, verb and adjective forms can differ) and multiplied units ("vCPU-hours",
"person-hours").

Modifiers before a noun:

- Hyphenate when it adds clarity; it is rarely wrong: "well-designed app".
- Use a hyphen with "more" or "most" to show what they modify: "more-reliable links".
- Avoid modifiers of more than two words; move words after the noun. "test cases that are specific to the 2023 edition", not
  "edition-2023-specific test cases". If unavoidable, hyphenate as needed: "cross-data-center replication".
- Number plus spelled-out unit: "64-bit system", "five-minute wait".
- Number plus abbreviated unit: nonbreaking space, no hyphen ("200 GB disk"), unless needed for clarity.
- Not after -ly adverbs ("publicly available") unless needed for clarity.
- Not in conventionally open compounds: "managed instance group", "machine learning model".

After a verb, usually no hyphen: "well designed", "in real time", "high availability". Exceptions that stay hyphenated: "on-premises",
"add-on", "cloud-based", "customer-facing", "user-friendly", "game-like" (check the word list or dictionary).

Ranges and spacing:

- Use a hyphen for number ranges ("8-20 files"), or "from", "to", "through" if ambiguous. Don't mix them: "from 8 to 20", not "from 8-20".
- No spaces around hyphens, except after a suspended hyphen: "one- or two-hour intervals", "one-, two-, or three-hour intervals".

Source: https://developers.google.com/style/hyphens

## Ellipses
- Generally don't use them. Include what is needed and drop the rest.
- Never use them for hesitation or suspense.
- UI labels: drop the ellipsis ("click **Save**" for a "Save ..." button) unless that confuses.
- Acceptable inside quoted text to mark omitted words, never at the start or end of the quote.
- If the omission spans a sentence boundary, use four dots (the extra one is the period).
- Type three periods, not the ellipsis character, with a space before and after. No space before punctuation that follows.
  - No: "in there...we'll explain"  Yes: "in there ... we'll explain"

Source: https://developers.google.com/style/ellipses

## Parentheses
- Readers can skip parenthetical text, so keep important information outside.
- Check whether commas, dashes, semicolons or a separate sentence work as well or better.
- Mid-sentence parentheticals must be short; otherwise use two sentences.
  - No: "Enter a hex number (for example, if you want forest green, enter `228B22`), and click OK."
  - Yes: "Enter a six-digit hex number (for example, `228B22`), and then click OK."
- At the end of an instruction, prefer a dash for an example: "Enter a name for the instance—for example, `my-instance-99`."
- A full standalone sentence in parentheses takes its period inside.
- No optional plurals in parentheses.

Source: https://developers.google.com/style/parentheses

## Quotation marks
- Use straight quotation marks and apostrophes, never curly. They match code and are easier to type and review. Watch for editors that
  convert them.
- Use double quotation marks for:
  - titles of shorter works (articles, episodes) that aren't links; italicize full-length works
  - a section you can't link to directly, or a parent document's title when you link a section
  - direct quotations and mottoes
  - a metaphorical term that isn't established in the field
- Commas and periods go inside: 'the section titled "Care and feeding of the emu."'
- Exception: around a literal string, punctuation goes outside. Prefer code font without quotes unless the quotes are part of the item.
  - Best: "If you enter `escape`, the program crashes."
  - Acceptable: 'If you enter "escape", the program crashes.'
  - No: 'If you enter "escape," the program crashes.'
- Single quotation marks only in code that uses them, or for a quote inside a quote: 'She said, "I heard him shout 'Help.'"'

Source: https://developers.google.com/style/quotation-marks

## Slashes
Avoid slashes except in code, file paths and URLs.

- No slash-based date formats.
- Not for alternatives: write "or" or "and". "developed or hosted", not "developed/hosted"; "five or six times", not "5/6 times".
- Avoid "and/or". "and" or "or" is usually enough; or write "raw events, processed events, or both". Exception: where space is tight, as in
  tables.
- Not for fractions; write ¾, 0.75 or 75%, not 3/4.
- Not in abbreviations: "care of", "with", not "c/o", "w/".
- Forward slashes in paths and URLs; backslashes for Windows paths.
- Break a long URL right after a slash. Never add a hyphen at the break.

Source: https://developers.google.com/style/slashes
