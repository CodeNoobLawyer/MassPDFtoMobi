import tkinter as tk
from tkinter import filedialog, messagebox, ttk
import os
import subprocess
import threading

class PDFtoMOBIConverter:
    def __init__(self, root):
        self.root = root
        self.root.title("PDF转MOBI转换器")
        self.root.geometry("500x300")
        
        # 输入文件相关
        self.input_files = []
        
        # 创建UI组件
        self.create_widgets()
    
    def create_widgets(self):
        # 输入文件选择
        input_frame = ttk.Frame(self.root)
        input_frame.pack(pady=10, padx=10, fill=tk.X)
        
        ttk.Label(input_frame, text="输入PDF文件：").pack(side=tk.LEFT)
        self.input_entry = ttk.Entry(input_frame)
        self.input_entry.pack(side=tk.LEFT, expand=True, fill=tk.X, padx=5)
        ttk.Button(input_frame, text="浏览", command=self.select_input_files).pack(side=tk.LEFT)
        
        # 输出目录选择
        output_frame = ttk.Frame(self.root)
        output_frame.pack(pady=10, padx=10, fill=tk.X)
        
        ttk.Label(output_frame, text="输出目录：").pack(side=tk.LEFT)
        self.output_entry = ttk.Entry(output_frame)
        self.output_entry.pack(side=tk.LEFT, expand=True, fill=tk.X, padx=5)
        ttk.Button(output_frame, text="浏览", command=self.select_output_dir).pack(side=tk.LEFT)
        
        # 开始按钮
        start_button = ttk.Button(self.root, text="开始转换", command=self.start_conversion)
        start_button.pack(pady=20)
        
        # 进度条
        self.progress = ttk.Progressbar(self.root, orient="horizontal", length=400, mode="determinate")
        self.progress.pack(pady=10)
    
    def select_input_files(self):
        files = filedialog.askopenfilenames(
            filetypes=[("PDF文件", "*.pdf")],
            title="选择PDF文件"
        )
        if files:
            self.input_files = list(files)
            self.input_entry.delete(0, tk.END)
            self.input_entry.insert(0, f"{len(files)} 个文件已选择")
    
    def select_output_dir(self):
        directory = filedialog.askdirectory(title="选择输出目录")
        if directory:
            self.output_entry.delete(0, tk.END)
            self.output_entry.insert(0, directory)
    
    def start_conversion(self):
        if not self.input_files:
            messagebox.showerror("错误", "请选择输入PDF文件")
            return
            
        output_dir = self.output_entry.get()
        if not output_dir:
            messagebox.showerror("错误", "请选择输出目录")
            return
            
        # 禁用按钮防止重复点击
        self.root.winfo_children()[2].config(state=tk.DISABLED)
        
        # 使用线程防止UI冻结
        thread = threading.Thread(
            target=self.convert_files,
            args=(self.input_files, output_dir)
        )
        thread.start()
    
    def convert_files(self, input_files, output_dir):
        try:
            total = len(input_files)
            self.progress["maximum"] = total
            
            for i, pdf_file in enumerate(input_files):
                output_file = os.path.join(
                    output_dir,
                    os.path.splitext(os.path.basename(pdf_file))[0] + ".mobi"
                )
                
                # 调用calibre的ebook-convert
                subprocess.run([
                    "ebook-convert",
                    pdf_file,
                    output_file
                ], check=True)
                
                # 更新进度
                self.progress["value"] = i + 1
                self.root.update_idletasks()
            
            messagebox.showinfo("完成", "转换已完成！")
            
        except subprocess.CalledProcessError as e:
            messagebox.showerror("错误", f"转换失败：{str(e)}")
        finally:
            # 启用按钮
            self.root.winfo_children()[2].config(state=tk.NORMAL)

if __name__ == "__main__":
    root = tk.Tk()
    app = PDFtoMOBIConverter(root)
    root.mainloop()