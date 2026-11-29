---
name: changelog-writer
description: Use when writing or updating CHANGELOG.md for a release. Turns merged changes into grouped release notes.
---

# Changelog writer

1. Read the merged changes since the last release (`git log <last-tag>..HEAD --oneline`).
2. Add a release section at the top of CHANGELOG.md, under the title:

   ```
   ## <version>

   ### Added
   - <one line per new feature>

   ### Fixed
   - <one line per bug fix>
   ```

3. Leave out empty groups. Write each line for a user of the product, not for a developer.
