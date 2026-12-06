"""Terminal report and saved-history summary."""
from collections import Counter
COLORS={'OK':'\033[92m','WARN':'\033[93m','FAIL':'\033[91m','RESET':'\033[0m'}
def print_report(folder,results):
    print('\n'+'='*60+'\n             PYSENTINEL HEALTH REPORT\n'+'='*60)
    print(f'Scanned folder: {folder}')
    for item in results:
        s=item['status']; color=COLORS[s]
        print(f"\n[{color}{s}{COLORS['RESET']}] {item['name']}: {item['message']}")
        if item['name']=='Disk Space':
            print(f"  Total: {item['total']} | Used: {item['used']} | Free: {item['free']}")
            print(f"  Free percentage: {item['free_percent']}%")
        elif item['name']=='Folder Size': print(f"  Folder size: {item['size']}")
        elif item['name']=='Largest Files':
            if item['files']:
                for i,f in enumerate(item['files'],1): print(f"  {i}. {f['path']} — {f['size']}")
            else: print('  No files found.')
    c=Counter(x['status'] for x in results)
    print(f"\nSummary: {c['OK']} OK | {c['WARN']} WARN | {c['FAIL']} FAIL")
def print_history_summary(history):
    if not history: print('No monitoring history found yet.'); return
    counts=Counter(x.get('status','UNKNOWN') for run in history for x in run.get('results',[]))
    latest=history[-1]
    print('\nPYSENTINEL HISTORY SUMMARY'); print('='*45)
    print(f"Total monitoring runs: {len(history)}")
    print(f"Latest run: {latest.get('timestamp','Unknown')}")
    print(f"Latest folder: {latest.get('folder','Unknown')}")
    print(f"Recorded checks: {sum(counts.values())}")
    print(f"OK: {counts['OK']} | WARN: {counts['WARN']} | FAIL: {counts['FAIL']}")
