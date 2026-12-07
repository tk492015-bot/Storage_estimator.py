#-------------------STORAGE ESTIMATOR--------------
#--------------------------------------------------
# Taking inputs of number of files from the user.
numberoffiles=int(input("Enter the number of files:"))
averagesizemb=float(input("Enter the average file size in mb:"))
# Calculating tatal mbs and gb's and giving results
total_mb=numberoffiles*averagesizemb
total_gb=total_mb/1024
print("------------Task1-----------------")
print("Total size of mb",total_mb)
print("Total size in gb",total_gb)
print("Total size in GB :", total_gb)

# ------------Task2-----------------
student_name=("Muhammad Talha Saud Khan")
file_count=20
average_size_mb=50.0
back_up_required=True
print("------------Task2-----------------")
print(student_name)
print(file_count)
print(average_size_mb)
print(back_up_required)
print(type(student_name),type(file_count),type(average_size_mb),type(back_up_required))
#---------- Task3-----------------
#Taking inputs of name, number of files and average file size from the user.
print("------------Task3-----------------")
name=input("Enter your name:")
print("Welcome",name)
file_count=int(input("Enter the number of files:"))
average_size_mb=float(input("Enter the average file size in MB:"))
#Calculating total storage in MB and giving results
total_mb=file_count*average_size_mb
print("Total storage in MB:",total_mb)

#---------- Task4-----------------
#Taking inputs from the user
print("------------Task4-----------------")
student_name=input("Enter your name:")
file_count=int(input("Enter the number of files:"))
average_size_mb=float(input("Enter the average file size in MB:"))
upload_speed_mbps=float(input("Enter upload speed in Mbps:"))
number_of_files = int(input("Number of files: "))
while number_of_files <= 0:
    print("Enter a number greater than zero")
    number_of_files = int(input("Number of files: "))

available_gb = float(input("Available storage (GB): "))
while available_gb <= 0:
    print("Available storage must be positive.")
    available_gb = float(input("Available storage (GB): "))
speed_mbps = float(input("Transfer speed (Mbps): "))
while speed_mbps <= 0:
    print("Transfer speed must be positive.")
    speed_mbps = float(input("Transfer speed (Mbps): "))
total_mb = 0
for file_number in range(1,number_of_files + 1):
    file_mb = float(input("Enter size for file " + str(file_number) + " (MB): "))
while file_mb <= 0:
    print("File size must be positive.")
    file_mb = float(input("Re-enter file size (MB): "))
total_mb += file_mb

total_gb = total_mb / 1024
transfer_seconds = (total_mb * 8) / speed_mbps

if total_gb <= available_gb:
    print("Storage result: Fits")
    print("Remaining GB:", round(available_gb - total_gb , 2))
else:
    print("Storage result: DOES NOT FIT")
    print("Shortfall GB:", round(total_gb - available_gb, 2))
if transfer_seconds < 60:
    print("Transfer category: short")
elif transfer_seconds <= 600:
    print("Transfer category: moderate")
else:
    print("Transfer category: long")

#Calculating the total storage in MB, GB, and ideal transfer time in seconds and minutes
total_mb=file_count*average_size_mb
total_gb=total_mb/1024
total_megabits=total_mb*8
transfer_seconds=total_megabits/upload_speed_mbps
transfer_minutes=transfer_seconds/60

#printing the results
print("Student Name:",student_name)
print("Total storage (MB):",total_mb)
print("Approx. total storage (GB):",total_gb)
print("Ideal transfer time (seconds):",transfer_seconds)
print("Ideal transfer time (minutes):",transfer_minutes)

#---------- Task5-----------------
#----------corrected code---------
#-----------A--------------------
print("------------Task5-----------------")
print("--------------PartA--------------------")
name=input("Enter your name:")#added the circular bracket to fix syntax error
print("Hello",name)
#-----------B--------------------
print("--------------PartB--------------------")
age=int(input("Enter your age:"))#added int so that input return integer not string.
next_age=age+1
print(next_age)
#-----------C--------------------
print("--------------PartC--------------------")
total_mb=2048
total_gb=total_mb/1024 #total gb =total mb / 1024 instead of *
print(total_gb)

