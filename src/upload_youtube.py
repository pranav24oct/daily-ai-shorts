
import os
from pathlib import Path

from google.oauth2.credentials import Credentials
from google.auth.transport.requests import Request
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload

SCOPES = ["https://www.googleapis.com/auth/youtube.upload"]

def upload_video():
    video_path = Path("output/final_short.mp4")

    if not video_path.exists():
        raise FileNotFoundError("Video file not found!")

    # Read secure credentials from environment variables
    client_id = os.getenv("YOUTUBE_CLIENT_ID")
    client_secret = os.getenv("YOUTUBE_CLIENT_SECRET")
    refresh_token = os.getenv("YOUTUBE_REFRESH_TOKEN")

    if not all([client_id, client_secret, refresh_token]):
        raise ValueError("YouTube credentials are missing!")

    credentials = Credentials(
        token=None,
        refresh_token=refresh_token,
        token_uri="https://oauth2.googleapis.com/token",
        client_id=client_id,
        client_secret=client_secret,
        scopes=SCOPES
    )

    credentials.refresh(Request())

    youtube = build(
        "youtube",
        "v3",
        credentials=credentials
    )

    video_metadata = {
        "snippet": {
            "title": "Today's AI Tool You Should Know! #Shorts",
            "description": (
                "Discover an interesting AI tool and technology update. "
                "#AI #Technology #Shorts"
            ),
            "tags": ["AI", "Technology", "AITools", "Shorts"],
            "categoryId": "28"
        },
        "status": {
            "privacyStatus": "private"
        }
    }

    media = MediaFileUpload(
        str(video_path),
        mimetype="video/mp4",
        resumable=True
    )

    print("Uploading video to YouTube...")

    result = youtube.videos().insert(
        part="snippet,status",
        body=video_metadata,
        media_body=media
    ).execute()

    print("Upload successful!")
    print("Video ID:", result["id"])
    print(
        "Video URL:",
        "https://www.youtube.com/watch?v=" + result["id"]
    )

if __name__ == "__main__":
    upload_video()
