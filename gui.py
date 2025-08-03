# gui.py

import tkinter as tk
from tkinter import messagebox
import utils
import random
from client import ClientConnection


class GUI:
    """ Main tkinter GUI window that can switch between different screens in-game. """
    def __init__(self):
        # tkinter window constructor
        self.root = tk.Tk()
        self.root.geometry("800x720")
        self.root.title("Enrolment Rush v1.0")

        # when window is attempted to be closed
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)

        # each game screen is held in a container rather than the root directly
        self.container = tk.Frame(self.root)
        self.container.pack(fill="both", expand=True)

        self.current_round = 1  # initial round
        self.max_rounds = 3
        self.screens = {}
        self.init_screens()
        self.show_screen("menu")

        self.root.mainloop()

    def init_screens(self):
        """ Each screen is added to the container, and this GUI class is passed as the screen controller. """
        self.screens["menu"] = MenuScreen(self.container, self)
        self.screens["choose_name"] = ChooseNameScreen(self.container, self)
        self.screens["waiting_to_join"] = WaitingForPlayersScreen(self.container, self)
        self.screens["gameplay_course_selection"] = CourseSelectionScreen(self.container, self)
        self.screens["gameplay_course_cart"] = CourseCartScreen(self.container, self)
        self.screens["waiting_next_round"] = WaitingForNextRoundScreen(self.container, self)
        self.screens["game_over"] = GameOverScreen(self.container, self)

        for screen in self.screens.values():
            screen.grid(row=0, column=0, sticky="nsew")

        self.container.grid_rowconfigure(0, weight=1)
        self.container.grid_columnconfigure(0, weight=1)

    def show_screen(self, screen_name, update_courses=True):
        """All screens are created during initialization. Changing screens is done by bringing desired screen
        to the front"""
        screen = self.screens[screen_name]

        # update course selection screen with new courses
        if screen_name == "gameplay_course_selection" and update_courses is True:
            screen.update_courses()

        # update course cart screen with selected course
        elif screen_name == "gameplay_course_cart":
            selected_course = self.screens["gameplay_course_selection"].selected_course.get()
            if selected_course != "__NONE__":
                screen.update_cart(selected_course)
            else:
                screen.update_cart(None)

        screen.tkraise()  # bring screen to front

    def next_round(self):
        self.current_round += 1
        if self.current_round > self.max_rounds:
            self.show_screen("game_over")
        else:
            self.screens["waiting_next_round"].reset_screen()
            self.show_screen("waiting_next_round")

    def reset_game(self):
        self.current_round = 1
        self.screens["waiting_to_join"].reset_screen()
        self.screens["waiting_next_round"].reset_screen()
        self.screens["gameplay_course_selection"].update_courses()
        self.screens["gameplay_course_cart"].update_cart(None)

        choose_name_screen = self.screens["choose_name"]
        choose_name_screen.textbox.delete('1.0', tk.END)
        choose_name_screen.local_username = None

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
        title = tk.Label(self, text="ENROLMENT\nRUSH", font=('Arial', 48, 'bold'), fg=utils.colours["foreground"],
                         bg=utils.colours["background"])
        title.pack(padx=10, pady=10)

        subtitle = tk.Label(self, text="By Kazi, Colin, Jason, Cem", font=('Arial', 18, 'italic'),
                            fg=utils.colours["foreground"], bg=utils.colours["background"])
        subtitle.pack(padx=10, pady=10)

        start_button = tk.Button(self, text="START", font=('Arial', 32, 'bold', 'italic'), relief='flat', width=8,
                                 height=2, command=lambda: self.gui_controller.show_screen("choose_name"))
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
        title = tk.Label(self, text="Enter your name", font=('Arial', 32, 'bold'), fg=utils.colours["foreground"],
                         bg=utils.colours["background"])
        title.pack(pady=(100, 10))

        self.textbox = tk.Text(self, height=1, font=('Arial', 20))
        self.textbox.pack(padx=200, pady=10)

        submit_button = tk.Button(self, text="SUBMIT", font=('Arial', 28, 'bold'), relief='flat',
                                  command=self.get_username)
        submit_button.pack(padx=10, pady=(10, 40))

        back_button = tk.Button(self, text="BACK", font=('Arial', 16, 'bold'),
                                command=self.back_to_menu)
        back_button.pack(padx=20, pady=10)

        quit_button = tk.Button(self, text="QUIT", font=('Arial', 16, 'bold'),
                                command=self.gui_controller.on_closing)
        quit_button.pack(padx=20, pady=10)

    # previous naive version (commented out for reference)
    # def get_username(self):
    #     self.local_username = self.textbox.get('1.0', tk.END)
    #     ClientConnection(self.local_username)

    def get_username(self):  # Kazi code: updated to strip and pass callback
        self.local_username = self.textbox.get('1.0', tk.END).strip()  # Kazi code: strip newline and whitespace
        print(f"[GUI] get_username -> {self.local_username!r}")  # Kazi code: debug
        self.gui_controller.local_username = self.local_username # Colin code: local username tracker

        waiting_screen = self.gui_controller.screens["waiting_to_join"]  # Kazi code: grab waiting screen

        def catch_connection_error(err): # Shows error if server isn't on
            print(f"Cannot establish connection with server! Check if the server is on.\nErr:{err}")
            self.gui_controller.root.after(0, lambda: messagebox.showerror(
                "Cannot establish connection with server",
                f"Please check if the server is running!\n{err}"
            ))

        def on_connection_success(established): # If the json parses on the server, assume successful connection
            if established:
                print("Connection success")
                self.gui_controller.root.after(0, lambda: self.gui_controller.show_screen("waiting_to_join"))
            else:
                print("Connection not established")

        print(f"[GUI] waiting_screen.network_update = {waiting_screen.network_update}")  # Kazi code: debug

        # original: ClientConnection(self.local_username)
        self.client_connection = ClientConnection(  # Kazi code: keep reference so it isn't garbage-collected
            self.local_username,
            lobby_update_callback=waiting_screen.network_update,  # Kazi code: pass callback
            lobby_fail_callback=catch_connection_error, # Colin code: pass callback
            lobby_success_callback = on_connection_success # Colin code: pass callback
        )

        print("[GUI] ClientConnection created.")  # Kazi code: debug

    def back_to_menu(self):
        if self.client_connection:
            self.client_connection.disconnect()
            self.client_connection = None
        self.gui_controller.show_screen("menu")


