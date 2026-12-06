import tempfile, unittest
from pathlib import Path
from utils import human_size
from checks import LargeFilesCheck
from history import append_history,load_history
from config import load_config
class ProjectTests(unittest.TestCase):
    def test_human_size(self): self.assertEqual(human_size(1024),'1.00 KB')
    def test_top_five_files(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)
            for n,s in [('a',10),('b',50),('c',30),('d',20),('e',40),('f',5)]: (p/n).write_bytes(b'x'*s)
            self.assertEqual([x['size_bytes'] for x in LargeFilesCheck(p).run()['files']],[50,40,30,20,10])
    def test_history_limit(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'history.json'
            for n in range(3): append_history(p,{'n':n},2)
            self.assertEqual(load_history(p),[{'n':1},{'n':2}])
    def test_config_defaults(self):
        with tempfile.TemporaryDirectory() as d: self.assertEqual(load_config(Path(d)/'missing.json')['top_files'],5)
if __name__=='__main__': unittest.main()
