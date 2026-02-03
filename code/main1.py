# -*- coding: utf-8 -*-
"""
Created on Thu Apr 11 12:31:29 2024

@author: kavit
"""

import speech_recognition as sr
import imageio
import cv2

def gifplay(imgname):
    gif = imageio.mimread(imgname)
    nums = len(gif)
    print("Total {} frames in the gif!".format(nums))
    
    # convert form RGB to BGR 
    imgs = [cv2.cvtColor(img, cv2.COLOR_RGB2BGR) for img in gif]
    
    ## Display the gif
    i = 0
    
    for i in range(nums):
        cv2.imshow("gif", imgs[i])
        if cv2.waitKey(100)&0xFF == 27:
            break
        i = (i+1)%nums
    cv2.destroyAllWindows()
# Initialize recognizer
recognizer = sr.Recognizer()

# Function to convert speech to text
def speech_to_text():
    with sr.Microphone() as source:
        print("Listening...")
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)

    try:
        print("Recognizing...")
        text = recognizer.recognize_google(audio)
        print("You said:", text)
        return text
    except sr.UnknownValueError:
        print("Sorry, could not understand audio.")
    except sr.RequestError as e:
        print("Could not request results; {0}".format(e))

# Call the function to convert speech to text
for i in range(100):
    try:
        text = speech_to_text()
        
        a = text.find("stop")
        b = text.find("upside")
        c = text.find("love")
        d = text.find("peace")
        e = text.find("close")
        f = text.find("not cool")
        g = text.find("ok")
        
        
        
        if a !=-1:
            gifplay('stop.gif')
            print("result:stop")
        elif b!=-1:
            gifplay('pointingup.gif')
            print("result = look up ")
        elif c!=-1:
            gifplay('love.gif')
            print("")
        elif d!=-1:
            gifplay('peace.gif')
            print("")
        elif e!=-1:
            gifplay('close.gif')
            print("")
        elif f!=-1:
            gifplay('notcool.gif')
            print("")
        elif g!=-1:
            gifplay('okay.gif')
            print("")
        else:
            print("nothing detected")
    except:
        print('voice not clear and words not detected')