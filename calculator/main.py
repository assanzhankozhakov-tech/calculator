import customtkinter as ctk
import math
from fractions import Fraction

ctk.set_appearance_mode("dark")

class GeminiGlassMathFull(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Gemini Glass Pro - Fullscreen Support")
        self.geometry("500x850")
        
        # Разрешаем изменять размер окна
        self.resizable(True, True)
        self.configure(fg_color="#050505")

        # Настройка весов главного окна для растяжения
        self.grid_rowconfigure(1, weight=1) # Сетка с кнопками будет расти
        self.grid_columnconfigure(0, weight=1)

        # --- ВЕРХНЯЯ ПАНЕЛЬ (СТЕКЛО) ---
        self.display_frame = ctk.CTkFrame(self, fg_color="#121212", corner_radius=0, border_width=1, border_color="#1f1f1f")
        self.display_frame.grid(row=0, column=0, sticky="nsew")

        self.entry = ctk.CTkEntry(
            self.display_frame, height=100, font=("Consolas", 42, "bold"),
            fg_color="transparent", border_width=0,
            text_color="#00fbff", justify="right"
        )
        self.entry.pack(fill="x", padx=20, pady=(20, 0))

        self.solution_box = ctk.CTkTextbox(
            self.display_frame, height=200, font=("Consolas", 22),
            fg_color="#181818", text_color="#00fbff",
            border_width=1, border_color="#222", corner_radius=15
        )
        self.solution_box.pack(fill="both", expand=True, padx=20, pady=20)
        self.solution_box.insert("0.0", " SYSTEM ACTIVE...")

        # --- КЛАВИАТУРА (РАСТЯГИВАЕМАЯ) ---
        self.grid_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.grid_frame.grid(row=1, column=0, sticky="nsew", padx=10, pady=10)

        # Настройка динамической сетки 4x9
        for i in range(4): self.grid_frame.columnconfigure(i, weight=1)
        for i in range(9): self.grid_frame.rowconfigure(i, weight=1)

        self.create_buttons()

    def create_buttons(self):
        ops = [
            ("sin", "#111", "#0ff"), ("cos", "#111", "#0ff"), ("tan", "#111", "#0ff"), ("π", "#111", "#0ff"),
            ("asin", "#111", "#0ff"), ("acos", "#111", "#0ff"), ("atan", "#111", "#0ff"), ("e", "#111", "#0ff"),
            ("log", "#111", "#0ff"), ("ln", "#111", "#0ff"), ("abs", "#111", "#0ff"), ("n!", "#111", "#0ff"),
            ("(", "#222", "#fff"), (")", "#222", "#fff"), ("C", "#311", "#f44"), ("DEL", "#311", "#f44"),
            ("√", "#222", "#0ff"), ("^", "#222", "#0ff"), ("a/b", "#222", "#0ff"), ("/", "#222", "#0ff"),
            ("7", "#1a1a1a", "#eee"), ("8", "#1a1a1a", "#eee"), ("9", "#1a1a1a", "#eee"), ("*", "#222", "#0ff"),
            ("4", "#1a1a1a", "#eee"), ("5", "#1a1a1a", "#eee"), ("6", "#1a1a1a", "#eee"), ("-", "#222", "#0ff"),
            ("1", "#1a1a1a", "#eee"), ("2", "#1a1a1a", "#eee"), ("3", "#1a1a1a", "#eee"), ("+", "#222", "#0ff"),
            ("0", "#1a1a1a", "#eee"), (".", "#1a1a1a", "#eee"), ("exp", "#222", "#0ff"), ("=", "#00fbff", "#000")
        ]

        r, c = 0, 0
        for (txt, bg, clr) in ops:
            b_color = bg.replace("#0ff", "#00fbff").replace("#f44", "#ff4444")
            t_color = clr.replace("#0ff", "#00fbff").replace("#f44", "#ff4444")
            
            btn = ctk.CTkButton(
                self.grid_frame, text=txt, font=("Arial", 18, "bold"),
                fg_color=b_color, text_color=t_color,
                hover_color="#333", corner_radius=10,
                border_width=1, border_color="#222",
                command=lambda x=txt: self.press(x)
            )
            # Ключевой момент: sticky="nsew" позволяет кнопке расширяться
            btn.grid(row=r, column=c, padx=4, pady=4, sticky="nsew")
            
            c += 1
            if c > 3: 
                c = 0
                r += 1

    def format_column(self, a_str, b_str, res, op):
        res_str = str(res).replace('.0', '')
        width = max(len(a_str), len(b_str), len(res_str)) + 2
        return f"\n{a_str.rjust(width)}\n{op}{b_str.rjust(width-1)}\n{'-'*width}\n{res_str.rjust(width)}"

    def press(self, k):
        v = self.entry.get()
        try:
            if k == "C":
                self.entry.delete(0, 'end')
                self.solution_box.delete("0.0", "end")
            elif k == "DEL":
                self.entry.delete(len(v)-1)
            elif k == "=":
                sol = ""
                for op in ['+', '-', '*', '/']:
                    if op in v and v.count(op) == 1:
                        p = v.split(op)
                        try:
                            a, b = float(p[0]), float(p[1])
                            if op != '/': sol = self.format_column(p[0], p[1], eval(f"{a}{op}{b}"), op)
                        except: pass

                ex = v.replace('^', '**').replace('√', 'math.sqrt').replace('π', 'math.pi').replace('e', 'math.e')
                ex = ex.replace('sin', 'math.sin').replace('cos', 'math.cos').replace('tan', 'math.tan')
                ex = ex.replace('log', 'math.log10').replace('ln', 'math.log').replace('factorial', 'math.factorial')
                ex = ex.replace('asin', 'math.asin').replace('acos', 'math.acos').replace('atan', 'math.atan').replace('abs', 'math.fabs')
                
                res = Fraction(v) if '/' in v and 'math' not in ex and v.count('/')==1 else eval(ex)
                self.solution_box.delete("0.0", "end")
                self.solution_box.insert("0.0", sol if sol else " [ ВЫЧИСЛЕНО ]")
                self.entry.delete(0, 'end')
                self.entry.insert(0, str(res))
            elif k in ["sin", "cos", "tan", "log", "ln", "asin", "acos", "atan", "abs", "√", "n!"]:
                self.entry.insert('end', (k+"(" if k != "n!" else "factorial("))
            else:
                self.entry.insert('end', k)
        except:
            self.entry.delete(0, 'end')
            self.entry.insert(0, "Error")

if __name__ == "__main__":
    app = GeminiGlassMathFull()
    app.mainloop()