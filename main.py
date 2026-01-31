from pytube import YouTube
from pytube.cli import on_progress


# url = input("Enter the YouTube video URL: ")


url = "https://www.youtube.com/watch?v=BdVmSNUMsUg"

destino = "C:/Users/Usuários/gabriel.cherem/Downloads"

yt = YouTube(url, on_progress_callback=on_progress
             )
print(f"Title: {yt.title}")
print(f"Number of views: {yt.views}")
ys = yt.streams.get_highest_resolution()
print("Downloading...")
ys.download(output_path=destino)
print("Download completed!")
