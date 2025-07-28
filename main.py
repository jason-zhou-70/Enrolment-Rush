import tkinter as tk
from tkinter import messagebox
import utils
import random
import socket
import threading
import json

MAX_CLIENTS = 4

class GUI:
    """ Main tkinter GUI  window that can switch between different screens in-game."""
    def __init__(self):

        #  tkinter window constructor
        self.root = tk.Tk()
        self.root.geometry("800x720")
        self.root.title("Enrolment Rush v1.0")

        # when window is attempted to be closed
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)

        # each game screen is held in a container rather than the root directly
        self.container = tk.Frame(self.root)
        self.container.pack(fill="both", expand=True)

        self.screens = {}
        self.init_screens()
        self.show_screen("menu")

        self.root.mainloop()

    def init_screens(self):
        """ Each screen is added to the container, and this GUI class is passed as the screen controller. """
        self.screens["menu"] = MenuScreen(self.container, self)
        self.screens["choose_name"] = ChooseNameScreen(self.container, self)
        self.screens["waiting"] = WaitingScreen(self.container, self)
        self.screens["gameplay_course_selection"] = CourseSelectionScreen(self.container, self)
        self.screens["gameplay_course_cart"] = CourseCartScreen(self.container, self, None)

        for screen in self.screens.values():
            screen.grid(row=0, column=0, sticky="nsew")

        self.container.grid_rowconfigure(0, weight=1)
        self.container.grid_columnconfigure(0, weight=1)

    def show_screen(self, screen_name):
        """All screens are created during initialization. Changing screens is done by bringing desired screen
        to the front"""
        screen = self.screens[screen_name]

        # update course selection screen with new courses
        if screen_name == "gameplay_course_selection":
            screen.update_courses()

        screen.tkraise()  # bring screen to front

    def on_closing(self):
        """Used both by closing main gui window, and quit option"""
        if messagebox.askyesno("Quit?", message="Are you sure you want to quit?"):
            self.root.destroy()


class MenuScreen(tk.Frame):
    def __init__(self, parent, gui_controller):
        super().__init__(parent)
        self.gui_controller = gui_controller
        self.config(bg=utils.colours["background"])
        self.setup()

    def setup(self):
        title = tk.Label(self, text="ENROLMENT\nRUSH", font=('Arial', 48, 'bold'),
                         fg=utils.colours["foreground"], bg=utils.colours["background"])
        title.pack(padx=10, pady=10)

        subtitle = tk.Label(self, text="By Kazi, Colin, Jason, Cem", font=('Arial', 18, 'italic'),
                            fg=utils.colours["foreground"], bg=utils.colours["background"])
        subtitle.pack(padx=10, pady=10)

        start_button = tk.Button(self, text="START", font=('Arial', 32, 'bold', 'italic'),
                                 relief='flat', width=8, height=2,
                                 command=lambda: self.gui_controller.show_screen("choose_name"))

        start_button.pack(padx=10, pady=10)

        quit_button = tk.Button(self, text="QUIT", font=('Arial', 16, 'bold'), command=self.gui_controller.on_closing)
        quit_button.pack(padx=20, pady=20)


