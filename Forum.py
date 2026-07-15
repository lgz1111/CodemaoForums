#url_jubao_earliest = "https://api.codemao.cn/web/reports/posts/discussions"

from Posts import Post, headers


import requests


from json import loads


class Forum:
    def __init__(self):
        pass
    def get_posts_ask_help(self,page:str|int=1,limit:str|int=30)->list[Post]:
        """
        查看求助帖
        ARGS:
            page (int, 可选): 页码，默认为 1。
            limit (int, 可选): 每页的数量，范围为 [5, 30]，默认为 30。
        
        """
        url_get_posts = "https://api.codemao.cn/web/forums/boards/posts/ask-help?page={}&limit={}".format(page,limit)
        response_getpost = requests.get(url=url_get_posts, headers=headers)
        posts = []
        for post in loads(response_getpost . text)["items"]:  # 遍历每个帖子
            post_id = post["id"]
            posts.append(Post(post_id))
        return posts

    def search_posts(self,keyword:str,page:str|int=1,limit:str|int=30)->list[Post]:
        """
        在论坛搜索帖子
        ARGS:
            keyword (str): 帖子标题，必填参数。
            page (int, 可选): 页码，默认为 1。
            limit (int, 可选): 每页的数量，范围为 [5, 30]，默认为 30。
        """
        url_search_posts = "https://api.codemao.cn/web/forums/posts/search?title={}&page={}&limit={}".format(keyword,page,limit)
        response_search_posts = requests.get(url=url_search_posts, headers=headers)
        # print(response_search_posts.text)
        posts = response_search_posts.json()["items"]
        # for post in posts:
            # if post["user"]["id"] == "16596017":
            #     pass
        return [Post(post["id"]) for post in posts]
