import tkinter as tk


def show_survey():
    start_frame.pack_forget()
    survey_frame.pack(pady=20, fill="both", expand=True)


def submit_survey():
    if python_like.get() == 1:
        answer_text = "Me too!"
    else:
        answer_text = "Disappointing."

    print(f"User's survey response: {answer_text}")

    survey_label.config(text="answer_text")
    submit_button.config(state="disabled")


window = tk.Tk()
window.title("Survey")
window.geometry("750x450")
window.config(bg="light blue")

start_frame = tk.Frame(window, bg="light blue")
start_frame.pack(pady=50)

welcome_label = tk.Label(start_frame, text="Click 'Start' to begin the survey.",
                         bg="light blue", font=("Arial", 16))
welcome_label.pack()

start_button = tk.Button(start_frame, text="Start", command=show_survey,
                         font=("Arial", 12))
start_button.pack(pady=10)

survey_frame = tk.Frame(window, bg="light blue")

python_like = tk.IntVar()

survey_label = tk.Label(survey_frame, text="This is a quick survey.",
                        bg="light blue", font=("Arial", 16))
survey_label.pack(pady=10)

checkbox = tk.Checkbutton(survey_frame, text="Do you like Python?",

                          variable=python_like, onvalue=1, offvalue=0,
                          bg="light blue", font=("Arial", 12))
checkbox.pack(pady=10)

submit_button = tk.Button(survey_frame, text="Submit", command=submit_survey,
                          font=("Arial", 12))
submit_button.pack(pady=10)

window.mainloop()
