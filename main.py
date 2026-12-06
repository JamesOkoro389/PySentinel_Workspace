"""PySentinel: configurable System Health Snapshot."""
import argparse
from pathlib import Path
from checks import DiskSpaceCheck, FolderSizeCheck, LargeFilesCheck
from config import load_config
from history import append_history, load_history, append_text_log
from reporting import print_report, print_history_summary

def main():
    parser=argparse.ArgumentParser(description="PySentinel system health monitor")
    parser.add_argument('--config',default='config.json')
    parser.add_argument('--path',help='Folder to scan; overrides config')
    parser.add_argument('--summary',action='store_true',help='Show saved history summary')
    args=parser.parse_args()
    try:
        cfg=load_config(args.config)
        if args.summary:
            print_history_summary(load_history(cfg['history_file'])); return
        selected=args.path or cfg['monitored_folder']
        if selected:
            folder=Path(selected).expanduser()
        else:
            entered=input(f'Enter folder to scan (Enter for {Path.cwd()}): ').strip()
            folder=Path(entered).expanduser() if entered else Path.cwd()
        folder=folder.resolve()
        if not folder.exists() or not folder.is_dir():
            raise ValueError(f'Folder does not exist or is not a directory: {folder}')
        t=cfg['thresholds']
        checks=[DiskSpaceCheck(folder,t['disk_warning_free_percent'],t['disk_critical_free_percent']),
                FolderSizeCheck(folder),LargeFilesCheck(folder,cfg['top_files'])]
        results=[check.run() for check in checks]
        print_report(folder,results)
        record={'timestamp':results[0]['timestamp'],'folder':str(folder),'results':results}
        append_history(cfg['history_file'],record,cfg['history_limit'])
        append_text_log(cfg['text_log_file'],record)
    except (OSError,ValueError,KeyError,TypeError) as error:
        print(f'Error: {error}')

if __name__=='__main__': main()
