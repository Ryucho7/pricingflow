"""가격표 버전과 행사 정책을 포함해 묶음 계산 결과를 짧게 공유한다."""
import json
from pricing import quote
from redis.exceptions import RedisError


def cached(redis,sku,version,price,marks,member):
    """조회와 저장이 실패해도 같은 규칙으로 원 단위 결과를 반환한다."""
    key="promo:v1:"+json.dumps([sku,version,price,sorted(marks),member])
    result=quote(sku,price,marks,member) if redis is None else None
    if result is not None:
        return result,False
    try:
        value=redis.get(key)
        if value:
            return json.loads(value),True
    except (RedisError,ValueError):
        return quote(sku,price,marks,member),False
    result=quote(sku,price,marks,member)
    try:
        redis.setex(key,60,json.dumps(result))
    except RedisError:
        pass
    return result,False
