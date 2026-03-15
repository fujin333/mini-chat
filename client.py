from customtkinter import *
from PIL import Image
from socket import *
import threading


class ChatApp(CTk):

    def __init__(self):
        super().__init__()

        self.geometry("400x300")
        self.title("Mini Chat")

        img = CTkImage(Image.open('cat.jpg'), size=(400, 300))
        image_label = CTkLabel(self, text="", image=img)
        image_label.place(x=0, y=0)

        self.client = socket(AF_INET, SOCK_STREAM)
        self.client.connect(("localhost", 8080))

        self.chat = CTkTextbox(self, width=320, height=180)
        self.chat.pack(pady=10)

        self.entry = CTkEntry(self, placeholder_text="Напиши будь яке повідомлення:")
        self.entry.pack(pady=5)

        self.button = CTkButton(self, text="Send", command=self.send_message)
        self.button.pack(pady=5)

        # Потік для отримання повідомлень
        threading.Thread(target=self.receive_messages, daemon=True).start()

    def send_message(self):
        message = self.entry.get()

        if message != "":
            self.client.send(message.encode())
            self.chat.insert("end", "Я: " + message + "\n")
            self.entry.delete(0, END)

    def receive_messages(self):
        while True:
            try:
                data = self.client.recv(4096)
                if data:
                    message = data.decode()
                    self.chat.insert("end", message + "\n")
            except:
                break


app = ChatApp()
app.mainloop()