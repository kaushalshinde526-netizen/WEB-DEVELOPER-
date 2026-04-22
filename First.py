print("hello kaushal")
print(2 + 3)
print('kaushal "laptop" ')
print(10//2)
print(10%2)
print(4**2)
print(10* 'kaushal ' + '\n' + 'shinde')

x=5
print(x+10)
name = 'yourtube'
print(name[0:4])
items=['laptop', 'mobile', 'watch']
print(items[1])
myname ='kaushal shinde'
print(len(myname))
nums =[10,20,30,40]
name=['Ram', 'sham','Ravi']
mil =[nums, name]
print(mil)
nums=[5,20,25,40,45,60,65]
nums.pop(4)
nums.append(70)
print(nums)
del nums[2]
print(nums) 
del nums [-4:1]
print(nums)
nums.extend([80,90,100])
print(nums)
max(nums)
min(nums)
max(nums)
print(max(nums))
print(min(nums))    
nums.sort()
print(nums)
tuple = (10,20,30,40)
i= list(tuple)
i[-4] = 45
print(i)
i.sort()
print(i)
print('__________________________________________________________________________________________________\n')
class Car:
    def __init__(self, name, model, year):
        self.name = name
        self.model = model
        self.year = year

    def display_info(self):
        print(f"Car Name: {self.name}")
        print(f"Model: {self.model}")
        print(f"Year: {self.year}")
my_car = Car("Toyota", "Camry", 2020)
my_car.display_info()       
print('**************************************************************************************************************')
#/nonlocal
def outer_function():
    x = "Hello"
    def inner_function():
        nonlocal x
        x = "Hi kaushal here to help you"
        print("Inner:", x)
    inner_function()
    print("Outer:", x)
outer_function()
print('!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!')
#6 video tuple & sets
t=(10,20,48,5,6,7,8,80)

print(t[4])
s={10,20,32,25,45}
print(s)
#print (s[2])-> sets do not support indexing.

