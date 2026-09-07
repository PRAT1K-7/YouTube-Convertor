import yt_dlp
def download_mp3(url, output_folder='.'):
    ydl_opts = {
        'format': 'bestaudio/best',
        'outtmpl': f'{output_folder}/%(title)s.%(ext)s',
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '320',
        }],
        'quiet': False,
        'no_warnings': True
    }
    try:
        print(f"Preparing to download audio from: {url}")
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])
        print("\nMP3 Download completed successfully!")
    except Exception as e:
        print(f"\nAn error occurred: {e}")
if __name__ == "__main__":
    youtube_url = input("Enter the YouTube video URL: ")
    download_mp3(youtube_url)