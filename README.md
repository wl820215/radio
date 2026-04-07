这是一个用tk和vlc写的python版的简单的radio,适合运行在linux中
如果电脑中没有tk和vlc  请用pip install tk和pip install vlc安装一下

环境部署好以后,可运行
python   radio.py

目前的网络电台有以下几个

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

        可自己扩充

        使用方式:

        选择电台,选中电台,播放
