from selenium import webdriver
import booking.constants as cnst
import time

class booking(webdriver.Chrome):
    def __init__(self):
        #self.driver_path = driver_path
        super(booking,self).__init__()

    def land_first_page(self):
        self.get(cnst.Base_Url)
        time.sleep(10)