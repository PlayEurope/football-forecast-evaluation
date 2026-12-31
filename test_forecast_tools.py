import unittest
from io import StringIO
from football_scores import load_rows, EXAMPLE
from forecast_tools import calibration, probability_shift
class Checks(unittest.TestCase):
    def test_examples(self):
        rows=load_rows(StringIO(EXAMPLE))
        report=calibration(rows)
        self.assertEqual(sum(r[2] for r in report),15)
        self.assertAlmostEqual(sum(r[2]*r[4] for r in report),5)
        self.assertEqual(sum(r[2] for r in calibration(rows,outcome="H")),5)
    def test_zero_and_one(self):
        rows=load_rows(StringIO("match,result,h,d,a\n1,H,1,0,0\n"))
        result=calibration(rows)
        self.assertEqual(result[0],(0,.1,2,0,0))
        self.assertEqual(result[-1],(.9,1,1,1,1))
    def test_shift(self):
        self.assertEqual(probability_shift([42,27,31],[37.5,28,34.5]),[-4.5,1,3.5])
        self.assertEqual(probability_shift([0,0,100],[100,0,0]),[100,0,-100])
        self.assertEqual(probability_shift([33.3,33.3,33.3],[33.4,33.3,33.3]),[33.4-33.3,0,0])
    def test_rejections(self):
        for vector in ([1,2,3],[float("nan"),50,50],[-1,51,50],[100,0],[100,0,1]):
            with self.assertRaises(ValueError):
                probability_shift(vector,[25,25,50])
        with self.assertRaises(ValueError):
            calibration({},bins=1)
    def test_invalid_csv(self):
        with self.assertRaises(ValueError):
            load_rows(StringIO("match,result,h,d,a\n1,H,.3,.3,.3\n"))
if __name__ == "__main__":
    unittest.main()
