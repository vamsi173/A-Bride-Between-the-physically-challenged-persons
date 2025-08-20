import tkinter as tk
from tkinter import Message ,Text
import numpy as np
from PIL import Image, ImageTk
import pandas as pd
import tkinter.ttk as ttk
import tkinter.font as font
import time
import math
import pygame
import numpy as np
import argparse
import imutils
import time
import cv2
import sys
import speech_recognition as sr 
import os
import pytesseract
from gtts import gTTS
from PIL import Image
from playsound import playsound
from tkinter import *
from tkinter import ttk
import webbrowser
from PIL import Image
from tkinter import filedialog

window=tk.Tk()
window.title('Welcome')
window.geometry('1100x700')
window.configure(background="#4A7CFA")

lb1 = Label(window,text='Two Way Smart Communication between Physically',width=50,bg='#4A7CFA', height=2,font=('time',20,'bold'))
lb1.place(x=120,y=10)
lb7 = Label(window,text='Challenged and Normal People',width=40, height=2,bg='#4A7CFA', font=('time',20,'bold'))
lb7.place(x=210,y=75)

def text_to_speech():
    texttospeech = tk.Tk()
    texttospeech.title('Text to Speech')
    texttospeech.geometry('800x500')
    texttospeech.configure(background="#082BF4")
    name_var = tk.StringVar()
    def call_speech():
        str1=textbox.get("1.0","end-1c")
        var = gTTS(text=str1,lang='en', slow=False)
        var.save('hi_hello.mp3')
        os.system('mpg321 hi_hello.mp3')
        playsound('hi_hello.mp3')
    def call_good():
        playsound('hi_good_morning.mp3')
    def call_how():
        playsound('hi_how_r_u.mp3')
    def call_fine():
        playsound('hi_fine.mp3')
        
    userip = Label(texttospeech,text='Enter the text:',width=15,height=1)
    userip.place(x=50,y=100)
    textbox = Text(texttospeech,height=7,width=70)
    textbox.pack()
    textbox.place(x=200,y=100)
    textbox.focus()
    buttoncal = Button(texttospeech,text='Convert to Speech',width=20,height=1,command=call_speech)
    good_morn = Button(texttospeech,text='Hi Good morning',width=20,height=1,command=call_good)
    how_r_u = Button(texttospeech,text='Hi How are you',width=20,height=1,command=call_how)
    fine = Button(texttospeech,text='Hi I\'m fine.Thank you',width=20,height=1,command=call_fine)
    good_morn = Button(texttospeech,text='Hi Good morning',width=20,height=1,command=call_good)
    buttoncal.place(x=200,y=220)
    good_morn.place(x=50,y=300)
    how_r_u.place(x=250,y=300)
    fine.place(x=500,y=300)
    texttospeech.mainloop()


def speech_to_text():
    new=2;
    url="http://www.speechtexter.com";
    webbrowser.open(url,new=new);
    if cv2.waitKey(1) & 0xFF == ord('q'):
         pass


