"""ControlBot: a desktop Tkinter project for practising callbacks."""

import tkinter as tk
from tkinter import messagebox


class ControlBot:
    MIN_TEMP = 16
    MAX_TEMP = 30
    DEFAULT_TEMP = 22
    POWER = {"light": 60, "security": 10, "fan": 45}

    def __init__(self, root):
        self.root = root
        root.title("ControlBot Smart Home")
        root.geometry("540x430")
        root.minsize(460, 405)
        root.configure(bg="#f8fafc")
        root.protocol("WM_DELETE_WINDOW", self.exit_system)
        root.columnconfigure(0, weight=1)

        self.online = False
        self.devices = dict.fromkeys(self.POWER, False)
        self.temperature = tk.IntVar(root, self.DEFAULT_TEMP)
        self.status = tk.StringVar(root, "System offline")
        self.temperature_text = tk.StringVar(root)
        self.power_text = tk.StringVar(root)

        tk.Label(root, text="ControlBot Smart Home", font=("TkDefaultFont", 20, "bold"),
                 bg="#f8fafc", fg="#1e293b").grid(row=0, column=0, pady=(18, 6))
        tk.Label(root, textvariable=self.status, bg="#f8fafc").grid(row=1, column=0)
        self.activate_button = tk.Button(root, text="Activate System", command=self.activate_system)
        self.activate_button.grid(row=2, column=0, pady=10)

        panel = tk.Frame(root, bg="#f8fafc")
        panel.grid(row=3, column=0, sticky="ew", padx=20)
        panel.columnconfigure((0, 1), weight=1)
        self.light_button = tk.Button(panel, command=self.toggle_light)
        self.light_button.grid(row=0, column=0, padx=6, pady=6, sticky="ew")
        self.security_button = tk.Button(panel, command=self.toggle_security)
        self.security_button.grid(row=0, column=1, padx=6, pady=6, sticky="ew")
        self.fan_button = tk.Button(panel, command=self.toggle_fan)
        self.fan_button.grid(row=1, column=0, padx=6, pady=6, sticky="ew")

        thermostat = tk.Frame(panel, bg="#f8fafc")
        thermostat.grid(row=1, column=1, padx=6, pady=6)
        self.lower_button = tk.Button(thermostat, text="−", command=lambda: self.adjust_temperature(-1))
        self.lower_button.grid(row=0, column=0)
        tk.Label(thermostat, textvariable=self.temperature_text, width=8,
                 bg="#f8fafc").grid(row=0, column=1)
        self.raise_button = tk.Button(thermostat, text="+", command=lambda: self.adjust_temperature(1))
        self.raise_button.grid(row=0, column=2)

        tk.Label(root, textvariable=self.power_text, bg="#f8fafc",
                 font=("TkDefaultFont", 13, "bold")).grid(row=4, column=0, pady=10)
        actions = tk.Frame(root, bg="#f8fafc")
        actions.grid(row=5, column=0, pady=5)
        tk.Button(actions, text="Reset System", command=self.reset_system).grid(row=0, column=0, padx=6)
        tk.Button(actions, text="Exit", command=self.exit_system).grid(row=0, column=1, padx=6)
        self.refresh()

    def activate_system(self):
        self.online = True
        self.refresh()

    def toggle_light(self):
        self.toggle_device("light")

    def toggle_security(self):
        if self.devices["security"] and not messagebox.askyesno(
            "Security", "Unlock the simulated door?", parent=self.root
        ):
            return
        self.toggle_device("security")

    def toggle_fan(self):
        self.toggle_device("fan")

    def toggle_device(self, name):
        if self.online:
            self.devices[name] = not self.devices[name]
            self.refresh()

    def adjust_temperature(self, change):
        if self.online:
            new_value = self.temperature.get() + change
            self.temperature.set(max(self.MIN_TEMP, min(self.MAX_TEMP, new_value)))
            self.refresh()

    def update_energy_usage(self):
        watts = sum(self.POWER[name] for name, active in self.devices.items() if active)
        self.power_text.set(f"Simulated power: {watts} W")

    def refresh(self):
        self.status.set("System online" if self.online else "System offline")
        self.activate_button.configure(state=tk.DISABLED if self.online else tk.NORMAL)
        state = tk.NORMAL if self.online else tk.DISABLED
        for name, label, button in (
            ("light", "Lights", self.light_button),
            ("security", "Security", self.security_button),
            ("fan", "Fan", self.fan_button),
        ):
            active = self.devices[name]
            button.configure(text=f"{label}: {'ON' if active else 'OFF'}",
                             bg="#bbf7d0" if active else "#e2e8f0", state=state)

        temperature = self.temperature.get()
        self.temperature_text.set(f"{temperature} °C")
        self.lower_button.configure(state=state if temperature > self.MIN_TEMP else tk.DISABLED)
        self.raise_button.configure(state=state if temperature < self.MAX_TEMP else tk.DISABLED)
        self.update_energy_usage()

    def reset_system(self):
        self.online = False
        self.devices = dict.fromkeys(self.POWER, False)
        self.temperature.set(self.DEFAULT_TEMP)
        self.refresh()

    def exit_system(self):
        if messagebox.askyesno("Exit ControlBot", "Close the control panel?", parent=self.root):
            self.root.destroy()


if __name__ == "__main__":
    window = tk.Tk()
    app = ControlBot(window)
    window.mainloop()
