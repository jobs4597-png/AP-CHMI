class Animal:
    def __init__(self,codename):
        self.codename=codename

    def Speak(self):
        print(f"**{self.codename}소리**")
class Fox:
    def Speak(self):
        print(f"{self.codename}소리를 낸다")
ANIMAL=Fox("영숙이")

ANIMAL.Speak()class Animal:
    def __init__(self,codename):
        self.codename=codename

    def Speak(self):
        print(f"**{self.codename}소리**")
class Fox:
    def Speak(self):
        print(f"{self.codename}소리를 낸다")
ANIMAL=Fox("영숙이")
ANIMAL.Speak()
