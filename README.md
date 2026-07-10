# CodemaoForumTool

## Explane

    make it for 编程猫论坛["https://shequ.codemao.cn/community"].
    get the content of the posts in the forum
    A commmon CLI project

## QUICK START

### BASE

- Python 3.7+
- requests

### DOWNLOAD

    ```bash
    git clone https://github.com/lgz1111/CodemaoForums.git

    cd CodemaoForumTool

    pip install -r requirements.txt
    ```

### USE

    # your_program.py
    import Post
    post = Post.Post("114514") # The post id 
    print(post.getcontent()) # print the title and content of the post