def Images_Voice():
    ImagetoSpeech = tk.Tk()
    ImagetoSpeech.title('Image to Speech')
    ImagetoSpeech.geometry('500x300')
    ImagetoSpeech.configure(background="#1710F3")
    name_var = tk.StringVar()
    def openFile():
        
        pytesseract.pytesseract.tesseract_cmd=r'C:\Program Files (x86)\Tesseract-OCR\tesseract.exe'
        filepath = filedialog.askopenfilename(initialdir="C:\\Users\\Meghana\\Desktop\\Gagana\\Assistance Device",title="Open file",filetypes=(("all files","*.*"),("png files","*.png")))
        
        img =   Image.open(filepath)
        text = pytesseract.image_to_string(img,lang='eng')

        lag = 'en'
        myobj = gTTS(text=text,lang=lag, slow =False)
        myobj.save("nf.mp3")
        print(text)
        playsound("nf.mp3")

    def capture():
        pytesseract.pytesseract.tesseract_cmd=r'C:\Program Files (x86)\Tesseract-OCR\tesseract.exe'
        cap = cv2.VideoCapture(0)
        sample=0;
        error=0
        print('Opening CAM')
        time.sleep(2)
        while(cap.isOpened()):
        #while(True):
            ret, img = cap.read()
            print(ret)
            if ret:
                
                gray=cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
                cv2.imshow('image',img)
                cv2.imwrite('image.png',img)
               # cv2.waitKey(1)
                sample=sample+1
                if (sample == 50):
                    sample =0
                    error=1
                    print('Camera break')
                    
                    cap.release()
            if error ==0:
                    print('Camera is interrupted\nPlease execute the script again')
    ##                cv2.destroyAllWindows()
            if error ==1:
                        print('image is caputured')
                        im = Image.open("image.png")
                        texts = pytesseract.image_to_string(im,lang = 'eng')
                        print(texts)
                        #temp = text.encode('utf-8')
                        #type(text)
                        ##############espeak#####################
                        #lag = 'en'
                        myobj = gTTS(text=texts,lang='en')
                        myobj.save("image.mp3")
                        playsound("image.mp3")
                        ###########################################
                        
                        
        cap.release()
        #cv2.destroyAllWindows()

    button = Button(ImagetoSpeech,text='Select image',width=15,height=1,command=openFile)
    button.place(x=100,y=100)

    button = Button(ImagetoSpeech,text='Capture Image',width=15, height=1,command=capture)
    button.place(x=300,y=100)

    ImagetoSpeech.mainloop()

    
