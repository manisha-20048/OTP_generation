#Email Automation
import random
import math
import smtplib#simple mail tranfer protocol library

digits="0123456789"
OTP=""

for i in range(6):
    OTP+=digits[math.floor(random.random()*10)]
otp=OTP+"is your otp"    
msg=OTP

s=smtplib.SMTP("smtp.gmail.com",587)
s.starttls()#secured mail
s.login("gosulamanisha5@gmail.com","noiq vbav yznz kcvs")
user="gosulamanisha5@gmail.com"
mailid=input("enter the mail which you want to send otp")
s.sendmail(user,mailid,msg)
while True:
    otp=input("enter the otp")
    if otp==OTP:
        print("otp is correct")
    else:
       print("incorrect otp")