class ChooseNameScreen(tk.Frame):
    def __init__(self, parent, gui_controller):
        super().__init__(parent)
        self.local_username = None  # this will be the username for the specific client running this game
        self.textbox = None
        self.gui_controller = gui_controller
        self.config(bg=utils.colours["background"])
        self.setup()

    def setup(self):
        title = tk.Label(self, text="Enter your name", font=('Arial', 32, 'bold'),
                         fg=utils.colours["foreground"], bg=utils.colours["background"])
        title.pack(pady=(100, 10))

        self.textbox = tk.Text(self, height=1, font=('Arial', 20))
        self.textbox.pack(padx=200, pady=10)

        submit_button = tk.Button(self, text="SUBMIT", font=('Arial', 28, 'bold'),
                                  relief='flat',
                                  command=lambda: [self.get_username(), self.gui_controller.show_screen("waiting")])
        submit_button.pack(padx=10, pady=(10, 40))

        back_button = tk.Button(self, text="BACK", font=('Arial', 16, 'bold'), command=lambda:
                                self.gui_controller.show_screen("menu"))
        back_button.pack(padx=20, pady=10)

        quit_button = tk.Button(self, text="QUIT", font=('Arial', 16, 'bold'), command=self.gui_controller.on_closing)
        quit_button.pack(padx=20, pady=10)

    def get_username(self):
        self.local_username = self.textbox.get('1.0', tk.END)
        print(self.local_username)
        threading.Thread(target=self.connect_to_server, daemon=True).start()

    def connect_to_server(self):
        try:
            client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            client_socket.connect(('127.0.0.1', 11888)) # TODO: REPLACE IP WITH SERVER IP
            print("Connected to server")

            # Send this client's username to the server after connection
            client_socket.sendall(self.local_username.encode())

            # Wait for the server to tell us number of players and list of usernames
            buffer = ""
            while True:
                payload = client_socket.recv(1024).decode()
                
                buffer += payload

                while '\n' in buffer:
                    line, buffer = buffer.split('\n', 1)
                    try:
                        message = json.loads(line)
                        player_count = message['player_count'] # Number with player count
                        users = message['users'] # List of usernames ['user1', 'user2']...
                        print(f"Connected users ({player_count}/4): {users}")

                        if player_count == 4:
                            print("All players connected.")
                            # TODO: Start the game
                            client_socket.close()
                            return
                    except json.JSONDecodeError:
                        print("Failed to decode JSON:", line)

        except Exception as e:
            print(f"Error connecting to server: {e}")


class WaitingScreen(tk.Frame):
    def __init__(self, parent, gui_controller):
        super().__init__(parent)
        self.countdown_label = None
        self.player_label = None
        self.gui_controller = gui_controller
        self.player_count = 1  # for gui demo (should be the # players in lobby of server when client joins)
        self.countdown_time = 3  # seconds
        self.countdown_active = False
        self.config(bg=utils.colours["background"])
        self.setup()

    def setup(self):
        title = tk.Label(self, text="Waiting for other players to join...", font=('Arial', 36),
                         fg=utils.colours["foreground"], bg=utils.colours["background"])
        title.pack(padx=10, pady=10)

        self.player_label = tk.Label(self, text=f"Players: {self.player_count}/4", font=('Arial', 24),
                                     fg=utils.colours["foreground"], bg=utils.colours["background"])
        self.player_label.pack(padx=10, pady=20)

        self.countdown_label = tk.Label(self, text="", font=('Arial', 32), fg="red", bg=utils.colours["background"])
        self.countdown_label.pack(padx=10, pady=30)

        # for testing players joining lobby to move to next gui screen
        add_player_btn = tk.Button(self, text="simulate add player",
                                   command=self.add_player, font=('Arial', 16))
        add_player_btn.pack(padx=10, pady=10)

        back_button = tk.Button(self, text="BACK", font=('Arial', 16, 'bold'),
                                command=lambda: self.gui_controller.show_screen("menu"))

        back_button.pack(padx=10, pady=20)

    def add_player(self):
        if self.player_count < 4:
            self.player_count += 1
            self.player_label.config(text=f"Players: {self.player_count}/4")

            if self.player_count == 4:
                self.start_countdown()

    def start_countdown(self):
        self.countdown_time = 3
        self.countdown_active = True
        self.update_countdown()

    def update_countdown(self):
        if self.countdown_active and self.countdown_time > 0:
            self.countdown_label.config(text=f"Game starting in {self.countdown_time}...")
            self.countdown_time -= 1
            self.gui_controller.root.after(1000, self.update_countdown)  # 1000 ms
        elif self.countdown_active:  # countdown finished
            self.countdown_label.config(text="Starting game!")
            random_ms = random.randint(100, 2000)  # begin game after random time 100<t<2000 ms to avoid predictability
            self.gui_controller.root.after(random_ms,
                                           lambda: self.gui_controller.show_screen("gameplay_course_selection"))

    def reset_screen(self):
        self.player_count = 1
        self.countdown_time = 3
        self.countdown_active = False
        self.player_label.config(text=f"Players: {self.player_count}/4", fg="black")
        self.countdown_label.config(text="")


