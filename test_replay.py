import csv
import subprocess
import unittest
from pathlib import Path
from scene import scene


def read(states):
    data = ''.join(f'{i:02b}\n' for i in states)
    return list(csv.DictReader(subprocess.check_output(['./replay'],text=True,input=data).splitlines()))


class TestReplay(unittest.TestCase):
    def test_bounce(self):
        for n in (0,1,2,10,1000):
            rows = read(scene(n))
            self.assertEqual([int(r['event']) for r in rows if r['event']!='0'], [1,-1])
            self.assertEqual(rows[-1]['skipped'],'1')
            self.assertEqual(rows[-1]['position'],'0')

    def test_rotations(self):
        for seq, direction in [([0,1,3,2],1),([0,2,3,1],-1)]:
            for start in range(4):
                states = (seq*101)[start:start+401]
                self.assertEqual(int(read(states)[-1]['position']),100*direction)

    def test_no_motion(self):
        self.assertEqual(read([3]*500)[-1]['position'],'0')

    def test_alias(self):
        # Every third forward edge looks exactly like reverse motion.
        rows = read(([0,1,3,2]*4)[::3])
        self.assertEqual((rows[-1]['position'],rows[-1]['skipped']),('-1','0'))

    def test_invalid(self):
        for raw in ('', '01x','20','1\n','00\n'*30001):
            self.assertNotEqual(subprocess.run(['./replay'],input=raw,text=True,
                                capture_output=True).returncode,0)

    def test_fixture(self):
        data = Path('capture.txt').read_bytes()
        self.assertEqual(subprocess.check_output(['./replay'],input=data),Path('expected.csv').read_bytes())
