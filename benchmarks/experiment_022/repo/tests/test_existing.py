import unittest
from implementation import adapt
class Checks(unittest.TestCase):
    def test_output_shape(self):
        result=adapt('')
        self.assertIsInstance(result,str)
        self.assertEqual(len(result),8)
        int(result,16)
