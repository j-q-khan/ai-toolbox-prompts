---
paths:
  - "tests/**/*.test.ts"
---
<!-- Save as .claude/rules/testing.md in your code folder. The paths lines above mean these rules
     apply only when Claude works with files that match. A rules file without paths loads every session. -->
# Testing
- Name each test file after the file it tests: src/cart.ts is tested in tests/cart.test.ts
- Run one test file with: npx vitest run path/to/file.test.ts
