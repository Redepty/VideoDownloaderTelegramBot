from yt_dlp import *

class YoutubeDownloader:
    def try_download_video(self, link):
        id = self.get_id(link)
        if not self.is_id_valid(id):
            return False
        return self.download_high_quality_video(link,id)

    def try_download_audio(self,link):
        id = self.get_id(link)
        if not self.is_id_valid(id):
            return False
        return self.download_high_quality_audio(link,id)

    def download_high_quality_video(self,url,id):
        ydl_opts = {
            # Download video and audio
            "format": "bestvideo+bestaudio/best",
            # Merges them into an mp4 container
            "merge_output_format": "mp4",
            "outtmpl": f"YoutubeVideos/{id}.mp4"
        }
        # Try download
        try:
            with YoutubeDL(ydl_opts) as ydl:
                ydl.download([url])
            return True
        # Download error
        except Exception as e:
            return False

    def download_high_quality_audio(self,url,id):
        ydl_opts = {
            # Download audio
            "format": "bestaudio",
            "merge_output_format": "mp3",
            "outtmpl": f"YoutubeVideos/{id}.mp3"
        }
        # Try download
        try:
            with YoutubeDL(ydl_opts) as ydl:
                ydl.download([url])
            return True
        # Download error
        except Exception as e:
            return False

    def is_id_valid(self,id):
        # Check length
        if len(id) != 11:
            return False
        # Check symbols
        available_symbols = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789-_"
        for i in id:
            if i in available_symbols:
                continue
            return False
        return True

    def get_id(self,link):
        # Get video ID
        if "www.youtube.com" in link:
            return link.split("=")[-1]
        elif "youtu.be" in link:
            return link.split("/")[-1]
        return ""