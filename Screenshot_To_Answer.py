from PIL import Image
from PIL import ImageGrab
import platform 
import pytesseract
from openai import OpenAI
import glob
import os
import time
import matplotlib.pyplot as plt
from pynput import keyboard
import tkinter as tk
left_x = 9
top_y = 232
right_x = 900
bottom_y = 700

        
def create_transparent_box(left_x, top_y, right_x, bottom_y, border_color="red", border_thickness=3):
    root = tk.Tk()
    current_os = platform.system()
    print(current_os)
    
    # Calculate width and height from coordinates
    width = right_x - left_x
    height = bottom_y - top_y
    
    # Position the window on the screen using geometry: 'widthxheight+x+y'
    root.geometry(f"{width}x{height}+{left_x}+{top_y}")
    
    # Remove window borders, title bar, and close buttons
    root.overrideredirect(True)
    
    # Keep the window on top of all other applications
    #root.call('wm', 'attributes', '.', '-topmost', '1')
    
    # Make a unique color key for transparency (e.g., bright purple/magenta)
    # Anything inside the window matching this exact color will become 100% see-through
    trans_color = "#abcdef" 
    root.config(bg=trans_color)
    root.wm_attributes("-alpha", 0.3)
    
    # Create the visible border box using a standard Canvas
    canvas = tk.Canvas(root, width=width, height=height, bg=trans_color, highlightthickness=0)
    canvas.pack(fill="both", expand=True)
    
    # Draw the rectangle outline slightly inset so it doesn't get clipped by the window edges
    canvas.create_rectangle(
        border_thickness // 2, 
        border_thickness // 2, 
        width - (border_thickness // 2), 
        height - (border_thickness // 2), 
        outline=border_color, 
        width=border_thickness
    )
    def keep_on_top():
        root.lift()                     # Push window to the absolute front
        root.after(10, keep_on_top)
    """
    if current_os == "Darwin":          # "Darwin" is the internal system name for macOS
        keep_on_top()
        """
def ss():
    
    
    bbox = (left_x, top_y, right_x, bottom_y)
    img = ImageGrab.grab(bbox=bbox)
    img.save("screenshot.png")
    
def update_label(ans):
    # This changes the text of the label when called
    result_label.config(text=ans)
def ans_q(label_widget):
    """
    latest_file = None 
    downloads_path = os.path.expanduser("~/Desktop")
    file_pattern = os.path.join(downloads_path, "*")

    # Find and read the newest file
    all_files = glob.glob(file_pattern)
    if all_files:
        latest_file = max(all_files, key=os.path.getmtime)
        print(f"Newest file: {latest_file}")
        img = Image.open(latest_file)
    
    ##plt.imshow(img) this was to show hte iamge but u good 
    #plt.axis('off')  # Hide pixel grid lines
    #plt.show() 
    #time.sleep(5) 
    
    # Read file (uncomment below if reading a text file)
    # with open(latest_file, 'r', encoding='utf-8') as f:
    #     print(f.read())
    else:
        print("Your Downloads folder is empty.")

"""
    ss()
# Initialize OpenAI client
    client = OpenAI(api_key="Your_API_KEY")

# Load PNG image
    image = Image.open("screenshot.png")

# Extract text from image
    question_text = pytesseract.image_to_string(image)

    print("Extracted Question:")
    print(question_text)

# Ask AI to answer the question
    response = client.responses.create(
        model="gpt-5",
        input=f"Answer this question:\n\n{question_text}"
    )

    answer = response.output_text
   # update_label(answer)
    label_widget.config(text=answer) # Directly update the passed widget
    print("\nAnswer:\n", answer)
"""
    
keyboard.add_hotkey("g", main)

# 3. Keep the script alive so it can listen for the keypresses
# This block waits until you press 'esc' to terminate the program
keyboard.wait("esc")
        
    """

def animate_press(event):
    # Shrink the button size and darken the color
    button.config(bg="#1e5bc6", fg="white")
    button.place(x=50, y=100, width=194, height=44)

def animate_release(event):
    # Restore original size, positioning, and color
    button.config(bg="#413d45", fg="white")
    button.place(x=50, y=100, width=200, height=50)
    # Execute button logic here


def qa():

# Create window
    root = tk.Tk()
    root.title("Question Answerer")
    root.geometry("300x150")

    # Create an empty, single-line text box
    result_label = tk.Label(root, text = "answer coming soon")
    result_label.pack(pady=20)

    # Create button
    button = tk.Button(
        root, 
        text="Get answer", 
        command=lambda: ans_q(result_label),
        height=2,
        width=20
    )
    button.pack(pady=10)
    # Launch the transparent box overlay safely right after the main window loads
    root.after(500, lambda: create_transparent_box(left_x, top_y, right_x, bottom_y))
    
    root.mainloop()
"""

#button.pack(expand=True)
button.bind("<Button-1>", animate_press)  
button.bind("<ButtonRelease-1>", animate_release)
"""
# Start UI

if __name__ == "__main__":
    qa()
    
    
    
