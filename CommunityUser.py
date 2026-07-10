from User import User
import requests
from json import dumps


class CommunityUser(User):
    def post_replies(self, postid: str | int, content: str) -> requests.Response:
        """
        论坛回帖
            postid: 帖子的id,
            cotent: 回帖的内容，html格式
        """
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0WOW64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/86.0.4240.198 Safari/537.36",
            "Content-Type": "application/json",
        }
        url_replies = f"https://api.codemao.cn/web/forums/posts/{postid}/replies"
        data_replies = dumps({"content": content})
        return self.session.post(url=url_replies, data=data_replies, headers=headers)
    
