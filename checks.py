"""Object-oriented system health checks."""
from abc import ABC, abstractmethod
from datetime import datetime
import shutil
from pathlib import Path
from utils import human_size

class Check(ABC):
    def __init__(self,name,path): self.name,self.path=name,Path(path)
    @abstractmethod
    def run(self): ...
    def result(self,status,message,**details):
        return {'name':self.name,'status':status,'message':message,
                'timestamp':datetime.now().astimezone().isoformat(timespec='seconds'),**details}

class DiskSpaceCheck(Check):
    def __init__(self,path,warning_free_percent=20,critical_free_percent=10):
        super().__init__('Disk Space',path)
        self.warning_free_percent=warning_free_percent; self.critical_free_percent=critical_free_percent
    def run(self):
        total,used,free=shutil.disk_usage(self.path)
        pct=free/total*100 if total else 0
        status='FAIL' if pct<=self.critical_free_percent else 'WARN' if pct<=self.warning_free_percent else 'OK'
        message={'FAIL':'Critically low disk space','WARN':'Disk space is getting low','OK':'Disk space is healthy'}[status]
        return self.result(status,message,total_bytes=total,used_bytes=used,free_bytes=free,
            free_percent=round(pct,2),total=human_size(total),used=human_size(used),free=human_size(free))

class FolderSizeCheck(Check):
    def __init__(self,path): super().__init__('Folder Size',path)
    def run(self):
        total=0; skipped=0
        for item in self.path.rglob('*'):
            try:
                if item.is_file(): total+=item.stat().st_size
            except OSError: skipped+=1
        return self.result('WARN' if skipped else 'OK',f'Folder size calculated; skipped {skipped} unreadable item(s)' if skipped else 'Folder size calculated',
                           folder=str(self.path),size_bytes=total,size=human_size(total),unreadable_items=skipped)

class LargeFilesCheck(Check):
    def __init__(self,path,limit=5): super().__init__('Largest Files',path); self.limit=limit
    def run(self):
        found=[]; skipped=0
        for item in self.path.rglob('*'):
            try:
                if item.is_file(): found.append((item.stat().st_size,item))
            except OSError: skipped+=1
        found.sort(key=lambda pair:pair[0],reverse=True)
        top=[{'path':str(p),'size_bytes':size,'size':human_size(size)} for size,p in found[:self.limit]]
        return self.result('WARN' if skipped else 'OK',f'Found {len(top)} largest file(s)',files=top,unreadable_items=skipped)