def Color():
    cap=cv2.VideoCapture(0)
    while(1):
            _, img = cap.read()
                
            #converting frame(img i.e BGR) to HSV (hue-saturation-value)

            hsv=cv2.cvtColor(img,cv2.COLOR_BGR2HSV)

            #definig the range of red color
            red_lower=np.array([136,87,111],np.uint8)
            red_upper=np.array([180,255,255],np.uint8)

            #defining the Range of Green color
            green_lower=np.array([45,100,50],np.uint8)
            green_upper=np.array([75,255,255],np.uint8)

            #defining the Range of yellow color
            #yellow_lower=np.array([22,60,200],np.uint8)
            #yellow_upper=np.array([60,255,255],np.uint8)

            yellow_lower=np.array([25,50,70],np.uint8)
            yellow_upper=np.array([35,255,255],np.uint8)

            #defining the Range of blue color
            blue_lower=np.array([110,50,50],np.uint8)
            blue_upper=np.array([130,255,255],np.uint8)

            #defining the range of white color
            white_lower=np.array([0,0,231],np.uint8)
            white_upper=np.array([180,18,255],np.uint8)
            
            black_lower=np.array([0,0,0],np.uint8)
            black_upper=np.array([180,255,30],np.uint8)

            orange_lower=np.array([10,50,70],np.uint8)
            orange_upper=np.array([24,255,255],np.uint8)

            #finding the range of red,blue and yellow color in the image
            red=cv2.inRange(hsv, red_lower, red_upper)
            blue=cv2.inRange(hsv,blue_lower,blue_upper)
            green=cv2.inRange(hsv,green_lower,green_upper)
            yellow=cv2.inRange(hsv,yellow_lower,yellow_upper)
            white=cv2.inRange(hsv,white_lower,white_upper)
            black=cv2.inRange(hsv,black_lower,black_upper)
            orange=cv2.inRange(hsv,orange_lower,orange_upper)

            #Morphological transformation, Dilation  	
            kernal = np.ones((5 ,5), "uint8")

            red=cv2.dilate(red, kernal)
            res=cv2.bitwise_and(img, img, mask = red)

            blue=cv2.dilate(blue,kernal)
            res1=cv2.bitwise_and(img, img, mask = blue)

            green=cv2.dilate(green,kernal)
            res2=cv2.bitwise_and(img, img, mask = green)  

            yellow=cv2.dilate(yellow,kernal)
            res3=cv2.bitwise_and(img, img, mask = yellow)

            white=cv2.dilate(white,kernal)
            res3=cv2.bitwise_and(img, img, mask = white)

            black=cv2.dilate(black,kernal)
            res3=cv2.bitwise_and(img, img, mask = black)

            orange=cv2.dilate(orange,kernal)
            res3=cv2.bitwise_and(img, img, mask = orange)

        
            #Tracking the Red Color
            (contours,hierarchy)=cv2.findContours(red,cv2.RETR_TREE,cv2.CHAIN_APPROX_SIMPLE)

            for pic, contour in enumerate(contours):
                    area = cv2.contourArea(contour)
                    if(area>800):
                            
                            x,y,w,h = cv2.boundingRect(contour)	
                            img = cv2.rectangle(img,(x,y),(x+w,y+h),(0,0,255),2)
                            cv2.putText(img,"RED",(x,y),cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0,0,255))
                            print (' red')

                            time.sleep(1)
                            
            #Tracking the Blue Color
            (contours,hierarchy)=cv2.findContours(blue,cv2.RETR_TREE,cv2.CHAIN_APPROX_SIMPLE)
            for pic, contour in enumerate(contours):
                    area = cv2.contourArea(contour)
                    if(area>800):
                            x,y,w,h = cv2.boundingRect(contour)	
                            img = cv2.rectangle(img,(x,y),(x+w,y+h),(255,0,0),2)
                            cv2.putText(img,"BLUE",(x,y),cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255,0,0))
                            print ('BLUE')

                            time.sleep(1)


            #Tracking the green Color
            (contours,hierarchy)=cv2.findContours(green,cv2.RETR_TREE,cv2.CHAIN_APPROX_SIMPLE)
            for pic, contour in enumerate(contours):
                    area = cv2.contourArea(contour)
                    if(area>800):
                            x,y,w,h = cv2.boundingRect(contour)	
                            img = cv2.rectangle(img,(x,y),(x+w,y+h),(0,255,0),2)
                            cv2.putText(img,"green  color",(x,y),cv2.FONT_HERSHEY_SIMPLEX, 1.0, (0,255,0))
                            print ('GREEN')

                   
                            time.sleep(1)
    
            #Tracking the yellow Color
            (contours,hierarchy)=cv2.findContours(yellow,cv2.RETR_TREE,cv2.CHAIN_APPROX_SIMPLE)
            for pic, contour in enumerate(contours):
                     area = cv2.contourArea(contour)
                     if(area>800):
                            x,y,w,h = cv2.boundingRect(contour)	
                            img = cv2.rectangle(img,(x,y),(x+w,y+h),(255,255,0),2)
                            cv2.putText(img,"YELLOW",(x,y),cv2.FONT_HERSHEY_SIMPLEX, 1.0, (255,255,0))
                            print('YELLOW')
                            time.sleep(1)

            #Tracking the white Color
            (contours,hierarchy)=cv2.findContours(white,cv2.RETR_TREE,cv2.CHAIN_APPROX_SIMPLE)
            for pic, contour in enumerate(contours):
                     area = cv2.contourArea(contour)
                     if(area>800):
                            x,y,w,h = cv2.boundingRect(contour)	
                            img = cv2.rectangle(img,(x,y),(x+w,y+h),(255,255,255),2)
                            cv2.putText(img,"WHITE",(x,y),cv2.FONT_HERSHEY_SIMPLEX, 1.0, (255,255,255))
                            print('white')
                            time.sleep(1)

            #Tracking the black Color
            (contours,hierarchy)=cv2.findContours(black,cv2.RETR_TREE,cv2.CHAIN_APPROX_SIMPLE)
            for pic, contour in enumerate(contours):
                     area = cv2.contourArea(contour)
                     if(area>800):
                            x,y,w,h = cv2.boundingRect(contour)	
                            img = cv2.rectangle(img,(x,y),(x+w,y+h),(0,0,0),2)
                            cv2.putText(img,"BLACK",(x,y),cv2.FONT_HERSHEY_SIMPLEX, 1.0, (0,0,0))
                            print('black')
                            time.sleep(1)

            #Tracking the orange Color
##            (contours,hierarchy)=cv2.findContours(orange,cv2.RETR_TREE,cv2.CHAIN_APPROX_SIMPLE)
##            for pic, contour in enumerate(contours):
##                     area = cv2.contourArea(contour)
##                     if(area>800):
##                            x,y,w,h = cv2.boundingRect(contour)	
##                            img = cv2.rectangle(img,(x,y),(x+w,y+h),(255,165,0),2)
##                            cv2.putText(img,"ORANGE",(x,y),cv2.FONT_HERSHEY_SIMPLEX, 1.0, (255,165,0))
##                            print('orange')
##                            time.sleep(1)

            cv2.imshow("Color Tracking",img)
            if cv2.waitKey(10) & 0xFF == ord('q'):
                    cap.release()
                    cv2.destroyAllWindows()
                    break

