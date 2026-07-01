class Sensor:
    def read (self):
        return True

class TemperatureData(Sensor):
    def temp_read(self):
        if self.read():
            return 25


temp_data  = TemperatureData()
print(temp_data.read())
print(temp_data.temp_read())


    