class CourseSelectionScreen(tk.Frame):
    def __init__(self, parent, gui_controller):
        super().__init__(parent)
        self.courses_frame = None
        self.none_button = None
        self.selected_course = tk.StringVar()
        self.selected_course.set("")
        self.course_vars = {}
        self.check = None
        self.check_state = None
        self.gui_controller = gui_controller
        self.config(bg=utils.colours["background"])
        self.setup()

    def setup(self):
        title = tk.Label(self, text="Course selection", font=('Arial', 42, 'bold'),
                         fg=utils.colours["foreground"], bg=utils.colours["background"])
        title.pack(anchor='nw', padx=20, pady=10)

        main_frame = tk.Frame(self, bg=utils.colours["background"])
        main_frame.pack(fill='both', expand=True, padx=20, pady=20)

        self.courses_frame = tk.Frame(main_frame, bg=utils.colours["background"])
        self.courses_frame.pack(side='left', fill='both', expand=True)

        # Right side - points and button
        right_frame = tk.Frame(main_frame, bg=utils.colours["background"], width=250)
        right_frame.pack(side='right', fill='y', padx=(40, 0))
        right_frame.pack_propagate(False)

        add_to_cart_button = tk.Button(right_frame, text="Add to Course Cart", font=('Arial', 16, 'bold'),
                                       relief='flat', width=14, height=2,
                                       command=lambda: self.gui_controller.show_screen("gameplay_course_cart"))

        add_to_cart_button.pack(side='bottom', padx=10, pady=10)

        # self.create_course_boxes(courses_frame)

    def update_courses(self):
        # Clear existing courses
        if self.courses_frame:
            for widget in self.courses_frame.winfo_children():
                widget.destroy()
        self.course_vars.clear()
        # Reset selection
        self.selected_course.set("__NONE__")

        # Create new courses
        self.create_course_boxes(self.courses_frame)

    def create_course_boxes(self, parent):

        course_items = list(utils.cmpt_courses.items())
        random_indices = sorted(random.sample(range(len(course_items)), min(5, len(course_items))))
        random_courses = dict(course_items[i] for i in random_indices)

        # hidden radio button for no selection state
        self.none_button = tk.Radiobutton(parent, variable=self.selected_course,value="__NONE__",
                                          bg=utils.colours["background"])
        self.selected_course.set("__NONE__")

        for i, (course_code, course_name) in enumerate(random_courses.items()):
            # Create a frame for each course
            course_frame = tk.Frame(parent, bg=utils.colours["course_container"], padx=20, pady=30)
            course_frame.pack(fill='x', pady=(0,15))

            # Create course label frame (left side)
            label_frame = tk.Frame(course_frame, bg=utils.colours["label_container"])
            label_frame.pack(side='left', fill='both', expand=True)

            # Course code label
            code_label = tk.Label(
                label_frame,
                text=course_code,
                font=('Arial', 16, 'bold'),
                fg=utils.colours["course_text"],
                bg=utils.colours["course_container"]
            )
            code_label.pack(anchor='w')

            value_label = tk.Label(
                label_frame,
                text=f"{course_name}",
                font=('Arial', 11),
                fg=utils.colours["course_text"],
                bg=utils.colours["course_container"]
            )
            value_label.pack(anchor='w', pady=(2, 0))

            # use radiobutton so only one course can be selected at a time
            course_select_button = tk.Radiobutton(
                course_frame,
                variable=self.selected_course,  # shared among all course buttons
                value=course_code,  # Each has unique value
                bg=utils.colours["course_container"],
                activebackground=utils.colours["course_container"],
                selectcolor='white',
                font=('Arial', 16),
                bd=2,
                highlightthickness=0,
                command=lambda name=course_code: self.on_course_select(name)
            )
            course_select_button.pack(side='right', padx=15)

            self.course_vars[course_code] = course_select_button

    def on_course_select(self, course_code):
        print(f"{course_code}")