def Gesture_text():
    cap = cv2.VideoCapture(0)
    time.sleep(3)
    error=0
    lower_thresh1 = 129
    upper_thresh1 = 255
    PI = math.pi
    j=0
    while(cap.isOpened()):
        #read image
        ret, img = cap.read()

        #get hand data from the rectangle sub window on the screen
        cv2.rectangle(img, (60, 60), (300, 300), (255, 255, 255), 4)
        crop_img = img[70:300, 70:300]
        crop_img1 = img[70:300, 70:300]

        #convert to greyscale
        grey = cv2.cvtColor(crop_img, cv2.COLOR_BGR2GRAY)

        hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)

        lower_red = np.array([0, 150, 50])
        upper_red = np.array([195, 255, 255])

        mask = cv2.inRange(hsv, lower_red, upper_red)
        res = cv2.bitwise_and(img, img, mask=mask)

        #applying gaussian blur

        value= (35, 35)
        blurred = cv2.GaussianBlur(grey, value, 0)

        #thresholdin: Otsu's Binarization method

        _, thresh1 = cv2.threshold(blurred, lower_thresh1, upper_thresh1,cv2.THRESH_BINARY_INV+cv2.THRESH_OTSU)

        #show thresholded image
        contours, hierarchy = cv2.findContours(thresh1.copy(),cv2.RETR_TREE,cv2.CHAIN_APPROX_NONE)

        #find contour with max area
        
        cnt = max(contours, key = lambda x: cv2.contourArea(x))

        area_of_contour = cv2.contourArea(cnt)

        # create bounding rectangle around the contour (can skip below two lines)
        x, y, w, h = cv2.boundingRect(cnt)
        cv2.rectangle(crop_img, (x, y), (x+w, y+h), (0, 0, 255), 0)

        # finding convex hull
        hull = cv2.convexHull(cnt)

        # drawing contours
        drawing = np.zeros(crop_img.shape,np.uint8)
        cv2.drawContours(drawing, [cnt], 0, (0, 255, 0), 0)
        cv2.drawContours(drawing, [hull], 0,(0, 0, 255), 0)

        # finding convex hull
        hull = cv2.convexHull(cnt, returnPoints=False)

        # finding convexity defects
        defects = cv2.convexityDefects(cnt, hull)
        count_defects = 0
        cv2.drawContours(thresh1, contours, -1, (0, 255, 0), 3)

        # applying Cosine Rule to find angle for all defects (between fingers)
        # with angle > 90 degrees and ignore defects
        for i in range(defects.shape[0]):
            s,e,f,d = defects[i,0]

            start = tuple(cnt[s][0])
            end = tuple(cnt[e][0])
            far = tuple(cnt[f][0])

            # find length of all sides of triangle
            a = math.sqrt((end[0] - start[0])**2 + (end[1] - start[1])**2)
            b = math.sqrt((far[0] - start[0])**2 + (far[1] - start[1])**2)
            c = math.sqrt((end[0] - far[0])**2 + (end[1] - far[1])**2)

            # apply cosine rule here
            angle = math.acos((b**2 + c**2 - a**2)/(2*b*c)) * 57

            # ignore angles > 90 and highlight rest with red dots
            if angle <= 90:
                count_defects += 1
                cv2.circle(crop_img, far, 1, [0,0,255], -1)
            dist = cv2.pointPolygonTest(cnt,far,True) #---

            # draw a line from start to end i.e. the convex points (finger tips)
            # (can skip this part)
            cv2.line(crop_img, start, end, [0, 255, 0], 2)
            moment = cv2.moments(cnt)
            perimeter = cv2.arcLength(cnt,True)
            area = cv2.contourArea(cnt)

            (x,y), radius = cv2.minEnclosingCircle(cnt)
            center = (int(x), int(y))
            radius = int(radius)
            cv2.circle(crop_img, center, radius, (255,0,0),2)

            area_of_circle = PI*radius*radius

            hull_test = cv2.convexHull(cnt)
            hull_area = cv2.contourArea(hull_test)
            solidity = float(area)/hull_area

            aspect_ratio = float(w)/h

            rect_area = w*h
            extent = float(area)/rect_area

            (x,y), (MA,ma), angle_t = cv2.fitEllipse(cnt)
            cv2.circle(crop_img, far, 5, [0,0,255], -1) #---

            if area_of_circle - area < 5000:
                cv2.putText(img, "Hi, Good Morning", (100, 100), cv2.FONT_HERSHEY_SIMPLEX, 2, 2)
                
        error=1
        #define actions required
        if count_defects == 1:

            if angle_t < 10:
               cv2.putText(img, "How are you?", (100, 100), cv2.FONT_HERSHEY_SIMPLEX, 2, 2)

            if 40< angle_t < 66:
               cv2.putText(img, "Did you complete the work?", (100, 100), cv2.FONT_HERSHEY_SIMPLEX, 2, 2)

            if 20 < angle_t < 35:
               cv2.putText(img, "Pass me the pen please", (100, 100), cv2.FONT_HERSHEY_SIMPLEX, 2, 2)

        elif count_defects == 2:
            if angle_t > 100:
               str = "How are you doing today?"
               cv2.putText(img, str, (100, 100), cv2.FONT_HERSHEY_SIMPLEX, 1, 2)
            else:
               str = "I am fine. Thank you"
               cv2.putText(img, str, (100, 100), cv2.FONT_HERSHEY_SIMPLEX, 1, 2)

        elif count_defects == 3:
            cv2.putText(img, "Good evening", (100, 100), cv2.FONT_HERSHEY_SIMPLEX, 2, 2)

        elif count_defects == 4:
            cv2.putText(img, "I am working", (100, 100), cv2.FONT_HERSHEY_SIMPLEX, 2, 2)

        else:
            if area > 12000:
                cv2.putText(img, "Had breakfast?", (100, 100), cv2.FONT_HERSHEY_SIMPLEX, 2, 2)
            else:
                if solidity < 0.85:
                    if aspect_ratio < 1:
                        if angle_t < 20:
                            cv2.putText(img, "Can I get water?", (100, 100), cv2.FONT_HERSHEY_SIMPLEX, 2, 2)
                        elif angle_t < 180:
                            cv2.putText(img, "I am busy today", (100, 100), cv2.FONT_HERSHEY_SIMPLEX, 2, 2)
                        elif angle_t < 168:
                            cv2.putText(img, "When are the exams?", (100, 100), cv2.FONT_HERSHEY_SIMPLEX, 2, 2)

                    elif aspect_ratio > 1.01:
                        cv2.putText(img, "I have mailed you", (100, 100), cv2.FONT_HERSHEY_SIMPLEX, 2, 2)

                    else:
                        if angle_t > 30 and angle_t < 100:
                            cv2.putText(img, "HHHHHHHHHHH", (100, 100), cv2.FONT_HERSHEY_SIMPLEX, 2, 2)

        #show appropriate images in windows
        cv2.imshow('Gesture', img)
        all_img = np.hstack((drawing, crop_img))

        #k=cv2.WaitKey(1)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    if error==0:
        print('Camera interrupted\n Please execute the script again')

lb2 = Button(window,text='Text to Speech',command=text_to_speech,width=15, height=2,bg="#F34E0D", fg='black',font=('time',15,'bold'))
lb2.place(x=450,y=150)

lb3 = Button(window,text='Speech to Text',command=speech_to_text,width=15, height=2,bg='#90EE90', fg='black',font=('time',15,'bold'))
lb3.place(x=450,y=250)

lb4 = Button(window,text='Image-to-Speech',command = Images_Voice,width=15, height=2,bg="#50123E", fg='black',font=('time',15,'bold'))
lb4.place(x=450,y=350)

lb5 = Button(window,text='Color Dectection',command=Color,width=15, height=2,bg="#1197EA", fg='black',font=('time',15,'bold'))
lb5.place(x=450,y=450)

lb6 = Button(window,text='Gesture to Text',command=Gesture_text,width=15, height=2,bg="#1E3E41", fg='black',font=('time',15,'bold'))
lb6.place(x=450,y=550)

window.mainloop()
