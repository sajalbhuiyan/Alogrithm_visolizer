import tkinter as tk
import subprocess
import sys
import os

class RuleBasedSystem:
    def __init__(self):
        self.rules = []
        self.facts = {}

    def add_rule(self, condition, action):
        self.rules.append((condition, action))

    def add_fact(self, fact, value):
        self.facts[fact] = value

    def evaluate(self):
        for condition, action in self.rules:
            if condition(self.facts):
                return action()
        return "No specific action recommended."


# Rules
def rule_rainy(facts):
    return facts.get("rain", False)

def rule_cold_and_cloudy(facts):
    return facts.get("temperature", 0) < 20 and facts.get("cloudy", False)

def rule_sunny(facts):
    return facts.get("temperature", 0) > 25 and not facts.get("rain", False)

# Actions
def action_carry_umbrella():
    return "Carry an umbrella ☔"

def action_no_umbrella():
    return "No umbrella needed ☀️"


# GUI App
class UmbrellaDecisionApp:
    def __init__(self, master):
        self.master = master
        self.master.title("Rule-Based System: Umbrella Decision")
        self.master.geometry("500x400")
        self.master.configure(bg="#f0f0f0")

        self.setup_rule_system()
        self.create_widgets()

    def setup_rule_system(self):
        self.system = RuleBasedSystem()
        self.system.add_rule(rule_rainy, action_carry_umbrella)
        self.system.add_rule(rule_cold_and_cloudy, action_carry_umbrella)
        self.system.add_rule(rule_sunny, action_no_umbrella)

    def create_widgets(self):
        tk.Label(self.master, text="Enter Weather Conditions", font=("Helvetica", 14, "bold"), bg="#f0f0f0").pack(pady=10)

        tk.Label(self.master, text="Is it raining? (yes/no):", bg="#f0f0f0").pack()
        self.rain_entry = tk.Entry(self.master)
        self.rain_entry.pack()

        tk.Label(self.master, text="Temperature (°C):", bg="#f0f0f0").pack()
        self.temp_entry = tk.Entry(self.master)
        self.temp_entry.pack()

        tk.Label(self.master, text="Is it cloudy? (yes/no):", bg="#f0f0f0").pack()
        self.cloud_entry = tk.Entry(self.master)
        self.cloud_entry.pack()

        self.result_label = tk.Label(self.master, text="", font=("Helvetica", 12), bg="#f0f0f0", fg="blue")
        self.result_label.pack(pady=15)

        tk.Button(self.master, text="Get Decision", bg="#007acc", fg="white",
                  font=("Helvetica", 10, "bold"), command=self.evaluate_input).pack(pady=10)

        tk.Button(self.master, text="Back to Main Menu", bg="gray", fg="white",
                  font=("Helvetica", 10), command=self.back_to_main).pack(pady=5)

    def evaluate_input(self):
        rain = self.rain_entry.get().strip().lower() == "yes"
        cloudy = self.cloud_entry.get().strip().lower() == "yes"
        try:
            temperature = float(self.temp_entry.get().strip())
        except ValueError:
            self.result_label.config(text="Invalid temperature! Enter a number.")
            return

        self.system.facts = {
            "rain": rain,
            "cloudy": cloudy,
            "temperature": temperature
        }

        result = self.system.evaluate()
        self.result_label.config(text=result)

    def back_to_main(self):
        self.master.destroy()
        subprocess.Popen([sys.executable, "main.py"])


# Run from main.py
def run_rule_based_gui():
    root = tk.Tk()
    app = UmbrellaDecisionApp(root)
    root.mainloop()

# Direct execution
if __name__ == "__main__":
    run_rule_based_gui()
