import tkinter as tk
from tkinter import filedialog, messagebox
import yt_dlp

def start_download():
    url = url_entry.get()
    path = path_entry.get()
    quality = quality_var.get()

    if not url or not path:
        messagebox.showerror("خطأ", "من فضلك أدخل الرابط ومكان الحفظ")
        return

    ydl_opts = {
        'outtmpl': f'{path}/%(title)s.%(ext)s',
        'format': f'bestvideo[height<={quality}]+bestaudio/best[height<={quality}]',
        'merge_output_format': 'mp4'
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])
        progress_var.set("✅ تم التحميل بنجاح")
    except Exception as e:
        messagebox.showerror("خطأ", str(e))

def browse_folder():
    folder = filedialog.askdirectory()
    if folder:
        path_entry.delete(0, tk.END)
        path_entry.insert(0, folder)

root = tk.Tk()
root.title("YouTube Playlist Downloader")
root.geometry("500x300")

tk.Label(root, text="رابط Playlist:", anchor="w").pack(fill="x")
url_entry = tk.Entry(root, width=60)
url_entry.pack(pady=5)

tk.Label(root, text="مكان الحفظ:", anchor="w").pack(fill="x")
path_entry = tk.Entry(root, width=45)
path_entry.pack(side="left", padx=5, pady=5)
tk.Button(root, text="استعراض", command=browse_folder).pack(side="left")

tk.Label(root, text="اختر الجودة:").pack(pady=5)
quality_var = tk.StringVar(value="720")
tk.OptionMenu(root, quality_var, "360", "480", "720", "1080").pack()

progress_var = tk.StringVar()
progress_label = tk.Label(root, textvariable=progress_var, fg="blue")
progress_label.pack(pady=10)

# زرار التحميل الأساسي
tk.Button(root, text="⬇ تنزيل", command=start_download, bg="green", fg="white", width=15).pack(pady=5)

# زرار إضافي لبدء التحميل
tk.Button(root, text="🚀 ابدأ التحميل", command=start_download, bg="blue", fg="white", width=15).pack(pady=5)

root.mainloop()