class GeneralWaitingScreen(tk.Frame):
    """A base class used for waiting screens. There are two classes that extend this class: one for the beginning of
    the game WaitingForPlayersScreen, and one for the beginning of the next rounds WaitingForNextRoundScreen. """
    def __init__(self, parent, gui_controller, title_text="Waiting...", waiting_type=0):
        super().__init__(parent)
        self.round_label = None
        self.players_frame = None
        self.countdown_label = None
        self.num_players_label = None
        self.player_names = []
        self.player_name_labels = []
        self.gui_controller = gui_controller
        self.title_text = title_text
        self.countdown_time = 3  # seconds
        self.countdown_active = False
        self.config(bg=utils.colours["background"])

        self.countdown_text1 = ""
        self.countdown_text2 = ""
        if waiting_type == 0:  # game
            self.countdown_text1 = "Game"
            self.countdown_text2 = "game"
        if waiting_type == 1:  # round
            self.countdown_text1 = "Next round"
            self.countdown_text2 = "next round"

        self.setup()

    # Kazi code: working thread-safe lobby update method
    def network_update(self, player_count, users):  # Kazi code
        def apply():  # Kazi code
            print(f"[GUI] network_update invoked: {player_count} {users}")  # Kazi code: debug
            self.player_names = users.copy()  # Kazi code
            self.update_player_display()  # Kazi code
            if len(self.player_names) == 4 and not self.countdown_active:  # Kazi code
                self.start_countdown()  # Kazi code
        self.gui_controller.root.after(0, apply)  # Kazi code: marshal to main thread

    def setup(self):
        title = tk.Label(self, text="Waiting for other players to join...", font=('Arial', 36),
                         fg=utils.colours["foreground"], bg=utils.colours["background"])
        title.pack(padx=10, pady=10)

        self.round_label = tk.Label(
            self,
            text=f"Round {self.gui_controller.current_round}/{self.gui_controller.max_rounds}",
            font=('Arial', 20),
            fg=utils.colours["foreground"],
            bg=utils.colours["background"]
        )
        self.round_label.pack(padx=10, pady=5)

        self.num_players_label = tk.Label(
            self,
            text=f"Players: {len(self.player_names)}/4",
            font=('Arial', 24),
            fg=utils.colours["foreground"],
            bg=utils.colours["background"]
        )
        self.num_players_label.pack(padx=10, pady=20)

        self.players_frame = tk.Frame(self, bg=utils.colours["background"], height=150)
        self.players_frame.pack(fill='both', expand=True, padx=20, pady=20)
        self.players_frame.pack_propagate(False)

        self.countdown_label = tk.Label(self, text="", font=('Arial', 32), fg="red",
                                        bg=utils.colours["background"])
        self.countdown_label.pack(padx=10, pady=30)

        button_frame = tk.Frame(self, bg=utils.colours["background"], height=150)
        button_frame.pack(side='bottom', expand=True, padx=20, pady=20)

        self.setup_buttons(button_frame)

    def setup_buttons(self, button_frame):
        # for testing players joining lobby to move to next gui screen
        add_player_btn = tk.Button(
            button_frame,
            text="simulate add player",
            command=self.simulate_add_player,
            font=('Arial', 16)
        )
        add_player_btn.pack(padx=10, pady=10)

        back_button = tk.Button(
            button_frame,
            text="BACK",
            font=('Arial', 16, 'bold'),
            command=lambda: self.gui_controller.show_screen("menu")
        )
        back_button.pack(padx=10, pady=20)

    def add_player(self, player_name):
        if len(self.player_names) < 4:
            self.player_names.append(player_name)
            self.update_player_display()

            if len(self.player_names) == 4:
                self.start_countdown()

    def simulate_add_player(self):
        test_names = ['Player 1', 'Player 2', 'Player 3', 'Player 4']
        if len(self.player_names) < 4:
            self.add_player(test_names[len(self.player_names)])

    def update_player_display(self):
        self.num_players_label.config(text=f"Players: {len(self.player_names)}/4")
        self.round_label.config(
            text=f"Round {self.gui_controller.current_round}/{self.gui_controller.max_rounds}"
        )

        for label in self.player_name_labels:
            label.destroy()
        self.player_name_labels.clear()

        local_username = self.gui_controller.local_username # Colin code: grab local name

        for name in self.player_names:
            player_frame = tk.Frame(self.players_frame, bg=utils.colours["background"])
            player_frame.pack(pady=2, anchor='center')

            if name == local_username:
                name_label = tk.Label(
                    player_frame,
                    text=name,
                    font=('Arial', 18, 'bold'),
                    fg='blue',  # Or use a color from your utils.colours dict
                    bg=utils.colours["background"]
                )
            else:
                name_label = tk.Label(
                    player_frame,
                    text=name,
                    font=('Arial', 18, 'bold'),
                    fg=utils.colours["foreground"],
                    bg=utils.colours["background"]
                )

            name_label.pack(side='left')

            joined_label = tk.Label(
                player_frame,
                text=" joined",
                font=('Arial', 18, 'italic'),
                fg=utils.colours["foreground"],
                bg=utils.colours["background"]
            )
            joined_label.pack(side='left')

            # for cleanup
            self.player_name_labels.extend([player_frame, name_label, joined_label])

    def start_countdown(self):
        self.countdown_time = 3
        self.countdown_active = True
        self.update_countdown()

    def update_countdown(self):
        if self.countdown_active and self.countdown_time > 0:
            self.countdown_label.config(
                text=f"{self.countdown_text1} starting in {self.countdown_time}..."
            )
            self.countdown_time -= 1
            self.gui_controller.root.after(1000, self.update_countdown)  # 1000 ms
        elif self.countdown_active:
            self.countdown_label.config(text=f"Starting {self.countdown_text2}!")
            random_ms = random.randint(100, 2000)
            self.gui_controller.root.after(random_ms, self.on_countdown_complete)

    def on_countdown_complete(self):
        self.gui_controller.show_screen("gameplay_course_selection")

    def reset_screen(self):
        self.player_names.clear()
        self.countdown_time = 3
        self.countdown_active = False
        self.num_players_label.config(text=f"Players: {len(self.player_names)}/4")
        self.round_label.config(
            text=f"Round {self.gui_controller.current_round}/{self.gui_controller.max_rounds}"
        )
        self.countdown_label.config(text="")

        for label in self.player_name_labels:
            label.destroy()
        self.player_name_labels.clear()


