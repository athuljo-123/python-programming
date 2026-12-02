
class Time:
    def __init__(self, hour, minutes, second):
        self.__hour = hour
        self.__minutes = minutes
        self.__second = second

    
    def __add__(self, other):
        total_seconds = (
            self.__hour * 3600 +
            self.__minutes * 60 +
            self.__second +
            other.__hour * 3600 +
            other.__minutes * 60 +
            other.__second
        )

        h = total_seconds // 3600
        total_seconds = total_seconds % 3600

        m = total_seconds // 60
        s = total_seconds % 60

        return Time(h, m, s)

    def display(self):
        print(self.__hour, ":", self.__minutes, ":", self.__second)



t1 = Time(2, 45, 50)
t2 = Time(1, 30, 20)

print("First Time:")
t1.display()

print("Second Time:")
t2.display()


t3 = t1 + t2

print("Sum of two times:")
t3.display()
