import requests
from json import dumps, loads
import time
from CommunityUser import CommunityUser

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0WOW64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/86.0.4240.198 Safari/537.36',
    'Content-Type': 'application/json'
}
class Post:
    def __init__(self,id ):
        self.id = id
        pass
    def getcontent(self):
        self.url_get_post = f"https://api.codemao.cn/web/forums/posts/{self.id}/details"
        response_getpost = requests.get(url=self.url_get_post, headers=headers)
        post = loads(response_getpost.text)
        post_title = post["title"]
        post_content = post["content"]
        post_created_at = post["created_at"]
        post_created_at_date = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(post_created_at))
        return f"帖子id: {self.id} 帖子标题: {post_title} 发布时间戳:{post_created_at} 发布时间: {post_created_at_date}\n {post_content}\n\n"

    def jubao(self,user:CommunityUser,reason_id="1",description="违法违规"):
        response_jubao_post:requests.Response = user.jubao_work(self.id, reason_id=reason_id, description=description)
        if response_jubao_post.status_code == 200:
            return f"举报成功! 帖子id: {self.id} 举报人id: {user}"
        else:
            return f"举报失败! 帖子id: {self.id} 举报人id: {user} 错误码: {response_jubao_post.status_code}"
url_jubao_posts = "https://api.codemao.cn/web/reports/posts"
url_jubao_replies = "https://api.codemao.cn/web/reports/posts/discussions"
#url_jubao_earliest = "https://api.codemao.cn/web/reports/posts/discussions"

class Forum:
    def __init__(self):
        pass
    def get_posts(self,page=1,limit=30):
        url_get_posts = "https://api.codemao.cn/web/forums/boards/posts/ask-help?page={}&limit={}".format(page,limit)
        response_getpost = requests.get(url=url_get_posts, headers=headers)
        posts = []
        for post in loads(response_getpost . text)["items"]:  # 遍历每个帖子
            post_id = post["id"]
            posts.append(Post(post_id))
        return posts
    
    def search_posts(self,keyword,page=1,limit=30):
        """
## URL 参数

|  key  |        value         |  type  |        |
| :---: | :------------------: | :----: | :----: |
| title |       帖子标题       | string | `必须` |
| page  |         页码         |  int   | `可选` |
| limit | 每一页的数量`[5,30]` |  int   | `可选` |"""
        url_search_posts = "https://api.codemao.cn/web/forums/posts/search?title={}&page={}&limit={}".format(keyword,page,limit)
        response_search_posts = requests.get(url=url_search_posts, headers=headers)
        # print(response_search_posts.text)
        posts = response_search_posts.json()["items"]
        for post in posts:
            if post["user"]["id"] == "16596017":
                pass
        return [Post(post["id"]) for post in posts]




data_jubao_post = {"post_id": "1398459","reason_id": "1","description": "违法违规"}
data_jubao_replies = {"discussion_id": "1766788","source": "REPLY", "reason_id": "1", "description": "违法违规"}
data_jubao_earliest = {"discussion_id": "2153386","source": "COMMENT", "reason_id": "1", "description": "违法违规"}
# response_login = requests.post(url=url_login, data=data, headers=headers)
# if response_login.status_code == 200:# 登录成功
def test1(headers):
    url_get_pade = "https://api.codemao.cn/web/forums/boards/simples/all"
    response_getpade = requests .get(url=url_get_pade, headers=headers)
    pade_id_list = []

    # for fenqu in loads(response_getpade . text)["items"]:
    #     pade_id_list.append(fenqu["id"])
    #     # print("开始清理分区 ", fenqu["name"] , " 分区id: ", fenqu["id"])
    #     print(f"\"{fenqu["name"]}\": \"{fenqu['id']}\",")
    {
        "奇咔Qikka": "31",
        "KN创作": "30",
        "热门活动": "17",
        "积木编程乐园": "2",
        "CoCo应用创作": "27",
        "Python乐园": "11",
        "训练师小课堂": "28",
        "你问我答": "5",
        "NOC编程猫比赛": "13",
        "工作室&师徒": "10",
        "神奇代码岛": "3",
        "图书馆": "6",
        "源码精灵": "26",
        "灌水池塘": "7",}
    # fenqu = {"id": "5"}
    url_get_posts = "https://api.codemao.cn/web/forums/boards/posts/ask-help?page={}&limit=30".format(7)
    response_getpost = requests.get(url=url_get_posts, headers=headers)
    for post in loads(response_getpost . text)["items"]:  # 遍历每个帖子
        post_id = post["id"]
        post_userid = str(post["user"]["id"])
        url_get_post = f"https://api.codemao.cn/web/forums/posts/{post_id}/details"
        response_getpost = requests.get(url=url_get_post, headers=headers)
        post = loads(response_getpost.text)
        post_title = post["title"]
        post_content = post["content"]
        post_created_at = post["created_at"]
        post_created_at_date = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(post_created_at))
        print(f"帖子id: {post_id} 帖子标题: {post_title}  帖子作者id: {post_userid} 发布时间戳:{post_created_at} 发布时间: {post_created_at_date}\n帖子内容:\n {post_content}\n\n")
        input("按回车键继续...\n")
def test2(headers):
    forum = Forum()
    for page in range(1, 100):
        posts = forum.search_posts(keyword="退",page=1,limit=30)
        # for post in posts:
        #     print(post.getcontent(),"\n")
        #     input("按回车键继续...\n")
def test3():
    post = Post(1615284)

    print(post.getcontent())
if __name__ == "__main__":

    # test1(headers)
    # test2(headers)
    test3()