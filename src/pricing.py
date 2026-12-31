"""동일 SKU의 묶음 행사와 회원·마감 할인을 비교해 적용 금액을 정한다."""


def solve(price,markdown,bundles,member=False):
    """낱개 할인 폭이 큰 순으로 두면 어떤 수량을 묶든 나머지 낱개의 합이 최소가 된다."""
    if type(price)!=int or price<=0 or len(markdown)>40:
        raise ValueError("가격 또는 수량")
    if any(type(n)!=int or not 0<=n<=100 for n in markdown):
        raise ValueError("할인율")
    # 같은 물건에 회원 할인과 마감 할인을 겹쳐 적용하지 않는다.
    singles=sorted((price*(100-max(5 if member else 0,n))+50)//100 for n in markdown)
    # 묶음 구성별 최솟값. 같은 수량을 여러 번 사용할 수 있지만 남은 수량을 초과하지 않는다.
    limit=len(singles)
    dp=[(0,[])] + [None]*limit
    for count in range(1,limit+1):
        for size,won,label in bundles:
            if type(size)!=int or size<2 or type(won)!=int or won<0:
                raise ValueError("행사 규칙")
            if size>count or dp[count-size] is None:
                continue
            amount,path=dp[count-size]
            option=(amount+won,path+[label])
            if dp[count] is None or option[0]<dp[count][0]:
                dp[count]=option
    # 동가인 경우 더 적은 묶음을 적용해 불필요한 행사 변경을 줄인다.
    total=sum(singles)
    best=(total,[],limit)
    for used in range(1,limit+1):
        total-=singles[-used]
        if dp[used] and total+dp[used][0]<best[0]:
            best=(total+dp[used][0],dp[used][1],limit-used)
    return dict(amount=best[0],offers=best[1],single=best[2],before=limit*price)


def quote(sku,price,marks,member):
    """옵션이 다른 상품은 같은 이름이어도 묶지 않는다."""
    rules={0:[(2,price,"1+1")],1:[(5,4000,"5봉 4천원"),(10,7800,"10봉 7,800원")],
           3:[(3,5000,"사과 3개")],5:[(6,3990,"생수 6병")]}
    return solve(price,marks,rules.get(sku,[]),member)


def after_return(old,retained):
    """유상 금액이 음수가 되는 경우에는 자동 추가 청구를 하지 않는다."""
    if retained>old or retained<0:
        raise ValueError("반품 금액 대조 필요")
    return old-retained
