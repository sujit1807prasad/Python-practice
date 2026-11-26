import time

while True:

 current_time=time.strftime("%H:%M:%S")#formatting the time in hours, minutes and seconds
 print(current_time, end="\r")#end="\r" is used to overwrite the previous output in the console

 time.sleep(1)#sleep() is used to pause the execution of the program for 1 second