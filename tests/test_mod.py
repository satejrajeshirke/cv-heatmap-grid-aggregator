import unittest
from heat_grid.mod import count_grid
class T(unittest.TestCase):
    def test_g(self): self.assertEqual(count_grid([(1,2),(3,4),(15,2)]), {(0,0): 2, (1,0): 1})