class WaitingForPlayersScreen(GeneralWaitingScreen):
    def __init__(self, parent, gui_controller):
        super().__init__(
            parent,
            gui_controller,
            "Waiting for other players to join...",
            waiting_type=0
        )


class WaitingForNextRoundScreen(GeneralWaitingScreen):
    def __init__(self, parent, gui_controller):
        super().__init__(
            parent,
            gui_controller,
            "Waiting for other players to finish round...",
            waiting_type=1
        )

    def setup_buttons(self, button_frame):
        super().setup_buttons(button_frame)  # Use default buttons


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
        title = tk.Label(
            self,
            text="Course selection",
            font=('Arial', 42, 'bold'),
            fg=utils.colours["foreground"],
            bg=utils.colours["background"]
        )
        title.pack(anchor='nw', padx=20, pady=10)

        main_frame = tk.Frame(self, bg=utils.colours["background"])
        main_frame.pack(fill='both', expand=True, padx=20, pady=20)

        self.courses_frame = tk.Frame(main_frame, bg=utils.colours["background"])
        self.courses_frame.pack(side='left', fill='both', expand=True)

        right_frame = tk.Frame(main_frame, bg=utils.colours["background"], width=250)
        right_frame.pack(side='right', fill='y', padx=(40, 0))
        right_frame.pack_propagate(False)

        add_to_cart_button = tk.Button(
            right_frame,
            text="Add to Course Cart",
            font=('Arial', 16, 'bold'),
            relief='flat',
            width=14,
            height=2,
            command=self.add_to_cart
        )
        add_to_cart_button.pack(side='bottom', padx=10, pady=10)

    def add_to_cart(self):
        if self.selected_course.get() in ("__NONE__", ""):
            tk.messagebox.showwarning("No Selection", "Please select a course before adding to cart.")
            self.gui_controller.root.focus_force()
        else:
            self.gui_controller.show_screen("gameplay_course_cart")

    def update_courses(self):
        if self.courses_frame:
            for widget in self.courses_frame.winfo_children():
                widget.destroy()
        self.course_vars.clear()

        self.selected_course.set("__NONE__")

        self.create_course_boxes(self.courses_frame, utils.cmpt_courses_new)

    def create_course_boxes(self, parent, courses_available):
        course_items = list(courses_available.items())
        random_indices = sorted(random.sample(range(len(course_items)), min(5, len(course_items))))
        random_courses = dict(course_items[i] for i in random_indices)

        # hidden radio button for no selection state
        self.none_button = tk.Radiobutton(
            parent,
            variable=self.selected_course,
            value="__NONE__",
            bg=utils.colours["background"]
        )
        self.selected_course.set("__NONE__")

        for course_code, course_info in random_courses.items():
            course_frame = tk.Frame(parent, bg=utils.colours["course_container"], padx=20, pady=20)
            course_frame.pack(fill='x', pady=(0, 15))

            # course info
            label_frame = tk.Frame(course_frame, bg=utils.colours["label_container"])
            label_frame.pack(side='left', fill='both', expand=True)

            code_label = tk.Label(
                label_frame,
                text=course_code,
                font=('Arial', 16, 'bold'),
                fg=utils.colours["course_text"],
                bg=utils.colours["course_container"]
            )
            code_label.pack(anchor='w')

            name_label = tk.Label(
                label_frame,
                text=course_info["name"],
                font=('Arial', 11),
                fg=utils.colours["course_text"],
                bg=utils.colours["course_container"]
            )
            name_label.pack(anchor='w', pady=(2, 0))

            # points, seats, and selection button
            right_info_frame = tk.Frame(course_frame, bg=utils.colours["course_container"])
            right_info_frame.pack(side='right', padx=(10, 0))



            seats_label = tk.Label(
                right_info_frame,
                text=f"Seats available: {course_info['available_seats']}",
                font=('Arial', 12, 'bold'),
                fg=utils.colours["course_text"],
                bg=utils.colours["course_container"]
            )
            seats_label.pack(anchor='center')

            course_select_button = tk.Radiobutton(
                right_info_frame,
                variable=self.selected_course,
                value=course_code,
                bg=utils.colours["course_container"],
                activebackground=utils.colours["course_container"],
                selectcolor='white',
                font=('Arial', 16),
                bd=2,
                highlightthickness=0,
                command=lambda name=course_code: self.on_course_select(name)
            )
            course_select_button.pack(anchor='center', pady=2)

            points_label = tk.Label(
                right_info_frame,
                text=f"Points: {course_info['points']}",
                font=('Arial', 10, 'bold'),
                fg=utils.colours["course_text"],
                bg=utils.colours["course_container"]
            )
            points_label.pack(anchor='center')



            self.course_vars[course_code] = course_select_button

    def on_course_select(self, course_code):
        pass