class CourseCartScreen(tk.Frame):
    def __init__(self, parent, controller, course_code):
        super().__init__(parent)
        self.main_frame = None
        self.controller = controller
        self.course_code = course_code
        self.config(bg=utils.colours["background"])
        self.setup()

    def setup(self):
        title = tk.Label(self, text="Course Cart", font=('Arial', 38, 'bold'),
                         fg=utils.colours["foreground"], bg=utils.colours["background"])
        title.pack(anchor='nw', padx=20, pady=10)

        self.main_frame = tk.Frame(self, bg=utils.colours["background"])
        self.main_frame.pack(fill='both', expand=True, padx=20, pady=20)
        self.populate_course_cart()

    def populate_course_cart(self):


        if self.course_code is not None:

            course_frame = tk.Frame(self.main_frame, bg=utils.colours["background"], padx=20, pady=30)
            course_frame.pack(fill='x', pady=(0, 15))

            # Create course label frame (left side)
            label_frame = tk.Frame(course_frame, bg=utils.colours["background"])
            label_frame.pack(side='left', fill='both', expand=True)

            # Course code label
            code_label = tk.Label(
                label_frame,
                text=self.course_code,
                font=('Arial', 16, 'bold'),
                fg=utils.colours["course_text"],
                bg=utils.colours["course_container"]
            )
            code_label.pack(anchor='w')

            value_label = tk.Label(
                label_frame,
                text=f"{utils.cmpt_courses[self.course_code]}",
                font=('Arial', 11),
                fg=utils.colours["course_text"],
                bg=utils.colours["course_container"]
            )
            value_label.pack(anchor='w', pady=(2, 0))
        else:
            no_course = tk.Label(self.main_frame, text="No course selected.", font=('Arial', 24,),
                             fg=utils.colours["foreground"], bg=utils.colours["background"])
            no_course.pack(anchor='nw', padx=20, pady=10)

# class GUI_test:
#     def __init__(self):
#
#         #  tkinter window constructor
#         self.root = tk.Tk()
#
#         self.root.geometry("800x500")
#         self.root.title("Enrolment Rush v1.0")
#
#         self.label = tk.Label(self.root, text="Enrolment Rush", font=('Arial', 24))
#         self.label.pack(padx=10, pady=10)
#
#         self.textbox = tk.Text(self.root, height=5,font=('Arial', 16))
#         self.textbox.pack(padx=10, pady=10)
#
#         self.check_state = tk.IntVar()
#
#         self.check = tk.Checkbutton(self.root, text="Show Messagebox", font=('Arial', 16), variable=self.check_state)
#         self.check.pack(padx=10, pady=10)
#
#         self.button = tk.Button(self.root,text="Show Message", font=('Arial', 18), command=self.show_message)
#         self.button.pack(padx=10, pady=10)
#
#         self.root.protocol("WM_DELETE_WINDOW", self.on_closing)
#         self.root.mainloop()
#
#     def show_message(self):
#         if self.check_state.get() == 0:
#             print(self.textbox.get('1.0', tk.END))
#         else:
#             messagebox.showinfo(title="Message", message=self.textbox.get('1.0', tk.END))
#
#     def on_closing(self):
#         if messagebox.askyesno("Quit?", message="Are you sure you want to quit?"):
#             self.root.destroy()


if __name__ == '__main__':
    game = GUI()
