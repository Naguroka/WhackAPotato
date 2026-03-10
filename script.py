import pyautogui
import keyboard
import time
import tkinter as tk
import threading

# Font size variable
font_size = 12

def on_press(event):
    # Store initial positions for dragging
    root.x = event.x_root
    root.y = event.y_root

def on_drag(event):
    # Calculate the delta movement
    deltax = event.x_root - root.x
    deltay = event.y_root - root.y
    # Update the window's position based on the delta, controlled to match mouse movement
    root.geometry(f"+{root.winfo_x() + deltax}+{root.winfo_y() + deltay}")
    # Update root.x and root.y to new positions for smoother dragging
    root.x = event.x_root
    root.y = event.y_root

def scan_for_images():
    global auto_mode, running
    while True:
        if auto_mode:
            # Step 2: Constantly scan for readyMsg.png every 1 second
            try:
                ready_location = pyautogui.locateOnScreen(
                    image="img/readyMsg.png",
                    confidence=0.8,
                    region=(312, 64, 1011, 108),
                )
                if ready_location:
                    # Step 3: Double click at mouse pos x685 y985
                    pyautogui.doubleClick(685, 985)
                    print("Starting...")
                    running = True
                    last_found_time = time.time()
                    time.sleep(3.5) 
                    
                    # Step 4 and 5: Run the main clicker until eye.png is not found for 2 seconds
                    while running and auto_mode:
                        try:
                            eye_location = pyautogui.locateOnScreen(
                                image="img/eye.png",
                                confidence=0.8,
                                region=[350, 280, 620, 570]
                            )
                            if eye_location:
                                pyautogui.click(eye_location)
                                print("Potato Found!")
                                last_found_time = time.time()
                            else:
                                if time.time() - last_found_time > 5:
                                    print("Potato not found for 5 seconds, returning to scan for Start Message.")
                                    running = False
                                    break
                        except pyautogui.ImageNotFoundException:
                            if time.time() - last_found_time > 5:
                                print("Potato not found for 5 seconds, returning to scan for readyMsg.")
                                running = False
                                break
                        time.sleep(0.1)  # Short delay to prevent tight loop
                else:
                    time.sleep(1)  # If readyMsg.png not found, wait 1 second before retrying
            except pyautogui.ImageNotFoundException:
                time.sleep(1)  # If readyMsg.png not found, wait 1 second before retrying
        else:
            time.sleep(0.1)  # Short delay to prevent tight loop when auto_mode is off

def toggle_auto_mode():
    global auto_mode, running
    auto_mode = not auto_mode
    if not auto_mode:
        running = False
    update_label()

def update_label():
    if auto_mode:
        status_label['text'] = "🤖 Auto Mode"
    else:
        status_label['text'] = "😿 Stopped..."
    root.update_idletasks()  # Update the geometry of the window to fit the new label size

# Create the main window
root = tk.Tk()
root.overrideredirect(True)  # Remove window border and title bar
root.attributes('-topmost', True)  # Keep window on top

root.x = root.y = 0  # Initialize coordinates for window dragging
root.bind('<Button-1>', on_press)
root.bind('<B1-Motion>', on_drag)

status_label = tk.Label(root, font=("Segoe UI Emoji", font_size))
status_label.pack(expand=True)

auto_mode = True  # Start in auto mode
running = False
startStopKey = "f7"

update_label()  # Initialize the window with the correct emoji

# Running the scanning in a separate thread
thread = threading.Thread(target=scan_for_images)
thread.daemon = True
thread.start()

while True:
    if keyboard.is_pressed(startStopKey):
        if not hasattr(root, 'isHolding') or not root.isHolding:
            root.isHolding = True
            toggle_auto_mode()
    else:
        root.isHolding = False
    root.update()  # This replaces time.sleep(0.1) to keep the loop responsive
