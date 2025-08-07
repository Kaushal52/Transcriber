!pip install --upgrade google-api-python-client


import sys
!{sys.executable} -m pip install google-api-python-client


from googleapiclient.discovery import build
print("✅ googleapiclient is now working!")

from googleapiclient.discovery import build

pip install google-api-python-client youtube-transcript-api pandas

import re
import csv
import pandas as pd
from googleapiclient.discovery import build
from youtube_transcript_api import YouTubeTranscriptApi

# Set your YouTube Data API v3 key
API_KEY = 'AIzaSyDVpyAOEK_vn89htILQwjUZUvW2GLlLrLs'

# Function to extract video ID from URL
def get_video_id(url):
    video_id_match = re.search(r'(?:v=|\/)([0-9A-Za-z_-]{11})', url)
    return video_id_match.group(1) if video_id_match else None

# Function to get video title using YouTube API
def get_video_title(video_id):
    youtube = build('youtube', 'v3', developerKey=API_KEY)
    request = youtube.videos().list(part='snippet', id=video_id)
    response = request.execute()
    return response['items'][0]['snippet']['title'] if response['items'] else 'Unknown Title'

# Function to get transcript using youtube-transcript-api
def get_video_transcript(video_id):
    try:
        transcript = YouTubeTranscriptApi.get_transcript(video_id)
        return transcript
    except Exception as e:
        print(f"Transcript Error: {e}")
        return []

# Function to save transcript + title to a CSV file
def save_to_csv(title, transcript, filename):
    transcript_data = [{'start': entry['start'], 'text': entry['text']} for entry in transcript]
    df = pd.DataFrame(transcript_data)
    df.to_csv(filename, index=False)

    with open(filename, 'a', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        writer.writerow([])
        writer.writerow(['Title:', title])

# Main logic
def main():
    url = input('Enter the YouTube video link: ')
    video_id = get_video_id(url)

    if not video_id:
        print('❌ Invalid YouTube URL.')
        return

    print("🔍 Fetching video title and transcript...")
    title = get_video_title(video_id)
    transcript = get_video_transcript(video_id)

    if not transcript:
        print('⚠️ No transcript available for this video.')
        return

    filename = f"{video_id}_transcript.csv"
    save_to_csv(title, transcript, filename)
    print(f'✅ Transcript saved as: {filename}')

# Run the script
if __name__ == '__main__':
    main()






