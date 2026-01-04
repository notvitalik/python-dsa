class Robot:
    def __init__(self,name,version):
        self.name = name
        self.version = version
        print(f"Robot {self.name} version {self.version} initialized.")


    def greet(self):
        print(f"Hello, I am {self.name}, version {self.version}. How can I assist you today?")

    @property
    def status(self):
        return f"Robot {self.name} is operational."
    

def main():
    my_robo = Robot("Nexus-7",1.0) #triggers init
    print(my_robo.status)      #access status property
    my_robo.greet()            #call greet method

if __name__ == "__main__":
    main()