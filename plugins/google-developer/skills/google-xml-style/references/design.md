# Elements or attributes

From the [guide](https://google.github.io/styleguide/xmlguide.html), restated. These are
considerations, not rules.

| Use an element when the data | Use an attribute when the data |
|---|---|
| can repeat | is a code from a list or vocabulary |
| is an object of its own, with a parent | is metadata about other data |
| has, or may gain, its own structure | is an ID (`xml:id`) or a reference to one |
| depends on order | is a hypertext reference (`href`) |
| spans lines or is very large | applies to descendants until overridden |
| is natural language (`xml:lang`, ruby, right-to-left text) | is a short list of space-separated tokens |
| would normally be shown to a user | would normally not be shown |

Also:

- Escaping and ease of processing are poor reasons to choose.
- All attributes of a start-tag arrive together when streaming.
- Never number names (`phone1`, `phone2`); repeat an element.
- When extending, follow the existing schema's habit.
- Avoid a random mixture. Using both is good when there is a clear split, such as metadata and data.

_Created using Anthropic Claude._
