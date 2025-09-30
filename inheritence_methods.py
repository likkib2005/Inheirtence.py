class Human:
    def eat(self):
        print("I can eat")
    def work(self):
        print("I can work")
class Male(Human):
    def flirt(self):
        print("I can flirt")
    def sleep(self):
        print("I can sleep")
    def work(self):
        super().work()
        print("I can code")
male_1=Male()
male_1.work()
male_1.eat()
male_1.flirt()
male_1.sleep() #without using super overridding will happen by using super we can access both methods