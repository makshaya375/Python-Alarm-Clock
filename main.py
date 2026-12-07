#Python Alarm Clock
import time
import datetime #rep of str module in time
import pygame #easy for sound effects
def set_alarm(alarm_time):
    print(f"Alarm set for {alarm_time}")
    sound_file="music.alarm.mp3"
    is_running=True
    while is_running:
        current_time=datetime.datetime.now().strftime("%H:%M:%S")
        print(current_time)
        if current_time==alarm_time:
            print("WAKE UP!!!🌤️")
            pygame.mixer.init()  #mixer=>for playing songs
            pygame.mixer.music.load(sound_file)
            pygame.mixer.music.play()
            while pygame.mixer.music.get_busy():
                time.sleep(1)
            is_running=False
        time.sleep(1)




if __name__=="__main__":
    alarm_time=input("Enter alarm Time (HH:MM:SS) : ")
    set_alarm(alarm_time)