import tkinter as tk
from tkinter import font
import sys

# Neutral Theme Colors
BG_COLOR = "#ECEFF1"
PANEL_BG = "#FFFFFF"
TEXT_COLOR = "#37474F"
ACCENT_COLOR = "#90A4AE"
BTN_BG = "#CFD8DC"
BTN_HOVER = "#B0BEC5"
BTN_TEXT = "#263238"
CANVAS_BG = "#FAFAFA"
ITEM_BG = "#FFFFFF"          # Made boxes white for better contrast
ITEM_OUTLINE = "#B0BEC5"
SHADOW_COLOR = "#E0E0E0"     # Added shadow color
ERROR_COLOR = "#D32F2F"
DOODLE_COLOR = "#E2E8EB"     # Lighter color for doodles so they act like watermarks

class FactorialLabApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Factorial Lab: Iteration vs Recursion")
        self.root.geometry("1100x700")
        self.root.configure(bg=BG_COLOR)
        
        # Increase recursion depth to allow larger numbers if needed
        sys.setrecursionlimit(5000)
        
        self.setup_fonts()
        self.build_ui()
        self.animation_job = None
        
    def setup_fonts(self):
        self.title_font = font.Font(family="Segoe UI", size=18, weight="bold")
        self.header_font = font.Font(family="Segoe UI", size=14, weight="bold")
        self.normal_font = font.Font(family="Segoe UI", size=11)
        self.math_font = font.Font(family="Consolas", size=12, weight="bold")
        self.result_font = font.Font(family="Segoe UI", size=14, weight="bold")

    def build_ui(self):
        # Left Panel (Controls)
        self.left_panel = tk.Frame(self.root, bg=PANEL_BG, width=280, bd=1, relief="ridge")
        self.left_panel.pack(side="left", fill="y", padx=10, pady=10)
        self.left_panel.pack_propagate(False)
        
        tk.Label(self.left_panel, text="Factorial Lab", font=self.title_font, bg=PANEL_BG, fg=TEXT_COLOR).pack(pady=20)
        
        tk.Label(self.left_panel, text="Enter a non-negative integer:", font=self.normal_font, bg=PANEL_BG, fg=TEXT_COLOR).pack(pady=(10,5), padx=10, anchor="w")
        self.input_var = tk.StringVar()
        self.entry = tk.Entry(self.left_panel, textvariable=self.input_var, font=self.normal_font, width=20, bg="#FAFAFA", fg=TEXT_COLOR, insertbackground=TEXT_COLOR, bd=1, relief="solid")
        self.entry.pack(pady=5, padx=10, fill="x")
        
        self.error_lbl = tk.Label(self.left_panel, text="", fg=ERROR_COLOR, bg=PANEL_BG, font=self.normal_font)
        self.error_lbl.pack(pady=5)
        
        self.btn_iter = tk.Button(self.left_panel, text="Iterative Mode", bg=BTN_BG, fg=BTN_TEXT, font=self.header_font, command=lambda: self.start_animation("iterative"), relief="flat", cursor="hand2")
        self.btn_iter.pack(pady=10, padx=15, fill="x")
        
        self.btn_recur = tk.Button(self.left_panel, text="Recursive Mode", bg=BTN_BG, fg=BTN_TEXT, font=self.header_font, command=lambda: self.start_animation("recursive"), relief="flat", cursor="hand2")
        self.btn_recur.pack(pady=10, padx=15, fill="x")
        
        self.btn_clear = tk.Button(self.left_panel, text="Clear / Reset", bg=BTN_BG, fg=BTN_TEXT, font=self.normal_font, command=self.clear_canvas, relief="flat", cursor="hand2")
        self.btn_clear.pack(pady=20, padx=15, fill="x")

        # Footer in left panel
        footer = tk.Frame(self.left_panel, bg=PANEL_BG)
        footer.pack(side="bottom", fill="x", pady=20, padx=10)
        tk.Label(footer, text="School Project", font=self.normal_font, bg=PANEL_BG, fg=ACCENT_COLOR).pack()
        tk.Label(footer, text="Topic: Recursion vs Iteration", font=self.normal_font, bg=PANEL_BG, fg=ACCENT_COLOR).pack()

        # Right Panel (Theory)
        self.right_panel = tk.Frame(self.root, bg=PANEL_BG, width=320, bd=1, relief="ridge")
        self.right_panel.pack(side="right", fill="y", padx=10, pady=10)
        self.right_panel.pack_propagate(False)
        
        tk.Label(self.right_panel, text="Theory & Info", font=self.title_font, bg=PANEL_BG, fg=TEXT_COLOR).pack(pady=20)
        
        info_text = (
            "Definition:\n"
            "n! = n × (n-1) × ... × 1\n"
            "0! = 1\n\n"
            "Iterative Approach:\n"
            "• Uses a loop and an accumulator.\n"
            "• Time Complexity: O(n)\n"
            "• Space Complexity: O(1)\n\n"
            "Recursive Approach:\n"
            "• Function calls itself.\n"
            "• Uses the call stack.\n"
            "• Time Complexity: O(n)\n"
            "• Space Complexity: O(n)\n"
        )
        tk.Label(self.right_panel, text=info_text, justify="left", font=self.normal_font, bg=PANEL_BG, fg=TEXT_COLOR).pack(pady=10, padx=10, anchor="w")

        # Expansion and result
        self.expansion_text = tk.Text(self.right_panel, height=5, width=30, font=self.math_font, bg=PANEL_BG, fg=TEXT_COLOR, relief="flat", wrap="word")
        self.expansion_text.pack(pady=10, padx=10, fill="x")
        self.expansion_text.config(state="disabled")
        
        self.result_lbl = tk.Label(self.right_panel, text="", font=self.result_font, bg=PANEL_BG, fg=TEXT_COLOR, wraplength=280)
        self.result_lbl.pack(pady=10, padx=10)
        
        # Center Panel (Canvas)
        self.center_panel = tk.Frame(self.root, bg=BG_COLOR)
        self.center_panel.pack(side="left", fill="both", expand=True, pady=10)
        
        self.canvas_vscroll = tk.Scrollbar(self.center_panel, orient="vertical")
        self.canvas_hscroll = tk.Scrollbar(self.center_panel, orient="horizontal")
        
        self.canvas = tk.Canvas(self.center_panel, bg=CANVAS_BG, bd=1, relief="ridge", 
                                yscrollcommand=self.canvas_vscroll.set, 
                                xscrollcommand=self.canvas_hscroll.set)
        
        self.canvas_vscroll.config(command=self.canvas.yview)
        self.canvas_hscroll.config(command=self.canvas.xview)
        
        self.canvas_vscroll.pack(side="right", fill="y")
        self.canvas_hscroll.pack(side="bottom", fill="x")
        self.canvas.pack(side="left", fill="both", expand=True)

        self.draw_doodles()

    def draw_doodles(self):
        self.canvas.create_text(60, 60, text="✨", font=("Segoe UI", 36), fill=DOODLE_COLOR, tags="doodle")
        self.canvas.create_text(450, 100, text="*", font=("Segoe UI", 48), fill=DOODLE_COLOR, tags="doodle")
        self.canvas.create_text(80, 450, text="!", font=("Segoe UI", 72, "bold"), fill=DOODLE_COLOR, tags="doodle")
        self.canvas.create_text(420, 500, text="∞", font=("Segoe UI", 72, "bold"), fill=DOODLE_COLOR, tags="doodle")
        self.canvas.create_text(400, 300, text="∑", font=("Segoe UI", 60), fill=DOODLE_COLOR, tags="doodle")

    def clear_canvas(self):
        if self.animation_job:
            self.root.after_cancel(self.animation_job)
            self.animation_job = None
        self.canvas.delete("all")
        self.canvas.config(scrollregion=(0,0,0,0))
        self.error_lbl.config(text="")
        self.result_lbl.config(text="")
        self.expansion_text.config(state="normal")
        self.expansion_text.delete(1.0, tk.END)
        self.expansion_text.config(state="disabled")
        self.draw_doodles()

    def get_input(self):
        val = self.input_var.get().strip()
        try:
            n = int(val)
            if n < 0:
                self.error_lbl.config(text="Error: Enter a non-negative integer.")
                return None
            self.error_lbl.config(text="")
            return n
        except ValueError:
            self.error_lbl.config(text="Error: Invalid integer input.")
            return None

    def update_expansion(self, n):
        self.expansion_text.config(state="normal")
        self.expansion_text.delete(1.0, tk.END)
        if n == 0:
            exp = "0! = 1"
        else:
            if n > 20:
                exp = f"{n}! = {n} × {n-1} × ... × 1"
            else:
                parts = [str(i) for i in range(n, 0, -1)]
                exp = f"{n}! = " + " × ".join(parts)
        self.expansion_text.insert(tk.END, exp)
        self.expansion_text.config(state="disabled")

    def start_animation(self, mode):
        self.clear_canvas()
        n = self.get_input()
        if n is None:
            return
            
        self.update_expansion(n)
        
        # Calculate speed to handle arbitrarily large numbers (simulate "infinity" smoothly)
        delay = 600
        if n > 10: delay = 150
        if n > 50: delay = 10
        if n > 300: delay = 1 # Very fast for large numbers
        
        if mode == "iterative":
            self.anim_iterative(n, 1, 1, delay)
        else:
            self.anim_recursive(n, n, delay, [])

    def update_scrollregion(self):
        bbox = self.canvas.bbox("all")
        if bbox:
            self.canvas.config(scrollregion=(0, 0, max(self.canvas.winfo_width(), bbox[2] + 50), max(self.canvas.winfo_height(), bbox[3] + 50)))

    def anim_iterative(self, target_n, current_i, current_prod, delay):
        if target_n == 0:
            self.draw_iterative_step(0, 0, 1)
            self.finish_animation(1)
            return

        # Skip drawing every single frame if number is extremely large to prevent UI freezing
        skip_draw = (target_n > 500) and (current_i % 10 != 0) and (current_i != target_n)

        if not skip_draw:
            self.draw_iterative_step(target_n, current_i, current_prod)
            self.update_scrollregion()
        
        if current_i < target_n:
            self.animation_job = self.root.after(delay, lambda: self.anim_iterative(target_n, current_i + 1, current_prod * (current_i + 1), delay))
        else:
            self.finish_animation(current_prod)

    def draw_iterative_step(self, n, i, prod):
        x_start = 80
        y_spacing = 75
        y = 100 + (i-1) * y_spacing
        
        box_width = 320
        box_height = 50
        
        # Draw shadow
        self.canvas.create_rectangle(x_start + 4, y + 4, x_start + box_width + 4, y + box_height + 4, fill=SHADOW_COLOR, outline="")
        # Draw main box
        self.canvas.create_rectangle(x_start, y, x_start + box_width, y + box_height, fill=ITEM_BG, outline=ITEM_OUTLINE, width=2)
        
        if i == 0:
            text = "Accumulator initialized: 0! = 1"
        else:
            # Format product to prevent massive strings overlapping
            prod_str = str(prod)
            if len(prod_str) > 10:
                prod_str = f"{prod:.2e}" if isinstance(prod, float) else prod_str[:5] + "..." + prod_str[-3:]
            text = f"Step {i}: accumulator × {i} = {prod_str}"
            
        self.canvas.create_text(x_start + box_width/2, y + box_height/2, text=text, font=self.normal_font, fill=TEXT_COLOR)
        
        if i < n and i > 0:
            self.canvas.create_line(x_start + box_width/2, y + box_height, x_start + box_width/2, y + y_spacing, arrow=tk.LAST, fill=ACCENT_COLOR, width=2)
            
        self.canvas.yview_moveto(1.0)

    def anim_recursive(self, target_n, current_n, delay, stack, returning=False, result=1):
        if not returning:
            stack.append(current_n)
            
            skip_draw = (target_n > 500) and (current_n % 10 != 0) and (current_n > 5)
            if not skip_draw:
                self.draw_recursive_stack(stack, returning=False)
                self.update_scrollregion()
            
            if current_n > 0:
                self.animation_job = self.root.after(delay, lambda: self.anim_recursive(target_n, current_n - 1, delay, stack, returning=False))
            else:
                self.animation_job = self.root.after(delay, lambda: self.anim_recursive(target_n, current_n, delay, stack, returning=True, result=1))
        else:
            popped = stack.pop()
            if popped > 0:
                result = popped * result
                
            skip_draw = (target_n > 500) and (len(stack) % 10 != 0) and (len(stack) > 5)
            if not skip_draw:
                self.draw_recursive_stack(stack, returning=True, popped=popped, current_result=result)
                self.update_scrollregion()
            
            if len(stack) > 0:
                self.animation_job = self.root.after(delay, lambda: self.anim_recursive(target_n, stack[-1], delay, stack, returning=True, result=result))
            else:
                self.finish_animation(result)

    def draw_recursive_stack(self, stack, returning, popped=None, current_result=None):
        self.canvas.delete("stack_frame")
        
        x_center = 240
        y_start = 100
        y_spacing = 65
        box_width = 320
        box_height = 45
        
        # Only draw the top 100 frames to keep canvas from becoming too heavy
        display_stack = stack[-100:] if len(stack) > 100 else stack
        offset_y = max(0, len(stack) - 100) * y_spacing
        
        if offset_y > 0:
            self.canvas.create_text(x_center, y_start + offset_y - 30, text="... (frames omitted) ...", font=self.normal_font, fill=ACCENT_COLOR, tags="stack_frame")

        for i, n_val in enumerate(display_stack):
            actual_idx = i if len(stack) <= 100 else len(stack) - 100 + i
            y = y_start + actual_idx * y_spacing
            
            # Draw shadow
            self.canvas.create_rectangle(x_center - box_width/2 + 4, y + 4, x_center + box_width/2 + 4, y + box_height + 4, fill=SHADOW_COLOR, outline="", tags="stack_frame")
            # Draw main box
            self.canvas.create_rectangle(x_center - box_width/2, y, x_center + box_width/2, y + box_height, fill=ITEM_BG, outline=ITEM_OUTLINE, width=2, tags="stack_frame")
            
            text = f"factorial({n_val})"
            if n_val == 0:
                text += " -> return 1 (Base Case)"
            else:
                text += f" -> return {n_val} × factorial({n_val-1})"
            
            self.canvas.create_text(x_center, y + box_height/2, text=text, font=self.normal_font, fill=TEXT_COLOR, tags="stack_frame")
            
            if actual_idx > 0:
                self.canvas.create_line(x_center, y, x_center, y - (y_spacing - box_height), arrow=tk.LAST, fill=ACCENT_COLOR, width=2, tags="stack_frame")
                
        if returning and popped is not None:
            actual_idx = len(stack)
            y_float = y_start + actual_idx * y_spacing
            
            res_str = str(current_result)
            if len(res_str) > 10:
                res_str = f"{current_result:.2e}" if isinstance(current_result, float) else res_str[:5] + "..." + res_str[-3:]
                
            self.canvas.create_text(x_center + box_width/2 + 70, y_float + box_height/2, text=f"Returns: {res_str}", font=self.normal_font, fill=TEXT_COLOR, tags="stack_frame")

        self.canvas.yview_moveto(1.0)

    def finish_animation(self, final_result):
        res_str = str(final_result)
        if len(res_str) > 40:
            res_str = res_str[:15] + "...\n..." + res_str[-15:] + f"\n({len(res_str)} digits)"
        
        self.result_lbl.config(text=f"Final Result:\n{res_str}")
        self.canvas.create_text(240, 45, text="Computation Complete! 🎉", font=self.title_font, fill=TEXT_COLOR, tags="doodle")

if __name__ == "__main__":
    root = tk.Tk()
    app = FactorialLabApp(root)
    root.mainloop()
