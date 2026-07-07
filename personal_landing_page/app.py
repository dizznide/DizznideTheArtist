from flask import Flask, render_template
from config import Config


app = Flask(__name__)
app.config["SECRET_KEY"] = Config.FLASK_SECRET_KEY
app.config["DEBUG"] = Config.FLASK_DEBUG


@app.route("/")
def index() -> str:
    """
    Renders the main landing page.

    This route fetches profile information, social media links, and music streaming links
    from the Config class and passes them to the 'index.html' template for rendering.
    """
    return render_template(
        "index.html",
        site_name=Config.SITE_NAME,
        profile_name=Config.PROFILE_NAME,
        profile_description=Config.PROFILE_DESCRIPTION,
        web_app_url=Config.WEB_APP_URL,
        social_media_links=Config.SOCIAL_MEDIA_LINKS,
        music_streaming_links=Config.MUSIC_STREAMING_LINKS,
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)