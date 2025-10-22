import customtkinter as ctk
from PIL import Image, ImageTk
import ghiblified_vid as cr
import ghiblified_img as ci
import ghiblified_sketch as ps

def open_image():
    ci.refined_cartoon()

def open_video():
    cr.cartoonvid()

def open_sketch():
    ps.pencilSketch()

app = ctk.CTk()
app.title("Ghiblify")
app.geometry("800x600")
app.configure(bg='#E8F4EA')

bg_image = Image.open("wall2.jpg")
bg_image = bg_image.resize((800, 600), Image.Resampling.LANCZOS)
bg_photo = ImageTk.PhotoImage(bg_image)

bg_label = ctk.CTkLabel(app, image=bg_image, text="")
bg_label.place(relwidth=1, relheight=1)

main_frame = ctk.CTkFrame(app, fg_color="transparent")
main_frame.pack(expand=True, padx=20, pady=40)

header = ctk.CTkLabel(main_frame, 
                     text="GHIBLIFIED", 
                     font=("Arial Bold", 24),
                     text_color="#009000")
header.pack(pady=(0, 20))

button_style = {
    "corner_radius": 12,
    "fg_color": "#4CAF50",
    "hover_color": "#45A049",
    "text_color": "white",
    "font": ("Arial", 16),
    "width": 220,
    "height": 45
}

btn_frame = ctk.CTkFrame(main_frame, fg_color="transparent")
btn_frame.pack()

btn_image = ctk.CTkButton(btn_frame, 
                         text="Ghiblify Image", 
                         command=open_image,
                         **button_style)
btn_image.grid(row=0, column=0, padx=15, pady=10)

btn_video = ctk.CTkButton(btn_frame, 
                         text="Ghiblify Video", 
                         command=open_video,
                         **button_style)
btn_video.grid(row=1, column=0, padx=15, pady=10)

btn_sketch = ctk.CTkButton(btn_frame, 
                         text="Ghiblify Sketch", 
                         command=open_sketch,
                         **button_style)
btn_sketch.grid(row=2, column=0, padx=15, pady=10)

status_bar = ctk.CTkFrame(app, height=30, fg_color="#D6E8D8")
status_bar.pack(side="bottom", fill="x")

status_label = ctk.CTkLabel(status_bar, 
                          text="", 
                          text_color="#2A5934",
                          font=("Arial", 10))
status_label.pack(side="left", padx=20)
app.mainloop()