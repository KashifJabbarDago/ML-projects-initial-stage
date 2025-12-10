import pandas as pd 
import numpy as np 
import sklearn as linear_model
import matplotlib.pyplot as plt 

mobile_name = str(input("Enter Mobile Name: "))
mobile_ram = int(input("Enter Mobile RAM: "))
mobile_rom = int(input("Enter mobile storage/ROM: "))
ls = [mobile_name,mobile_ram,mobile_rom]
data_frame = pd.DataFrame(ls)
print(data_frame)
