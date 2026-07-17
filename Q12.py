class TemperatureConverter:

    @staticmethod
    def celsius_to_fahrenheit(c):
        f = (c * 9/5) + 32
        print("Temperature in Fahrenheit:", f)

TemperatureConverter.celsius_to_fahrenheit(30)