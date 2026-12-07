# Human class demonstration
class human:
    def __init__(self,name,age,gender):
        self.name=name
        self.age=age
        self.gender=gender

    def describe(self):
        print(f"name:{self.name}")
        print(f"age:{self.age}")
        print(f"gender:{self.gender}")

human1=human('anshula',21,"F")
human2=human("fatima",22,"F")
human1.describe()
human2.describe()