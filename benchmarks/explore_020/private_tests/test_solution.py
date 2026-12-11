import copy,unittest
from implementation import batch_token
class Checks(unittest.TestCase):
    def test_tokens(self):
        for args,expected in [(['t', []], 'a7fcb5bd3d322451a3b92f4e4ca28f675caaa62d4379725517dd72cafa24e7be'), (['é', ['b', 'a', 'a']], 'ef44a565ac6862e65981c58b380eab250e15183f9b9a35b7c40d382aeeda2a6a'), (['x:y', ['', 'a:b']], 'df3790dd0e3ae30ff032ccf9336c5645fd68c656da7b841f1ec0be997cfeb005')]:
            before=copy.deepcopy(args)
            self.assertEqual(batch_token(*args),expected)
            self.assertEqual(args,before)
