import datetime
import time
import pygame
import os

def set_alarm(alarm_time):
    print(f"Alarm set for {alarm_time}")
    sound_file = "AlarmSound.mp3"
    
    # Verify sound file exists
    if not os.path.exists(sound_file):
        print(f"Error: Sound file '{sound_file}' not found!")
        return
    
    pygame.mixer.init()  # Initialize mixer once at start
    
    try:
        while True:
            current_time = datetime.datetime.now().strftime("%H:%M:%S")
            print(f"\rCurrent time: {current_time}", end="", flush=True)
            
            if current_time >= alarm_time:
                print("\nWakey Wakey, it's time for school!!")
                pygame.mixer.music.load(sound_file)
                pygame.mixer.music.play()
                
                # Keep alarm sounding until user stops it
                while pygame.mixer.music.get_busy():
                    user_input = input("Press 'q' and Enter to stop alarm: ")
                    if user_input.lower() == 'q':
                        pygame.mixer.music.stop()
                        return
                    time.sleep(0.1)
    except ValueError:
            print("Invalid format! Please use HH:MM:SS (e.g., 07:30:00)")
    set_alarm(alarm_time)
   