import tkinter as tk
from tkinter import messagebox
import feedparser

def search_news():
    # 1. 入力欄（entry）から文字を取り出す
    keyword = entry.get()
    
    if not keyword:
        messagebox.showwarning("入力エラー", "キーワードを入れてね")
        return

    # Googleニュースでキーワード検索するRSS URL
    rss_url = f"https://news.google.com/rss/search?q={keyword}&hl=ja&gl=JP&ceid=JP:ja"
    
    feed = feedparser.parse(rss_url)
    
    if feed.entries:
        top_news = feed.entries[0].title
        messagebox.showinfo(f"{keyword}の最新ニュース", top_news)
    else:
        messagebox.showinfo("結果", "ニュースが見つかりませんでした")

# --- 画面の作成 ---
root = tk.Tk()
root.title("ニュース検索アプリ")
root.geometry("400x250")

# 2. ラベル（説明書き）
label = tk.Label(root, text="気になるワードを入力してね（例: Python, 食べ物）")
label.pack(pady=10)

# 3. 入力欄（これがEntry！）
entry = tk.Entry(root, width=30)
entry.pack(pady=10)

# 4. 検索ボタン
search_button = tk.Button(root, text="ニュースを検索", command=search_news, bg="lightgreen")
search_button.pack(pady=20)

root.mainloop()