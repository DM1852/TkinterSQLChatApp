"""The chat window: the part of the chat app that the user sees and types into."""

import tkinter as tk
from tkinter import ttk
from tkinter.scrolledtext import ScrolledText


class ChatWindow:
    """The main window of the chat client.

    It shows the conversation at the top, and has a box and a button at the
    bottom for typing and sending new messages.
    """

    def __init__(self) -> None:
        # The main window, Every other widget is created inside it
        self.root = tk.Tk()
        self.root.title("Chat")
        self.root.minsize(400, 300)
        self._create_widgets()

    def _create_widgets(self) -> None:
        """Create the widgets inside the window: chat log, message box, send button"""
        # When the window is resized, give the extra space to row 0 and column 0.
        self.root.rowconfigure(0, weight=1)
        self.root.columnconfigure(0, weight=1)
        
        # The state "disabled" means the user cant type into it
        self.chat_log = ScrolledText(
            self.root, width=60, height=20, wrap="word", state="disabled"
        )
        self.chat_log.grid(
            row=0, column=0, columnspan=2, sticky="nsew", padx=10, pady=(10, 5)
        )
        
        # The box where the user types a new message
        self.message_entry = ttk.Entry(self.root)
        self.message_entry.grid(
            row=1, column=0, sticky="ew", padx=(10, 5), pady=(0, 10)
        )
        
        # No other method needs the button later, so it doesnt need "self."
        send_button = ttk.Button(self.root, text="Send", command=self.send_message) #click button
        send_button.grid(row=1, column=1, padx=(0, 10), pady=(0, 10))
        
        # Pressing Enter in the message box sends the message to
        self.message_entry.bind("<Return>", self.send_message) #enter key button
        self.message_entry.focus_set()
        

    def run(self) -> None:
        """Show the window and keep it open until the user closes it"""
        self.root.mainloop()

    def send_message(self, event: tk.Event | None = None) -> None:
        """Take the text from the message box and show it in the chat log"""
        text = self.message_entry.get().strip()
        if not text:
            return

        self.message_entry.delete(0, tk.END)
        self.show_message(f"You: {text}")

    def show_message(self, text: str) -> None:
        """Add one line of text to the bottom of the chat log"""
        self.chat_log.configure(state="normal")
        self.chat_log.insert(tk.END, text + "\n")
        self.chat_log.configure(state="disabled")
        self.chat_log.see(tk.END)


def main() -> None:
    """Open the chat window"""
    window = ChatWindow()
    window.run()


if __name__ == "__main__":
    main()