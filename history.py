"""JSON run history plus the original append-only text log."""
import json
from pathlib import Path
def load_history(history_file):
    p=Path(history_file)
    if not p.exists(): return []
    with p.open(encoding='utf-8') as f: data=json.load(f)
    if not isinstance(data,list): raise ValueError('History file must contain a JSON list')
    return data
def append_history(history_file,record,limit=100):
    if limit<1: raise ValueError('History limit must be at least 1')
    p=Path(history_file); p.parent.mkdir(parents=True,exist_ok=True)
    history=(load_history(p)+[record])[-limit:]
    with p.open('w',encoding='utf-8') as f: json.dump(history,f,indent=2)
def append_text_log(log_file,record):
    p=Path(log_file); p.parent.mkdir(parents=True,exist_ok=True)
    statuses=', '.join(f"{x['name']}: {x['status']}" for x in record['results'])
    with p.open('a',encoding='utf-8') as f: f.write(f"{record['timestamp']} | {record['folder']} | {statuses}\n")
