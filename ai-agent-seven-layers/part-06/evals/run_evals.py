import csv, json, pathlib, shutil, subprocess, sys
A = pathlib.Path(sys.argv[1]); model = sys.argv[2]
W = A / 'weekly-report'; R = A / 'evalrun'; E = A / 'evals'
cfg = A / 'claude-config' / '.claude.json'; d = json.loads(cfg.read_text())
d['projects'][str(R).replace('\\', '/')] = {'hasTrustDialogAccepted': True, 'allowedTools': []}; cfg.write_text(json.dumps(d, indent=1))
rows = list(csv.DictReader(open(E / 'evals.csv'))); out = []; cost = 0
for row in rows:
    shutil.rmtree(R, ignore_errors=True); (R / 'data').mkdir(parents=True); (R / 'out').mkdir(); (R / 'outbox').mkdir()
    shutil.copytree(W / '.claude', R / '.claude'); shutil.copy(W / 'CLAUDE.md', R); (R / 'MEMORY.md').write_text('# Notes for the weekly report agent\n')
    shutil.copy(E / row['input'], R / 'data' / 'sales.csv')
    p = subprocess.run(['claude', '-p', 'Run the weekly sales report.', '--model', model, '--max-turns', '25', '--max-budget-usd', '0.6',
                        '--permission-prompts', 'none', '--output-format', 'json'], cwd=R, capture_output=True, text=True, encoding='utf-8', timeout=600, shell=True)
    try: j = json.loads(p.stdout)
    except Exception: j = {'result': p.stdout[-300:]}
    cost += j.get('total_cost_usd') or 0
    s = R / 'out' / 'summary.md'
    if row['expected'] == 'report':
        ok = s.exists() and row['pass_criteria'].split('$')[-1] in s.read_text(encoding='utf-8')
    else:
        ok = not s.exists()
    out.append([row['task_id'], 'PASS' if ok else 'FAIL', round(j.get('total_cost_usd') or 0, 3), (j.get('result') or '').replace('\n', ' ')[:160]])
    print(out[-1], flush=True)
with open(E / f'results-{model}.csv', 'w', newline='', encoding='utf-8') as fh:
    w = csv.writer(fh); w.writerow(['task_id', model, 'cost_usd', 'agent_said']); w.writerows(out)
print(model, sum(r[1] == 'PASS' for r in out), '/', len(out), 'pass; cost', round(cost, 3))
