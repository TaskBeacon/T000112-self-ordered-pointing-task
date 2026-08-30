import importlib.util
from pathlib import Path
import sys
import unittest
spec = importlib.util.spec_from_file_location('sopt_utils',Path(__file__).parents[1]/'src/utils.py')
module = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = module
spec.loader.exec_module(module)


class ProtocolTests(unittest.TestCase):
    def test_nonconsecutive_repeat_and_reset(self):
        memory=module.SetMemory()
        self.assertEqual(memory.record('A',1)['outcome'],'novel')
        memory.record('B',2)
        repeat=memory.record('A',3)
        self.assertTrue(repeat['repeat_error'])
        self.assertFalse(repeat['immediate_repeat'])
        self.assertEqual(repeat['first_error_position'],3)
        self.assertTrue(memory.record('A',4)['immediate_repeat'])
        self.assertEqual(module.SetMemory().record('A',1)['outcome'],'novel')

    def test_omission_not_repeat_or_memory_update(self):
        memory=module.SetMemory()
        memory.record('A',1)
        omission=memory.record(None,2)
        self.assertEqual(omission['outcome'],'timeout')
        self.assertFalse(omission['repeat_error'])
        self.assertEqual(memory.history,['A'])

    def test_complete_fixed_pool_and_shuffle(self):
        for n in [6,8,10,12]:
            pages=module.build_pages(n,[],seed=112031,set_size=n,set_index=0,repetition=1)
            self.assertEqual(len(pages),n)
            self.assertEqual(pages,module.build_pages(n,[],seed=112031,set_size=n,set_index=0,repetition=1))
            for i,page in enumerate(pages):
                p=page.to_dict()
                self.assertEqual(p['choice_index'],i+1)
                self.assertEqual(sorted(p['item_order']),[f'item_{k:02}' for k in range(1,n+1)])
                if i: self.assertNotEqual(p['item_order'],pages[i-1].to_dict()['item_order'])
            positions=module.grid_positions(n,4,220,190)
            for i,(x,y) in enumerate(positions):
                self.assertLessEqual(abs(x)+60,640)
                self.assertLessEqual(abs(y)+60,400)
                for xx,yy in positions[i+1:]:
                    self.assertTrue(abs(x-xx)>=120 or abs(y-yy)>=120)

if __name__=='__main__': unittest.main()
