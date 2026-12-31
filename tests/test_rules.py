"""외부 서버 없이 이 프로젝트의 규칙과 장애 경계를 확인한다."""
import sys,pathlib,unittest
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parents[1]/"src"))
from pricing import *


class Rules(unittest.TestCase):
    def test_combo(self):
        """저렴한 낱개는 남기고 나머지 두 개만 묶는다."""
        self.assertEqual(quote(0,3000,[0,30,0],True)["amount"],5100)
        self.assertEqual(quote(1,1000,[0]*11,True)["amount"],8750)
        self.assertEqual(quote(6,1200,[0]*5,False)["amount"],6000)

    def test_bound(self):
        """동일가에서는 원가를 유지하며 원 단위 반올림과 잘못된 입력을 검증한다."""
        self.assertEqual(solve(2500,[0,0],[(2,5000,"둘")])["offers"],[])
        self.assertEqual(solve(110,[0],[],True)["amount"],105)
        for m in [[0]*41,[-1],[101],[False]]:
            with self.assertRaises(ValueError):
                solve(1000,m,[])

    def test_return(self):
        """마이너스 차액의 자동 추가 청구를 막는다."""
        self.assertEqual(after_return(3000,3000),0)
        with self.assertRaises(ValueError):
            after_return(3000,3200)
