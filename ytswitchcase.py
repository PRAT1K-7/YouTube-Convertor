import yt_dlp

def download_mp4(url, output_folder='.'):
    ydl_opts = {
        'format': 'bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best',
        'outtmpl': f'{output_folder}/%(title)s.%(ext)s',
        'merge_output_format': 'mp4',
        'quiet': False,
        'no_warnings': True
    }
    try:
        print("\nPreparing to download MP4 Video...")
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])
        print("\nMP4 Download completed successfully!")
    except Exception as e:
        print(f"\nAn error occurred: {e}")

def download_mp3(url, output_folder='.'):
    ydl_opts = {
        'format': 'bestaudio/best',
        'outtmpl': f'{output_folder}/%(title)s.%(ext)s',
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '192',
        }],
        'quiet': False,
        'no_warnings': True
    }
    try:
        print("\nPreparing to download MP3 Audio...")
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])
        print("\nMP3 Download completed successfully!")
    except Exception as e:
        print(f"\nAn error occurred: {e}")

if __name__ == "__main__":
    print("=== YouTube Downloader ===")
    youtube_url = input("Enter the YouTube URL: ")
    print("\nSelect Download Format:")
    print("Press '1' for MP4 (Video + Audio)")
    print("Press '2' for MP3 (Audio Only)")
    choice = input("\nEnter your choice (1 or 2): ")
    match choice:
        case '1':
            download_mp4(youtube_url)
        case '2':
            download_mp3(youtube_url)
        case _:
            print("\nInvalid choice. Please run the program again and enter 1 or 2.")