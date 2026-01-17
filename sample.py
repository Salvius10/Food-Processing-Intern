class Car:
    model = 'Maruthi swift'

    def __init__(self, e, c):
        self.engine = e
        self.color = c

    def __str__(self):
        return f'Your {self.model} car\'s engine capacity is {self.engine} and its color is {self.color}'

    def model_year(self, year):
        return f'Manufactured year {year}'


class Fuel(Car):
    def model_year(self, year):
        return super().model_year(year)


# ca = Car('1500cc', 'Red')
# ca2 = Car('2000cc', 'Baige')
# print(ca)
# print(ca.model_year(2007))
# print(ca2)
# print(ca2.model_year(2004))


f = Fuel('1500cc', 'Red')
print(f.model_year(2000))

