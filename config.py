"""JSON configuration and validation."""
import json
from pathlib import Path
DEFAULTS={'monitored_folder':'','top_files':5,'history_file':'history.json','history_limit':100,
          'text_log_file':'health_log.txt','thresholds':{'disk_warning_free_percent':20,'disk_critical_free_percent':10}}
def load_config(config_path='config.json'):
    cfg={**DEFAULTS,'thresholds':DEFAULTS['thresholds'].copy()}; path=Path(config_path)
    if path.exists():
        with path.open(encoding='utf-8') as f: supplied=json.load(f)
        if not isinstance(supplied,dict): raise ValueError('Configuration must be a JSON object')
        cfg.update({k:v for k,v in supplied.items() if k!='thresholds'})
        if 'thresholds' in supplied:
            if not isinstance(supplied['thresholds'],dict): raise ValueError("'thresholds' must be an object")
            cfg['thresholds'].update(supplied['thresholds'])
    for key in ('top_files','history_limit'):
        if not isinstance(cfg[key],int) or cfg[key]<1: raise ValueError(f"'{key}' must be a positive integer")
    w=cfg['thresholds']['disk_warning_free_percent']; c=cfg['thresholds']['disk_critical_free_percent']
    for name,val in (('warning',w),('critical',c)):
        if not isinstance(val,(int,float)) or not 0<=val<=100: raise ValueError(f'{name} threshold must be from 0 to 100')
    if c>w: raise ValueError('Critical threshold cannot exceed warning threshold')
    return cfg
