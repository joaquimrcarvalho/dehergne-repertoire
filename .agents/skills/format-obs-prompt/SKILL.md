---
name: format-obs-prompt
description: Reformat selected unquoted Dehergne obs lines using prompt-based text transformation, without a script. Invoke as /format-obs-prompt.
---

# Format selected Dehergne observations

Transform only the user's selected text, or the specific lines the user
supplies. If no selection or lines are available, ask the user to provide them.
Do not run a formatter, script, or other program to perform the transformation.

1. Match only complete, unquoted, single lines of the form
   `ls$dehergne/N/obs=TEXT`, optionally preceded by indentation, where `N`
   consists only of digits and `TEXT` extends to the end of that line. Leave
   already triple-quoted observations, `-ref` identifiers, other lines, and
   text outside the selection unchanged.
2. Combine consecutive matching lines only when their `N` is identical.
   Concatenate their `TEXT` in order, preserving all characters except for
   whitespace. Do not combine lines separated by any other line.
3. Use the first line's indentation for the `ls$` line. Place the combined
   text between triple quotes on subsequent lines, indented three spaces more.
   Put the closing `"""` on its own line at the same indentation as `ls$`.
4. Separate the header, alternate name and each dated event or distinct item
   onto logical lines, following the user's example. Keep references with the
   event they qualify; do not split within dates, abbreviations or references.
   Wrap lines longer than 90 characters, counting indentation, at whitespace.
   Indent wrapped continuation lines three additional spaces. If an unbroken
   token cannot fit, keep it intact and report the exception.
5. Preserve every non-whitespace character in the combined observation in
   exactly the same order. Do not correct, delete, add, or substitute text or
   punctuation. The only added non-whitespace characters are the enclosing
   triple quotes; repeated `ls$dehergne/N/obs=` prefixes are removed when
   combining lines. Preserve word boundaries when joining or wrapping text.
   If the observation contains `"""` or cannot safely be transformed without
   changing its text, leave it unchanged and explain why.

Edit the selected source in place when it is available and editing is
requested; otherwise return the transformed text. Check the original and
result character-by-character ignoring whitespace, the added delimiters, and
the removed repeated prefixes. Do not commit source changes without the Kleio
validation required by the repository.
