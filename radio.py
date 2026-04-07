import tkinter as tk
from tkinter import ttk
import vlc

class RadioPlayer:
    def __init__(self, root):
        self.root = root
        self.root.title("radio")
        self.root.geometry("300x200")
        self.root.configure(bg="magenta")
        
        # VLC实例
        self.instance = vlc.Instance()
        self.player = self.instance.media_player_new()
       
        # 电台数据（示例URL，实际使用时替换为你的URL）
        self.stations = {
            "新闻电台": ["新闻1", "新闻2","新闻3"],
            "生活电台": ["生活1", "生活2","生活3"],
            "音乐电台": ["音乐1", "音乐2","音乐3"]
        }
        
        # 电台URL字典（实际使用时填充你的URL）
        self.station_urls = {
            "新闻1": "https://playtv-live.ifeng.com/live/06OLEEWQKN4_audio.m3u8",
            "新闻2": "https://live.ximalaya.com/radio-first-page-app/live/470/64.m3u8?transcode=ts",
            "新闻3": "https://pegasus.nucast.co.uk:8014/stream?icy=https",
            "生活1": "https://live.ximalaya.com/radio-first-page-app/live/2118/64.m3u8?transcode=ts",
            "生活2": "https://live.ximalaya.com/radio-first-page-app/live/137/64.m3u8?transcode=ts",
            "生活3": "https://ytcastmp3.radio.cn/60/stream_10416.mp3?type=1&key=35c42aaa73333bd1372d1fae648b4ad8&time=69d4bef8",
            "音乐1": "https://dancewave.online/dance.mp3?icy=http",
            "音乐2": "https://radio.esoterica.fm.br:8002/stream?icy=https",
            "音乐3": "https://lhttp.qingting.fm/live/4804/64k.mp3"
            # 其他电台URL...
        }
        
        # 界面布局
        self.setup_ui()
    
    def setup_ui(self):

        # 播放按钮
        self.play_btn = ttk.Button(self.root, text="播放", command=self.play_station)
        self.play_btn.pack(side=tk.LEFT,pady=5)
        #self.play_btn.place(x=0,y=50)
        # 停止播放按钮
        self.stop_btn = ttk.Button(self.root, text="停止", command=self.stop_station)
        self.stop_btn.pack(side=tk.LEFT,pady=5)
        #self.stop_btn.place(x=0,y=20)

        # 分类按钮
        self.news_btn = ttk.Button(self.root, text="新闻电台", command=lambda: self.show_stations("新闻电台"))
        self.news_btn.pack(padx=5)
        
        self.audio_btn = ttk.Button(self.root, text="生活电台", command=lambda: self.show_stations("生活电台"))
        self.audio_btn.pack(padx=5)
        
        self.music_btn = ttk.Button(self.root, text="音乐电台", command=lambda: self.show_stations("音乐电台"))
        self.music_btn.pack(padx=5)
        
        # 电台列表（初始隐藏）
        self.station_listbox = tk.Listbox(self.root, height=10, width=10)
        self.station_listbox.place_forget()
        
    def show_stations(self, category):
        # 显示对应分类的电台列表
        self.station_listbox.delete(0, tk.END)
        for station in self.stations[category]:
            self.station_listbox.insert(tk.END, station)
        self.station_listbox.pack()
        self.play_btn.pack()
    
    def play_station(self):
        # 播放选中的电台
        selected = self.station_listbox.get(tk.ACTIVE)
        if selected in self.station_urls:
            media = self.instance.media_new(self.station_urls[selected])
            self.player.set_media(media)
            self.player.play()
        else:
            print("未找到电台URL！")

    def stop_station(self):
        # 播放选中的电台
        selected = self.station_listbox.get(tk.ACTIVE)
        if selected in self.station_urls:
            media = self.instance.media_new(self.station_urls[selected])
            self.player.set_media(media)
            self.player.stop()
        else:
            print("未找到电台URL！")

if __name__ == "__main__":
    root = tk.Tk()
    app = RadioPlayer(root)
    root.mainloop()