class CourseCartScreen(tk.Frame):
    def __init__(self, parent, gui_controller):
        super().__init__(parent)
        self.courses_frame = None
        self.gui_controller = gui_controller
        self.course_code = None
        self.config(bg=utils.colours["background"])
        self.setup()

    def setup(self):
        title = tk.Label(
            self,
            text="Course Cart",
            font=('Arial', 42, 'bold'),
            fg=utils.colours["foreground"],
            bg=utils.colours["background"]
        )
        title.pack(anchor='nw', padx=20, pady=10)

        main_frame = tk.Frame(self, bg=utils.colours["background"])
        main_frame.pack(fill='both', expand=True, padx=20, pady=20)

        button_frame = tk.Frame(main_frame, bg=utils.colours["background"])
        button_frame.pack(side='bottom', fill='x', pady=(20, 0))

        self.courses_frame = tk.Frame(main_frame, bg=utils.colours["background"])
        self.courses_frame.pack(side='left', fill='both', expand=True)

        right_frame = tk.Frame(main_frame, bg=utils.colours["background"], width=250)
        right_frame.pack(side='right', fill='y', padx=(40, 0))
        right_frame.pack_propagate(False)

        back_button = tk.Button(
            button_frame,
            text="Back",
            font=('Arial', 16, 'bold'),
            relief='flat',
            width=14,
            height=2,
            command=lambda: self.gui_controller.show_screen("gameplay_course_selection", update_courses=False)
        )
        back_button.pack(side='left')

        enrol_button = tk.Button(
            button_frame,
            text="Finish Enrolling",
            font=('Arial', 16, 'bold'),
            relief='flat',
            width=14,
            height=2,
            command=self.enrol
        )
        enrol_button.pack(side='right')

    def enrol(self):
        result = messagebox.askyesno(
            "Confirm",
            "Are you sure you want to enroll? You cannot undo this action."
        )
        if result:
            if self.course_code not in utils.available_courses:
                messagebox.showerror("Error: Unable to enrol", f"{self.course_code} is full.")
                self.gui_controller.show_screen("gameplay_course_selection", update_courses=False)
                self.gui_controller.root.focus_force()
            else:
                messagebox.showinfo("Success", f"{self.course_code} has been added to your schedule.")
                self.gui_controller.next_round()

    def update_cart(self, course_code):
        """update the cart with the selected course"""
        self.course_code = course_code
        for widget in self.courses_frame.winfo_children():
            widget.destroy()
        self.populate_course_cart()

    def populate_course_cart(self):
        if self.course_code is not None:
            course_frame = tk.Frame(
                self.courses_frame,
                bg=utils.colours["course_container"],
                padx=20,
                pady=30
            )
            course_frame.pack(fill='x', pady=(0, 15))

            label_frame = tk.Frame(course_frame, bg=utils.colours["course_container"])
            label_frame.pack(side='left', fill='both', expand=True)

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
            no_course = tk.Label(
                self.courses_frame,
                text="No course selected.",
                font=('Arial', 24),
                fg=utils.colours["foreground"],
                bg=utils.colours["background"]
            )
            no_course.pack(anchor='nw', padx=20, pady=10)


class GameOverScreen(tk.Frame):
    def __init__(self, parent, gui_controller):
        super().__init__(parent)
        self.gui_controller = gui_controller
        self.config(bg=utils.colours["background"])
        self.setup()

    def setup(self):
        title = tk.Label(
            self,
            text="GAME OVER",
            font=('Arial', 48, 'bold'),
            fg=utils.colours["foreground"],
            bg=utils.colours["background"]
        )
        title.pack(padx=10, pady=50)

        quit_button = tk.Button(
            self,
            text="QUIT",
            font=('Arial', 16, 'bold'),
            command=self.gui_controller.on_closing
        )
        quit_button.pack(padx=20, pady=20)
