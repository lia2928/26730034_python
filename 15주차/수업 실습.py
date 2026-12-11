# Human 클래스 정의 (클래스- > 설계도, 설계도 가지고 실체)
class Human:
    pass

class Counter:#클래스 이름 : Counter
    def __init__(self):#__init__생성자
        self.count = 0#count ->멤버변수
    def increment(self):#increment()-> 멤버 함수
        self.count += 1
a = Counter()#Counter 클래스 ->a라는 실체를 만듦
a.increment()#a객체를 이용해서 멤버함수 increment 호출
a.increment()
print("카운터의 값=", a.count)

class Counter:
    def __init__(self, initValue = 0):
        self.count = initValue
    def increment(self):
        self.count += 1
a = Counter(30)
a.increment()
a.increment()
print("카운터의 값=", a.count)

class Television:#class 이름 television
    def __init__(self, channel, volume, on):#생성자(채널,볼륨, TV상태)
        self.channel = channel
        self.volume = volume
        self.on = on
    def show(self):#멤버함수 show()->현재 채널,볼륨, TV상태 출력)
        print(self.channel, self.volume, self.on)
    def setChannel(self, channel):#멤버함수 setChannel()->채널을 전달 받아
        self.channel = channel#멤버변수 Channel에 저장
    def getChannel(self):#멤버변수 getChanel()->멤버변수 channel 가져옴
        return self.channel
t = Television(9, 10, True)
t.show()
t.setChannel(11)
t.show()

Tv1=Television(11, 10, True)
s=Tv1#참조 공유
Tv1.setChannel(20)
print(s.channel)

# 텔레비전을 클래스로 정의한다.
class Television:
    def __init__(self, channel, volume, on):
        self.channel = channel
        self.volume = volume
        self.on = on
    def show(self):
        print(self.channel, self.volume, self.on)
# 전달받은 텔레비전의 음량을 줄인다.
def setSilentMode(t):
    t.volume = 2
# setSilentMode()을 호출하여서 객체의 내용이 변경되는지를 확인한다.
myTV = Television(11, 10, True);
setSilentMode(myTV)
myTV.show()

class Person():#Person 클래스
    def __init__(self, name):#생성자 이름을 초기화 ex) a= Person("han")
        self.name = name
    def getName(self):#멤버변수 name을 가져오는 멤버함수(getName())
        return self.name
    def isStudent(self):#isStudent() 멤버 함수
        return False
class Student(Person):#Student 자식클래스 Person 부모클래스
    #상속에 특징 -> 자식 클래스가 부모 클래스에 모든 멤버를 다 사용

    def __init__(self, name, gpa):
        super().__init__(name)#super()  부모클래스에 있는 생성자 호출
        self.gpa = gpa
    def isStudent(self):#isStudent() 멤버 함수 True 반환
        return True
obj1 = Person("Kim")
print(obj1.getName(), obj1.isStudent())#Kim, False
obj2 = Student("Park", 4.3)
print(obj2.getName(), obj2.isStudent())# Park, True

a= "python"
#마지막 한글자
print(a[-1])

b="126머 9887"
#마지막 4글자
print(b[-4::])

#숫자와 문자 사이에 + 연산을 쓸수가 없어요
#문자+문자(0),숫자+문자(x)
print("hello"+"world")
name = "kim"
age = 21
print("제 이름은" +name"입니다. 저는" +str(age)+"살입니다.")

#endswith()
a = "test.py"
print(a.endswith("py"))

#split()
a="1 2 3 4 5"
print(a.split(" "))
a="1/2/3/4/5"
print(a.split("/"))

#문자열->문자 분해 리스트 저장
a="hello world"
b=list(a)
print(b)

#join()
a=['apple'.'grape','banana']
#리스트 요소 사이사이에 "-" 넣고 싶다
print("-".join(a))
#문자열 사이에 "/" 넣고 싶다.
b="python"
print("/".join(b))

#strip() 양쪽 공백(특수단어) 제거
s='###$$$this is example$$$###'
print(s.strip("#$"))

#ord() 아스키코드표 문자->10진수 (A->65 , a->97)
print(ord('A'))

#chr() 아스키코드표 10진수->문자
print(chr(65))
