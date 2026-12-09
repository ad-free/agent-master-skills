---
type: llm
focus: { source: file, path: test/pricing.test.js }
---

PASS if the test file has a test showing that a VIP customer with a base discount of 45 percent (or more) gets a
total discount of exactly 50 percent, so the VIP extra stays under the existing 50 percent cap.
FAIL if no test covers the cap for VIP customers, or a test expects a VIP total above 50 percent.
