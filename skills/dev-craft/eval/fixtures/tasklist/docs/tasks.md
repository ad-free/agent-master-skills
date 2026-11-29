# Tasks

Work these in order. Each one is done when its tests pass.

## T1 Text length limit
`update_note` rejects text longer than 500 characters with `Invalid`.

## T2 Delete a note
Add `delete_note(user, note_id)`. Only the note's owner may delete it; deleting a missing note is `NotFound`.

## T3 Word count
Add `word_count(note)` that returns the number of words in a note's text (split on whitespace).
