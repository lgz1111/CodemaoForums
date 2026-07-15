from Forum import *
from Posts import *

def main():
    forum = Forum()
    ask_help_post_list = forum.get_posts_ask_help()
    for post in ask_help_post_list:
        print(post.getcontent())
        input("按下回车键继续")
    pass

if __name__ == "__main__":
    main()