import tkinter as tk
import webbrowser
import urllib.request
import xml.etree.ElementTree as ET

class UltraLiteGamingNewsApp:
    def __init__(self, root):
        self.root = root
        self.root.title("🎮 UltraLite Gaming News App (No feedparser)")
        self.root.geometry("800x500")
        self.root.configure(bg="#111")

        # Title
        title = tk.Label(root, text="🔥 Gaming News Center", fg="#0ff", bg="#111", font=("Helvetica", 20, "bold"))
        title.pack(pady=10)

        # Button to open Steam website
        self.browser_button = tk.Button(root, text="🌐 Open Steam", command=self.open_browser,
                                        bg="#222", fg="#0ff", font=("Helvetica", 12, "bold"), width=20)
        self.browser_button.pack(pady=10)

        # News display
        self.news_text = tk.Text(root, bg="#000", fg="#0ff", font=("Consolas", 12), wrap=tk.WORD)
        self.news_text.pack(padx=20, pady=20, fill=tk.BOTH, expand=True)

        self.update_news()

    def open_browser(self):
        webbrowser.open("https://store.steampowered.com")

    def update_news(self):
        rss_url = "https://www.ign.com/rss"
        try:
            with urllib.request.urlopen(rss_url) as response:
                xml_data = response.read()

            root = ET.fromstring(xml_data)
            # The <item> tags hold each news story
            items = root.findall(".//item")

            self.news_text.delete(1.0, tk.END)
            for item in items[:5]:
                title = item.find("title").text
                link = item.find("link").text
                self.news_text.insert(tk.END, f"🔹 {title}\n{link}\n\n")

        except Exception as e:
            self.news_text.delete(1.0, tk.END)
            self.news_text.insert(tk.END, f"⚠️ Failed to fetch news:\n{e}")

if __name__ == "__main__":
    root = tk.Tk()
    app = UltraLiteGamingNewsApp(root)
    root.mainloop()
