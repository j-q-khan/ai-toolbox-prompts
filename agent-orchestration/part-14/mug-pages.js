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
