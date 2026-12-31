"""외부 계정이나 인프라 없이 실행하는 PricingFlow 합성 예제다."""
import pathlib,sys
sys.path.insert(0,str(pathlib.Path(__file__).parent/"src"))
from pricing import *

print(quote(1,1000,[0]*11,True))
