# Notebook validation regression cases

- Duplicate cell identifiers must be rejected.
- Boolean execution counts must not pass integer validation.
- Source lists containing non-string values must be rejected.
- Unexecuted code cells with null execution counts remain valid.
- Malformed JSON and empty cell collections must fail with actionable errors.

Review note: these are regression expectations. They are not a claim that the checks have been executed.
