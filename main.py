# ماشین حساب اندرویدی - Kivy (قابل تبدیل به APK)
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.core.window import Window
from kivy.metrics import dp

Window.clearcolor = (0.08, 0.08, 0.08, 1)

# رنگ دکمه‌ها
COLOR_NUMBER = (0.23, 0.23, 0.23, 1)      # اعداد - خاکستری تیره
COLOR_OPERATOR = (0.95, 0.61, 0.07, 1)    # عملگرها - نارنجی
COLOR_CLEAR = (0.91, 0.30, 0.24, 1)       # پاک کردن - قرمز
COLOR_EQUALS = (0.15, 0.68, 0.38, 1)      # مساوی - سبز
COLOR_FUNCTION = (0.50, 0.55, 0.57, 1)    # توابع - خاکستری روشن


class Calculator(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.orientation = 'vertical'
        self.padding = dp(10)
        self.spacing = dp(10)

        self.current = ""       # عدد فعلی
        self.previous = ""      # عدد قبلی
        self.operator = None    # عملگر انتخاب‌شده
        self.new_input = True   # شروع ورودی جدید؟

        # ---------- صفحه نمایش ----------
        self.display = TextInput(
            text="0",
            readonly=True,
            multiline=False,
            font_size=dp(48),
            halign='right',
            valign='middle',
            background_color=(0.18, 0.18, 0.18, 1),
            foreground_color=(1, 1, 1, 1),
            size_hint_y=None,
            height=dp(90),
        )
        self.add_widget(self.display)

        # ---------- دکمه‌ها ----------
        grid = GridLayout(cols=4, spacing=dp(8))
        buttons = [
            ("C",  "clear",     COLOR_CLEAR),
            ("⌫",  "backspace", COLOR_CLEAR),
            ("%",  "percent",   COLOR_FUNCTION),
            ("÷",  "operator",  COLOR_OPERATOR),
            ("7",  "digit",     COLOR_NUMBER),
            ("8",  "digit",     COLOR_NUMBER),
            ("9",  "digit",     COLOR_NUMBER),
            ("×",  "operator",  COLOR_OPERATOR),
            ("4",  "digit",     COLOR_NUMBER),
            ("5",  "digit",     COLOR_NUMBER),
            ("6",  "digit",     COLOR_NUMBER),
            ("−",  "operator",  COLOR_OPERATOR),
            ("1",  "digit",     COLOR_NUMBER),
            ("2",  "digit",     COLOR_NUMBER),
            ("3",  "digit",     COLOR_NUMBER),
            ("+",  "operator",  COLOR_OPERATOR),
            ("±",  "negate",    COLOR_NUMBER),
            ("0",  "digit",     COLOR_NUMBER),
            (".",  "decimal",   COLOR_NUMBER),
            ("=",  "equals",    COLOR_EQUALS),
        ]
        for text, kind, color in buttons:
            btn = Button(
                text=text,
                font_size=dp(28),
                background_color=color,
                background_normal='',
                color=(1, 1, 1, 1),
            )
            btn.bind(on_press=lambda b, t=text, k=kind: self.on_press(k, t))
            grid.add_widget(btn)
        self.add_widget(grid)

    # ---------- مدیریت کلیک ----------
    def on_press(self, kind, text):
        if kind == "digit":
            self.press_digit(text)
        elif kind == "decimal":
            self.press_decimal()
        elif kind == "operator":
            self.press_operator(text)
        elif kind == "equals":
            self.press_equals()
        elif kind == "clear":
            self.press_clear()
        elif kind == "backspace":
            self.press_backspace()
        elif kind == "percent":
            self.press_percent()
        elif kind == "negate":
            self.press_negate()

    # ---------- توابع محاسباتی ----------
    def press_digit(self, d):
        if self.new_input:
            self.current = d
            self.new_input = False
        else:
            self.current += d
        self.update_display()

    def press_decimal(self):
        if self.new_input:
            self.current = "0."
            self.new_input = False
        elif "." not in self.current:
            self.current += "."
        self.update_display()

    def press_operator(self, op):
        if self.operator and not self.new_input:
            self.press_equals()
        self.previous = self.current
        self.operator = op
        self.new_input = True

    def press_equals(self):
        if self.operator is None or self.previous == "":
            return
        try:
            a = float(self.previous)
            b = float(self.current)
            if self.operator == "+":
                result = a + b
            elif self.operator == "−":
                result = a - b
            elif self.operator == "×":
                result = a * b
            elif self.operator == "÷":
                if b == 0:
                    raise ZeroDivisionError
                result = a / b
            self.current = self.format_result(result)
            self.operator = None
            self.previous = ""
            self.new_input = True
            self.update_display()
        except ZeroDivisionError:
            self.display.text = "خطا!"
            self.press_clear()

    def press_clear(self):
        self.current = ""
        self.previous = ""
        self.operator = None
        self.new_input = True
        self.update_display()

    def press_backspace(self):
        self.current = self.current[:-1]
        self.update_display()

    def press_percent(self):
        if self.current:
            self.current = self.format_result(float(self.current) / 100)
            self.update_display()

    def press_negate(self):
        if self.current:
            self.current = self.format_result(-float(self.current))
            self.update_display()

    # ---------- ابزارها ----------
    def format_result(self, value):
        if value == int(value):
            return str(int(value))
        return str(round(value, 10))

    def update_display(self):
        self.display.text = self.current if self.current else "0"


class CalculatorApp(App):
    def build(self):
        return Calculator()


if __name__ == "__main__":
    CalculatorApp().run()
