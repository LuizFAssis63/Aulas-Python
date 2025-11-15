from kivy.lang import Builder
from kivy.uix.boxlayout import BoxLayout
from kivymd.app import MDApp
from kivy.metrics import dp

KV = '''
<CalculatorApp>:
    orientation: 'vertical'
    MDTextField:
        id: input_field
        hint_text: "Insira a expressão"
        helper_text_mode: "on_focus"
        readonly: True
        font_size: 32
        halign: "left"
        size_hint_y: None
        height: dp(80)
    GridLayout:
        cols: 4
        spacing: dp(10)
        MDRaisedButton:
            text: "C"
            on_press: app.clear_input()
        MDRaisedButton:
            text: "⌫"
            on_press: app.backspace()
        MDRaisedButton:
            text: "%"
            on_press: app.on_operator_press("%")
        MDRaisedButton:
            text: "/"
            on_press: app.on_operator_press("/")
        MDRaisedButton:
            text: "7"
            on_press: app.on_number_press("7")
        MDRaisedButton:
            text: "8"
            on_press: app.on_number_press("8")
        MDRaisedButton:
            text: "9"
            on_press: app.on_number_press("9")
        MDRaisedButton:
            text: "*"
            on_press: app.on_operator_press("*")
        MDRaisedButton:
            text: "4"
            on_press: app.on_number_press("4")
        MDRaisedButton:
            text: "5"
            on_press: app.on_number_press("5")
        MDRaisedButton:
            text: "6"
            on_press: app.on_number_press("6")
        MDRaisedButton:
            text: "-"
            on_press: app.on_operator_press("-")
        MDRaisedButton:
            text: "1"
            on_press: app.on_number_press("1")
        MDRaisedButton:
            text: "2"
            on_press: app.on_number_press("2")
        MDRaisedButton:
            text: "3"
            on_press: app.on_number_press("3")
        MDRaisedButton:
            text: "+"
            on_press: app.on_operator_press("+")
        MDRaisedButton:
            text: ""
            on_press: app.on_number_press("")    
        MDRaisedButton:
            text: "0"
            on_press: app.on_number_press("0")
        MDRaisedButton:
            text: ", "
            on_press: app.on_comma_press()
        MDRaisedButton:
            text: "="
            on_press: app.calculate_result()
'''

class CalculatorApp(BoxLayout):
    def on_number_press(self, number):
        self.ids.input_field.text += number

    def on_operator_press(self, operator):
        text = self.ids.input_field.text
        if text and text[-1] not in "+-*/%,":
            self.ids.input_field.text += f" {operator} "

    def on_comma_press(self):
        text = self.ids.input_field.text
        # Só permite uma vírgula por número
        partes = text.split()
        if partes:
            ultimo = partes[-1]
            if "," not in ultimo:
                self.ids.input_field.text += ","

    def clear_input(self):
        self.ids.input_field.text = ""

    def backspace(self):
        text = self.ids.input_field.text
        if text:
            self.ids.input_field.text = text[:-1]

    def calculate_result(self):
        expr = self.ids.input_field.text.replace(",", ".")
        try:
            # Trata porcentagem: ex: 50 % 10 => 50 * 10 / 100
            tokens = expr.split()
            while "%" in tokens:
                idx = tokens.index("%")
                if idx > 0 and idx < len(tokens) - 1:
                    try:
                        base = float(tokens[idx - 1])
                        perc = float(tokens[idx + 1])
                        value = base * perc / 100
                        tokens = tokens[:idx - 1] + [str(value)] + tokens[idx + 2:]
                    except Exception:
                        self.ids.input_field.text = ""
                        return
                else:
                    self.ids.input_field.text = ""
                    return
            expr = " ".join(tokens)
            # Só permite números e operadores básicos
            if not all(c in "0123456789.+-*/ " for c in expr):
                self.ids.input_field.text = ""
                return
            result = eval(expr)
            self.ids.input_field.text = str(result).replace(".", ",")
        except Exception:
            self.ids.input_field.text = ""

class CalculatorMDApp(MDApp):
    def build(self):
        return CalculatorApp()

    def on_number_press(self, number):
        self.root.on_number_press(number)

    def on_operator_press(self, operator):
        self.root.on_operator_press(operator)

    def on_comma_press(self):
        self.root.on_comma_press()

    def clear_input(self):
        self.root.clear_input()

    def backspace(self):
        self.root.backspace()

    def calculate_result(self):
        self.root.calculate_result()

if __name__ == "__main__":
    Builder.load_string(KV)
    CalculatorMDApp().run()