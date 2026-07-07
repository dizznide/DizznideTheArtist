class Config:
    """
    Configuration class for storing static profile data and application settings.

    Attributes:
        FLASK_SECRET_KEY (str): Secret key for Flask application security.
        FLASK_DEBUG (bool): Boolean indicating if Flask debug mode is enabled.
        SITE_NAME (str): The title of the personal landing page website.
        PROFILE_NAME (str): The name of the individual for the profile.
        PROFILE_DESCRIPTION (str): A short description or bio of the individual.
        SOCIAL_MEDIA_LINKS (list[dict[str, str]]): A list of dictionaries,
                                                    each containing 'name' and 'url' for social media profiles.
        MUSIC_STREAMING_LINKS (list[dict[str, str]]): A list of dictionaries,
                                                       each containing 'name' and 'url' for music streaming services.
    """

    FLASK_SECRET_KEY: str = "your_strong_and_random_secret_key_here"  # In a real project, load this from an env var
    FLASK_DEBUG: bool = True

    SITE_NAME: str = "Dizznide | Official Links"
    PROFILE_NAME: str = "Dizznide"
    PROFILE_DESCRIPTION: str = "Artist, creator, and sound explorer connecting music, visuals, and community in one place."
    WEB_APP_URL: str = "https://www.google.com"

    SOCIAL_MEDIA_LINKS: list[dict[str, str]] = [
        {"name": "Instagram", "url": "https://www.instagram.com/dizznide/"},
        {"name": "TikTok", "url": "https://www.tiktok.com/@dizznide"},
    ]

    MUSIC_STREAMING_LINKS: list[dict[str, str]] = [
        {"name": "Spotify", "url": "https://open.spotify.com/artist/1dLAtZBUIwRNOU1db9NZDE?si=K7d4OOwUREq2vx_C2NTqpg"},
        {"name": "Apple Music", "url": "https://music.apple.com/us/artist/dizznide/1851853664"},
        {"name": "YouTube Music", "url": "https://music.youtube.com/channel/UCYd9byLkZ0RHSWFg7G-lkvw"},
    ]