
import tkinter as tk
from tkinter import ttk, messagebox
import sympy
from sympy.parsing.latex import parse_latex
import numpy as np
import matplotlib
matplotlib.use('TkAgg')
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure
import numpy as np

class VisualCalculus:
    def __init__(self, root):
        self.root = root
        self.root.title("VisualCalculus")
        self.root.configure(bg='white')
        self.root.geometry("1200x800")
        
        self.x = sympy.symbols('x')
        
        style = ttk.Style()
        style.theme_use('default')
        style.configure('TNotebook', background='white', borderwidth=0)
        style.configure('TNotebook.Tab', background='white', foreground='black', 
                       padding=[10, 5], font=('Consolas', 12))
        style.map('TNotebook.Tab', background=[('selected', '#cccccc')])
        
        self.notebook = ttk.Notebook(root)
        self.notebook.pack(fill='both', expand=True, padx=5, pady=5)
        
        self.tab1 = tk.Frame(self.notebook, bg='white')
        self.tab2 = tk.Frame(self.notebook, bg='white')
        
        self.notebook.add(self.tab1, text='Function Analyzer')
        self.notebook.add(self.tab2, text='Area Between Curves')
        
        self.setup_function_analyzer()
        self.setup_area_between_curves()
    
    def setup_function_analyzer(self):
        input_frame = tk.Frame(self.tab1, bg='white')
        input_frame.pack(side='top', fill='x', padx=10, pady=10)
        
        tk.Label(input_frame, text="f(x) (LaTeX):", bg='white', fg='black', 
                font=('Consolas', 12)).grid(row=0, column=0, sticky='w', padx=5, pady=5)
        self.func_entry = tk.Entry(input_frame, bg='white', fg='black', 
                                   insertbackground='black', font=('Consolas', 12), width=30)
        self.func_entry.grid(row=0, column=1, padx=5, pady=5)
        
        tk.Label(input_frame, text="x-min:", bg='white', fg='black', 
                font=('Consolas', 12)).grid(row=1, column=0, sticky='w', padx=5, pady=5)
        self.xmin_entry = tk.Entry(input_frame, bg='white', fg='black', 
                                   insertbackground='black', font=('Consolas', 12), width=10)
        self.xmin_entry.grid(row=1, column=1, sticky='w', padx=5, pady=5)
        self.xmin_entry.insert(0, "-10")
        
        tk.Label(input_frame, text="x-max:", bg='white', fg='black', 
                font=('Consolas', 12)).grid(row=2, column=0, sticky='w', padx=5, pady=5)
        self.xmax_entry = tk.Entry(input_frame, bg='white', fg='black', 
                                   insertbackground='black', font=('Consolas', 12), width=10)
        self.xmax_entry.grid(row=2, column=1, sticky='w', padx=5, pady=5)
        self.xmax_entry.insert(0, "10")
        
        analyze_btn = tk.Button(input_frame, text="Analyze", bg='white', fg='black', 
                               font=('Consolas', 12), command=self.analyze_function, 
                               activebackground='#cccccc', activeforeground='black')
        analyze_btn.grid(row=3, column=0, columnspan=2, pady=10)

        results_frame = tk.Frame(self.tab1, bg='white')
        results_frame.pack(side='top', fill='x', padx=10, pady=5)
        self.results_text = tk.Text(results_frame, height=4, width=50, bg='#f0f0f0', fg='black', font=('Consolas', 12), relief='solid', state='disabled')
        self.results_text.pack()
        
        plot_frame = tk.Frame(self.tab1, bg='white')
        plot_frame.pack(side='bottom', fill='both', expand=True, padx=10, pady=10)
        
        self.fig1 = Figure(figsize=(10, 5), facecolor='white')
        self.ax1 = self.fig1.add_subplot(111)
        self._style_plot(self.ax1)
        
        self.canvas1 = FigureCanvasTkAgg(self.fig1, master=plot_frame)
        self.canvas1.get_tk_widget().pack(fill='both', expand=True)
    
    def setup_area_between_curves(self):
        input_frame = tk.Frame(self.tab2, bg='white')
        input_frame.pack(side='top', fill='x', padx=10, pady=10)
        
        tk.Label(input_frame, text="Function 1 f(x) (LaTeX):", bg='white', fg='black', 
                font=('Consolas', 12)).grid(row=0, column=0, sticky='w', padx=5, pady=5)
        self.func1_entry = tk.Entry(input_frame, bg='white', fg='black', 
                                    insertbackground='black', font=('Consolas', 12), width=30)
        self.func1_entry.grid(row=0, column=1, padx=5, pady=5)
        
        tk.Label(input_frame, text="Function 2 g(x) (LaTeX):", bg='white', fg='black', 
                font=('Consolas', 12)).grid(row=1, column=0, sticky='w', padx=5, pady=5)
        self.func2_entry = tk.Entry(input_frame, bg='white', fg='black', 
                                    insertbackground='black', font=('Consolas', 12), width=30)
        self.func2_entry.grid(row=1, column=1, padx=5, pady=5)
        
        tk.Label(input_frame, text="a (start):", bg='white', fg='black', 
                font=('Consolas', 12)).grid(row=2, column=0, sticky='w', padx=5, pady=5)
        self.a_entry = tk.Entry(input_frame, bg='white', fg='black', 
                               insertbackground='black', font=('Consolas', 12), width=10)
        self.a_entry.grid(row=2, column=1, sticky='w', padx=5, pady=5)
        self.a_entry.insert(0, "0")
        
        tk.Label(input_frame, text="b (end):", bg='white', fg='black', 
                font=('Consolas', 12)).grid(row=3, column=0, sticky='w', padx=5, pady=5)
        self.b_entry = tk.Entry(input_frame, bg='white', fg='black', 
                               insertbackground='black', font=('Consolas', 12), width=10)
        self.b_entry.grid(row=3, column=1, sticky='w', padx=5, pady=5)
        self.b_entry.insert(0, "5")
        
        calc_btn = tk.Button(input_frame, text="Calculate Area", bg='white', fg='black', 
                            font=('Consolas', 12), command=self.calculate_area, 
                            activebackground='#cccccc', activeforeground='black')
        calc_btn.grid(row=4, column=0, columnspan=2, pady=10)

        self.area_label = tk.Label(input_frame, text="", bg='white', fg='black', font=('Consolas', 14, 'bold'))
        self.area_label.grid(row=5, column=0, columnspan=2, pady=10)
        
        plot_frame = tk.Frame(self.tab2, bg='white')
        plot_frame.pack(side='bottom', fill='both', expand=True, padx=10, pady=10)
        
        self.fig2 = Figure(figsize=(10, 5), facecolor='white')
        self.ax2 = self.fig2.add_subplot(111)
        self._style_plot(self.ax2)
        
        self.canvas2 = FigureCanvasTkAgg(self.fig2, master=plot_frame)
        self.canvas2.get_tk_widget().pack(fill='both', expand=True)
    

    def _style_plot(self, ax):
        ax.set_facecolor('white')
        ax.tick_params(colors='black', labelsize=10)
        ax.spines['bottom'].set_color('black')
        ax.spines['top'].set_color('black')
        ax.spines['left'].set_color('black')
        ax.spines['right'].set_color('black')
        ax.xaxis.label.set_color('black')
        ax.yaxis.label.set_color('black')

    def analyze_function(self):
        try:
            latex_str = self.func_entry.get()
            if not latex_str:
                messagebox.showerror("Input Error", "Function f(x) cannot be empty.")
                return

            xmin_str = self.xmin_entry.get()
            xmax_str = self.xmax_entry.get()
            if not xmin_str or not xmax_str:
                messagebox.showerror("Input Error", "x-min and x-max cannot be empty.")
                return

            xmin = float(xmin_str)
            xmax = float(xmax_str)

            if xmin >= xmax:
                messagebox.showerror("Input Error", "x-min must be less than x-max.")
                return

            f = parse_latex(latex_str)

            f_prime = f.diff(self.x)
            f_double_prime = f.diff(self.x, 2)

            critical_points = sympy.solve(f_prime, self.x)
            inflection_points = sympy.solve(f_double_prime, self.x)

            critical_points = sorted([float(p.evalf()) for p in critical_points
                                    if p.is_real and xmin <= float(p.evalf()) <= xmax])
            inflection_points = sorted([float(p.evalf()) for p in inflection_points
                                      if p.is_real and xmin <= float(p.evalf()) <= xmax])

            f_num = sympy.lambdify(self.x, f, 'numpy')
            f_prime_num = sympy.lambdify(self.x, f_prime, 'numpy')
            f_double_prime_num = sympy.lambdify(self.x, f_double_prime, 'numpy')

            x_vals = np.linspace(xmin, xmax, 1000)
            y_vals = f_num(x_vals)
            y_prime_vals = f_prime_num(x_vals)
            y_double_prime_vals = f_double_prime_num(x_vals)

            if not hasattr(y_vals, 'shape'):
                y_vals = np.full_like(x_vals, y_vals)
            if not hasattr(y_prime_vals, 'shape'):
                y_prime_vals = np.full_like(x_vals, y_prime_vals)
            if not hasattr(y_double_prime_vals, 'shape'):
                y_double_prime_vals = np.full_like(x_vals, y_double_prime_vals)

            self.ax1.clear()
            self._style_plot(self.ax1)

            self.ax1.plot(x_vals, y_vals, 'k-', linewidth=2,
                         label=f"$f(x) = {sympy.latex(f)}$")
            self.ax1.plot(x_vals, y_prime_vals, 'k--', linewidth=1.5,
                         label=f"$f'(x) = {sympy.latex(f_prime)}$")
            self.ax1.plot(x_vals, y_double_prime_vals, 'k:', linewidth=1.5,
                         label=f"$f''(x) = {sympy.latex(f_double_prime)}$")

            if critical_points:
                crit_y = [f_num(cp) for cp in critical_points]
                self.ax1.plot(critical_points, crit_y, 'ro', markersize=8,
                             label='Critical Points')

            if inflection_points:
                infl_y = [f_num(ip) for ip in inflection_points]
                self.ax1.plot(inflection_points, infl_y, 'bx', markersize=10,
                             markeredgewidth=2, label='Inflection Points')

            self.results_text.config(state='normal')
            self.results_text.delete(1.0, tk.END)
            crit_points_str = ", ".join([f"{p:.2f}" for p in critical_points]) if critical_points else "None"
            infl_points_str = ", ".join([f"{p:.2f}" for p in inflection_points]) if inflection_points else "None"
            results_str = f"Critical Points: {crit_points_str}\nInflection Points: {infl_points_str}"
            self.results_text.insert(tk.END, results_str)
            self.results_text.config(state='disabled')

            self.ax1.set_xlabel('x')
            self.ax1.set_ylabel('y')
            self.ax1.grid(True, color='gray', alpha=0.3)
            self.ax1.legend(facecolor='white', edgecolor='black', fontsize=9, labelcolor='black')

            self.canvas1.draw()

        except Exception as e:
            messagebox.showerror("Error", f"Analysis failed:\n{str(e)}")
    
    def calculate_area(self):
        try:
            latex_f = self.func1_entry.get()
            latex_g = self.func2_entry.get()
            if not latex_f or not latex_g:
                messagebox.showerror("Input Error", "Function f(x) and g(x) cannot be empty.")
                return

            a_str = self.a_entry.get()
            b_str = self.b_entry.get()
            if not a_str or not b_str:
                messagebox.showerror("Input Error", "a and b cannot be empty.")
                return

            a = float(a_str)
            b = float(b_str)

            if a >= b:
                messagebox.showerror("Input Error", "a must be less than b.")
                return

            f = parse_latex(latex_f)
            g = parse_latex(latex_g)

            integrand = sympy.Abs(f - g)
            area = sympy.integrate(integrand, (self.x, a, b)).evalf()

            f_num = sympy.lambdify(self.x, f, 'numpy')
            g_num = sympy.lambdify(self.x, g, 'numpy')

            x_vals = np.linspace(a, b, 1000)
            y_f_vals = f_num(x_vals)
            y_g_vals = g_num(x_vals)

            if not hasattr(y_f_vals, 'shape'):
                y_f_vals = np.full_like(x_vals, y_f_vals)
            if not hasattr(y_g_vals, 'shape'):
                y_g_vals = np.full_like(x_vals, y_g_vals)

            self.ax2.clear()
            self._style_plot(self.ax2)

            self.ax2.plot(x_vals, y_f_vals, 'k-', linewidth=2,
                         label=f"$f(x) = {sympy.latex(f)}$")
            self.ax2.plot(x_vals, y_g_vals, 'k--', linewidth=2,
                         label=f"$g(x) = {sympy.latex(g)}$")

            self.ax2.fill_between(x_vals, y_f_vals, y_g_vals,
                                 alpha=0.3, color='cyan')

            self.area_label.config(text=f"Area = {area:.4f}")

            self.ax2.set_xlabel('x')
            self.ax2.set_ylabel('y')
            self.ax2.set_title("Area Between Curves", color='black', fontsize=14)
            self.ax2.grid(True, color='gray', alpha=0.3)
            self.ax2.legend(facecolor='white', edgecolor='black', fontsize=9, labelcolor='black')

            self.canvas2.draw()

        except Exception as e:
            messagebox.showerror("Error", f"Calculation failed:\n{str(e)}")

if __name__ == "__main__":
    root = tk.Tk()
    app = VisualCalculus(root)
    root.mainloop()
