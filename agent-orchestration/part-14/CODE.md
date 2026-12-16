# Full code: Dynamic Workflows in Claude Code: Let Claude Write the Orchestration

This video's file, our own, written in the shape of the saved script on Claude Code's "Dynamic workflows" docs page (checked 2026-12-15). Example from "Dynamic Workflows in Claude Code"; the mug shop, `mugs/new.csv`, `notes/` and `drafts/` are invented; not run. A saved workflow goes in `.claude/workflows/` in your repo (shared with everyone who clones it) or `~/.claude/workflows/` (only yours), and runs as `/mug-pages`. Its agents get the same permission checks as the rest of your session, and every prompt says which files it may change. It publishes nothing. What each part does is in `guide/agent-orchestration-github/part-14/README.md`.

### .claude/workflows/mug-pages.js
```
export const meta = {
  name: 'mug-pages',
  description: 'Research and write a page for each new mug, then check each page. Publishes nothing.',
}

const list = await agent(
  'List the id of every mug in mugs/new.csv. Change no files.',
  { schema: { type: 'object', required: ['ids'], properties: { ids: { type: 'array', items: { type: 'string' } } } } },
)

await pipeline(list.ids, id =>
  agent(`Research mug ${id} from mugs/new.csv and notes/, then write its page to drafts/${id}.md. Change no other file.`, { label: `write ${id}` }),
)

const checks = await pipeline(list.ids, id =>
  agent(`Check drafts/${id}.md against mugs/new.csv. Change no files. Reply OK, or list each wrong price or claim.`, { label: `check ${id}` }),
)

return checks.filter(Boolean)
```
