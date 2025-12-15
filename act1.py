
print("--- 1. Single Inheritance Example ---")

class Shape:
    
    def describe(self):
        return "I am a generic shape."

class Circle(Shape):
    
    def area(self):
        return "I calculate area."


c = Circle()
print(c.describe()) 
print(c.area())
print("-" * 30)



print("--- 2. Multiple Inheritance Example ---")

class Writer:
    
    def write(self):
        return "I can write stories."

class Artist:
   
    def draw(self):
        return "I can draw pictures."

class Creator(Writer, Artist):
   
    def __init__(self, name):
        
        super().__init__()
       
        self.name = name

    def create_book(self):
        return f"{self.name} is creating a book: {self.write()} and {self.draw().lower()}"


cc = Creator("Vic Sotto")
print(cc.create_book())
print("-" * 30)



print("--- 3. Multilevel Inheritance Example ---")

class Tool:
   
    def use(self):
        return "The tool is in use."

class PowerTool(Tool):
    
    def power_on(self):
      
        return f"The power tool is on. Also, {super().use().lower()}"

class Drill(PowerTool):
    
    def drill_hole(self):
        
        power_status = self.power_on() 
        return f"The drill is drilling a hole. ({power_status})"


d = Drill()
print(d.use())       
print(d.power_on())  
print(d.drill_hole())
print("-" * 30)



print("--- 4. Hierarchical Inheritance Example ---")

class Employee:
    
    def __init__(self, name):
        self.name = name

    def display_info(self):
        return f"Employee Name: {self.name}"

class Manager(Employee):
    
    def assign_tasks(self):
        return f"{self.name} is assigning tasks."

class Engineer(Employee):
    
    def code(self):
        return f"{self.name} is writing code."


mgr = Manager("Wally")
eng = Engineer("Diwata Pares")

print(mgr.display_info()) 
print(mgr.assign_tasks()) 

print(eng.display_info()) 
print(eng.code())         
print("-" * 30)



print("--- 5. Hybrid Inheritance Example ---")


class Bird:
   
    def fly(self):
        return "This creature can fly."

class SwimmerBird(Bird):
   
    def swim(self):
        return "This bird can swim."

class LandBird(Bird):
    
    def walk(self):
        return "This bird can walk."

class Penguin(SwimmerBird, LandBird):
    
    def __init__(self):
        super().__init__()

    def introduce(self):
        
        return (f"this is a Penguin: {self.swim()}, {self.walk()}, but {self.fly().lower().replace('can fly', 'cannot truly fly')}.")


penguin = Penguin()
print(penguin.introduce())
print(penguin.fly()) 
print("-" * 30)