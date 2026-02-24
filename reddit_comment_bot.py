import praw

reddit = praw.Reddit(
    client_id="YOUR_CLIENT_ID",
    client_secret="YOUR_CLIENT_SECRET",
    user_agent="myapp/1.0 by u/yourusername",
    username="YOUR_USERNAME",
    password="YOUR_PASSWORD"
)

submission = reddit.submission(id="POST_ID")
submission.reply("Test comment via official Reddit API")
