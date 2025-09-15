import tkinter as tk
import webbrowser
import requests
from tkinter import messagebox

def open_link():
    version = entry.get().strip()
    if not version:
        messagebox.showwarning("警告", "请输入版本号")
        return
    
    # 直链（检测用）
    test_url = f"https://uk.download.nvidia.com/Windows/{version}/{version}-desktop-win10-win11-64bit-international-dch-whql.exe"
    
    # 确认页面（成功时打开）
    open_url = f"https://www.nvidia.com/content/DriverDownloads/confirmation.php?url=/Windows/{version}/{version}-desktop-win10-win11-64bit-international-dch-whql.exe&lang=uk&type=GeForce"
    
    try:
        resp = requests.head(test_url, allow_redirects=True, timeout=5)
        if resp.status_code == 200:
            webbrowser.open(open_url)
        else:
            messagebox.showerror("错误", f"版本 {version} 无效（状态码 {resp.status_code}）")
    except Exception as e:
        messagebox.showerror("错误", f"请求失败：{e}")

# GUI
root = tk.Tk()
root.title("NVIDIA 驱动链接生成器")

# 固定窗口大小并禁用缩放
root.geometry("400x400")
root.resizable(False, False)

# 输入框
entry = tk.Entry(root, width=40)
entry.pack(pady=20)

# 按钮
button = tk.Button(root, text="检测并打开链接", command=open_link)
button.pack(pady=10)

# 提示文字
label_tip = tk.Label(root, text="输入有效的版本号后进入网站点击 Download 就可以下载驱动\n注意：因为服务器不在中国大陆需要自己挂代理进行下载，否则会下载不了", wraplength=380, justify="center")
label_tip.pack(pady=20)

root.iconbitmap("C:\IT\personal\icon.ico")      #注意：此行代码是寻找于目标路径的文件，如果没有可以删掉或者在前面加#号来注释掉
root.mainloop()