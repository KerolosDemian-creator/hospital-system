from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk




class Person:
    def __init__(self, name, id):
        self.name = name
        self.id = id


class Doctor(Person):
    def __init__(self, name, id, experience):
        super().__init__(name, id)
        self.__experience = experience

    def info(self):
        return f"Doctor: {self.name}\nID: {self.id}\nExperience: {self.__experience} years"


class Nurse(Person):
    def info(self):
        return f"Nurse: {self.name}\nID: {self.id}"


class Patient(Person):
    def __init__(self, name, id, diseases):
        super().__init__(name, id)
        self.diseases = diseases  

    def info(self):
        diseases_str = ", ".join(self.diseases) if self.diseases else "None"
        return f"Patient: {self.name}\nID: {self.id}\nDiseases: {diseases_str}"



doctors  = []
nurses   = []
patients = []




def make_screen(parent, bg_image, title, fields, on_submit):
    win = Toplevel(parent)
    win.geometry("1024x720+400+150")
    win.title(title)
    win.resizable(False, False)

    photo = ImageTk.PhotoImage(bg_image)
    lbl_bg = Label(win, image=photo, bd=0)
    lbl_bg.place(x=0, y=0)
    lbl_bg.image = photo

    entries = {}
    field_x = 352
    field_w = 320
    start_y = 280

    for label_text, var_name in fields:
        ent = Entry(win, font=('Arial', 13), bg='white',
                    relief='flat', bd=0, fg='#999999')
        ent.place(x=field_x, y=start_y, width=field_w, height=40)
        ent.insert(0, label_text)

        def on_focus_in(e, entry=ent, placeholder=label_text):
            if entry.get() == placeholder:
                entry.delete(0, END)
                entry.config(fg='#2c2c2c')

        def on_focus_out(e, entry=ent, placeholder=label_text):
            if entry.get().strip() == '':
                entry.insert(0, placeholder)
                entry.config(fg='#999999')

        ent.bind("<FocusIn>", on_focus_in)
        ent.bind("<FocusOut>", on_focus_out)

        Canvas(win, height=2, bg='#3B5360',
               highlightthickness=0).place(x=field_x, y=start_y + 42, width=field_w)

        entries[var_name] = ent
        start_y += 80

    def collect_and_submit():
        values = {}
        for k, e in entries.items():
            val = e.get().strip()
            placeholder = next(p for p, v in fields if v == k)
            values[k] = '' if val == placeholder else val

        if any(v == '' for v in values.values()):
            messagebox.showwarning("Missing Data", "Please fill all fields.", parent=win)
            return
        on_submit(values, win)

    Button(
        win, text='Submit',
        bg='#637E8F', fg='white',
        font=('Arial', 14), activebackground='#8CACC0',
        relief='flat', bd=0, cursor='hand2',
        command=collect_and_submit
    ).place(x=field_x, y=start_y + 10, width=field_w, height=42)



class App(Tk):
    def __init__(self):
        super().__init__()
        self.geometry("1024x720+400+150")
        self.title("Hospital System")
        self.resizable(False, False)

        raw = Image.open("C:/Users/HP/Documents/instant Ai/hospital System/hospital_system_img.png")
        raw = raw.resize((1024, 720))
        self.bg_image = raw
        self.bg_photo = ImageTk.PhotoImage(raw)

        lbl_back = Label(self, image=self.bg_photo, bd=0)
        lbl_back.place(x=0, y=0)

        btn_cfg = dict(
            bg='#637E8F', fg='white',
            font=('Arial', 14),
            activebackground='#8CACC0',
            relief='flat', bd=0
        )

        Button(self, text='Doctor',  command=self.open_doctor_screen,  **btn_cfg).place(x=352, y=340, width=320, height=42)
        Button(self, text='Nurse',   command=self.open_nurse_screen,   **btn_cfg).place(x=352, y=400, width=320, height=42)
        Button(self, text='Patient', command=self.open_patient_screen, **btn_cfg).place(x=352, y=460, width=320, height=42)

        Button(self, text='Show All Records', command=self.show_all,
               bg='#3B5360', fg='white', font=('Arial', 12),
               activebackground='#637E8F', relief='flat', bd=0, cursor='hand2'
               ).place(x=352, y=530, width=320, height=36)

    def open_doctor_screen(self):
        def on_submit(vals, win):
            if not vals['experience'].isdigit():
                messagebox.showerror("Invalid Input", "Experience must be a number.", parent=win)
                return
            d = Doctor(vals['name'], vals['id'], int(vals['experience']))
            doctors.append(d)
            messagebox.showinfo("Doctor Added ✓",
                                d.info() + f"\n\nTotal Doctors: {len(doctors)}",
                                parent=win)
            win.destroy()

        make_screen(self, self.bg_image, "Doctor Screen",
                    [("Doctor Name", "name"),
                     ("Doctor ID", "id"),
                     ("Experience (years)", "experience")],
                    on_submit)

    def open_nurse_screen(self):
        def on_submit(vals, win):
            n = Nurse(vals['name'], vals['id'])
            nurses.append(n)
            messagebox.showinfo("Nurse Added ✓",
                                n.info() + f"\n\nTotal Nurses: {len(nurses)}",
                                parent=win)
            win.destroy()

        make_screen(self, self.bg_image, "Nurse Screen",
                    [("Nurse Name", "name"),
                     ("Nurse ID", "id")],
                    on_submit)

    def open_patient_screen(self):
        def on_submit(vals, win):
            raw_diseases = vals['diseases']
            disease_list = [d.strip() for d in raw_diseases.split(',') if d.strip()]

            p = Patient(vals['name'], vals['id'], disease_list)
            patients.append(p)
            messagebox.showinfo("Patient Added ✓",
                                p.info() + f"\n\nTotal Patients: {len(patients)}",
                                parent=win)
            win.destroy()

        make_screen(self, self.bg_image, "Patient Screen",
                    [("Patient Name", "name"),
                     ("Patient ID", "id"),
                     ("Diseases (comma separated)", "diseases")],
                    on_submit)

    def show_all(self):
        win = Toplevel(self)
        win.geometry("500x600+500+150")
        win.title("All Records")
        win.resizable(False, False)
        win.config(bg='#1e2f38')

        Label(win, text="All Records", font=('Arial', 18, 'bold'),
              bg='#3B5360', fg='white').pack(fill=X, pady=(0, 10))

        text = Text(win, font=('Arial', 11), bg='#EAF2F8',
                    relief='flat', bd=0, padx=10, pady=10)
        text.pack(fill=BOTH, expand=True, padx=15, pady=(0, 15))

       
        text.insert(END, f"👨‍⚕️ DOCTORS ({len(doctors)})\n")
        text.insert(END, "─" * 40 + "\n")
        if doctors:
            for d in doctors:
                text.insert(END, d.info() + "\n\n")
        else:
            text.insert(END, "No doctors added yet.\n\n")

        
        text.insert(END, f"👩‍⚕️ NURSES ({len(nurses)})\n")
        text.insert(END, "─" * 40 + "\n")
        if nurses:
            for n in nurses:
                text.insert(END, n.info() + "\n\n")
        else:
            text.insert(END, "No nurses added yet.\n\n")

       
        text.insert(END, f"🏥 PATIENTS ({len(patients)})\n")
        text.insert(END, "─" * 40 + "\n")
        if patients:
            for p in patients:
                text.insert(END, p.info() + "\n\n")
        else:
            text.insert(END, "No patients added yet.\n\n")

        text.config(state=DISABLED)



if __name__ == "__main__":
    app = App()
    app.mainloop()