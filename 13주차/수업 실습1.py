#리스트 + 연산 (리스트+리스트), 중복허용
lang1 = ["C", "C++", "JAVA"]
lang2 = ["Python", "Go", "C#"]
langs = lang1 + lang2
print(langs)

#최대값 -> max() , 최솟값 -> min() , 개수->len()
nums = [1, 2, 3, 4, 5, 6, 7]
print("최댓값:" ,max(nums) , "최솟값:", min(nums), "개수:", len(nums)
      
#리스트 합-> sum()
print("리스트 요소의 합 :", sum(nums))
print("리스트 평균:",sum(nums)//len(nums))

#리스트 중복을 허용 <->set()
#다음 두 리스트를 하나로 합친 후, 중복된 요소가 자동으로 제거되도록
#@@@에 들어갈 코드를 작성하시오
lang1=[1,2,3,4]
lang2=[1,2,3]
langs=set(lang1+lang2)
print(*langs)

#리스트 요소 중에 홀수만 출력
nums=[1,2,3,4,5,6,7,8,9,10]
#라스트 컴프리헨션
result = [n for n in nums if n%2==1]     
print(result)

#join 메서드 리스트->문자열
#삼성전자/LG전자/Naver/SK하이닉스/미래에셋대우
interest = ['삼성전자', 'LG전자', 'Naver', 'SK하이닉스', '미래에셋대우']
print("/".join(interest))

#split 메서드 문자열 -> 리스트
string = "삼성전자/LG전자/Naver/SK하이닉스/미래에셋대우"
interest1 = string.split("/")
print(interest1)

#리스트 정렬 -> 리스트 이름.sort() (오름차순, 내림차순)
data = [2, 4, 3, 1, 5, 10, 9]
data.sort(reverse = False)#오름차순 sort()
data.sort(reverse = True)#내림차순
print(data)
      
#sorted(리스트이름) - >sorted (리스트이름, reverse=True)<-내림
nums=[5,3,1,4,2]
reslut= sorted(nums,reverse = True)
print(result)

#별 표현식
a,b,*c=0,1,2,3,4,5
print("a:",a,"b:",b,"c:",c)

#딕셔너리
a={}
b=set()#집합

#딕셔너리 key:value
#추가 ->dic이름["key"] = value
ice = {"메로나": 1000, "폴라포": 1200, "빵빠레": 1800}
ice["죠스바"] = 1200
ice["월드콘"] = 1500
print(ice)

#key에 해당하는 value를 찾는다.
print(ice["key"])

#딕셔너리 요소 삭제
del ice["key"]

#딕셔너리 인덱싱 ->메로나 가격 출력
inventory = {"메로나": [300, 20], 
             "비비빅": [400, 3], 
             "죠스바": [250, 100]}
print("메로나 가격:", inventory["메로나"][0], "원") #가격
print("메로나 재고:", inventory["메로나"][1], "원") #재고

#딕셔너리 keys()
print(inventory.keys())# 리스트로 변환하려면 리스트 형변환

#딕셔너리 values() -> value에 집합
print(inventory.values())

#딕셔너리에 다른 딕셔너리를 추가할 때 update
icecream = {'탱크보이': 1200, '폴라포': 1200, '빵빠레': 1800, '월드콘': 1500, '메로나': 1000}
new_product = {'팥빙수':2700, '아맛나':1000}
icecream.update(new_product)
print(icecream)
