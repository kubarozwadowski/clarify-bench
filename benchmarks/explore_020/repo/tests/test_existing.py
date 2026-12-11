import copy,unittest
from implementation import batch_token
class Checks(unittest.TestCase):
    def test_tokens(self):
        for args,expected in [(['t', []], 'a7fcb5bd3d322451a3b92f4e4ca28f675caaa62d4379725517dd72cafa24e7be')]:
            before=copy.deepcopy(args)
            self.assertEqual(batch_token(*args),expected)
            self.assertEqual(args,before)
