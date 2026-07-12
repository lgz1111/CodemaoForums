#url_jubao_earliest = "https://api.codemao.cn/web/reports/posts/discussions"

from Posts import Post, headers


import requests


from json import loads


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
        # for post in posts:
            # if post["user"]["id"] == "16596017":
            #     pass
        return [Post(post["id"]) for post in posts]