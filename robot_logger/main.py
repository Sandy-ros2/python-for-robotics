from sensor import TemperatureSensor
from logger import Logger

sensor = TemperatureSensor()
logger = Logger()

value = sensor.read()
logger.log(value)
