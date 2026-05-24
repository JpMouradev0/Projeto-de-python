import customtkinter as ctk


ctk.set_appearance_mode("dark") 
ctk.set_default_color_theme("dark-blue")  

class App(ctk.CTk):
    def __init__(self):
        super().__init__()

        # janela principal
        self.title("Demonstração CustomTkinter")
        self.geometry(f"{400}x{650}")

        # Label
        self.label = ctk.CTkLabel(self, text="Interaja com os elementos abaixo", font=ctk.CTkFont(size=18, weight="bold"))
        self.label.pack(pady=(20, 15))

        # Button
        self.button = ctk.CTkButton(self, text="Clique Aqui", command=self.button_click)
        self.button.pack(pady=10)

        # Checkbox
        self.checkbox = ctk.CTkCheckBox(self, text="Ativar opção", command=self.checkbox_event)
        self.checkbox.pack(pady=10)

        # Radio Button
        self.radio_var = ctk.IntVar(value=0)
        self.radio_button_1 = ctk.CTkRadioButton(self, text="Opção 1 (Radio)", variable=self.radio_var, value=1, command=self.radio_event)
        self.radio_button_1.pack(pady=5)
        self.radio_button_2 = ctk.CTkRadioButton(self, text="Opção 2 (Radio)", variable=self.radio_var, value=2, command=self.radio_event)
        self.radio_button_2.pack(pady=5)

        # Switch
        self.switch = ctk.CTkSwitch(self, text="Ligar / Desligar", command=self.switch_event)
        self.switch.pack(pady=10)

        # Combobox
        self.combobox = ctk.CTkComboBox(self, values=["Item A", "Item B", "Item C"], command=self.combobox_event)
        self.combobox.pack(pady=10)
        self.combobox.set("Escolha um Item")

        # Slider
        self.slider_label = ctk.CTkLabel(self, text="Ajuste o nível:")
        self.slider_label.pack(pady=(15, 0))
        self.slider = ctk.CTkSlider(self, from_=0, to=100, command=self.slider_event)
        self.slider.pack(pady=5)
        self.slider.set(50)

        # Progressbar
        self.progressbar = ctk.CTkProgressBar(self)
        self.progressbar.pack(pady=(10, 20))
        self.progressbar.set(0.5)

    def button_click(self):
        self.label.configure(text="Botão clicado!")

    def checkbox_event(self):
        state = self.checkbox.get()
        estado_texto = "Ativado" if state == 1 else "Desativado"
        self.label.configure(text=f"Checkbox: {estado_texto}")

    def radio_event(self):
        value = self.radio_var.get()
        self.label.configure(text=f"Radio Button selecionado: {value}")

    def switch_event(self):
        state = self.switch.get()
        estado_texto = "Ligado" if state == 1 else "Desligado"
        self.label.configure(text=f"Switch: {estado_texto}")

    def combobox_event(self, choice):
        self.label.configure(text=f"Combobox: {choice}")

    def slider_event(self, value):
        self.label.configure(text=f"Slider: {value:.0f}%")
        self.progressbar.set(value / 100)

if __name__ == "__main__":
    app = App()
    app.mainloop()
