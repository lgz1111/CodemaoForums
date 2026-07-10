import os
import requests
import time
import logging
import uuid
import typing
from json import dumps
import concurrent.futures  # 线程池

"""
编程猫用户行为封装
"""


class User:
    def __init__(self):
        # super().__init__()
        self.session = requests.Session()
        self.is_login = False

    def is_signatue(self):
        """根据用户等级判断是否已签订用户友好协议"""
        if not (self.is_login):
            raise ("用户未登录")
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0WOW64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/86.0.4240.198 Safari/537.36",
            "Content-Type": "application/json",
        }
        url_check = "https://api.codemao.cn/web/users/details"
        usr_has_signed = (
            self.session.get(url=url_check, headers=headers).json().get("has_signed")
        )
        if usr_has_signed:
            return True
        return False

    def signature(self) -> requests.Response:
        """签订友好协议"""
        if not (self.is_login):
            raise ("用户未登录")
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0WOW64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/86.0.4240.198 Safari/537.36",
            "Content-Type": "application/json",
        }
        url_signature = "https://api.codemao.cn/nemo/v3/user/level/signature"
        response_signature = self.session.post(
            url=url_signature, headers=headers, data=dumps({})
        )
        if 199 < response_signature.status_code < 300:
            print(f"用户{self.username} 签订友好协议成功")
        else:
            logging.error(f"用户{self.username} 尝试签订友好协议时失败")
        return response_signature

    def login(
        self, username, password, pid="65edCTyg", autosign=True
    ) -> requests.Response:
        """登录,返回登录请求的结果"""
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0WOW64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/86.0.4240.198 Safari/537.36",
            "Content-Type": "application/json",
        }
        # 拿到ticket
        url_get_ticket = "https://open-service.codemao.cn/captcha/rule/v3"
        deviceId = uuid.uuid4().hex
        time_now = int(time.time())
        data_get_ticket = {
            "identity": str(username),
            "scene": "",
            "pid": pid,
            "deviceId": str(deviceId),
            "timestamp": time_now,
        }
        response_get_ticket = self.session.post(
            url=url_get_ticket, headers=headers, data=dumps(data_get_ticket)
        )
        if response_get_ticket.status_code != 200:
            logging.error(
                f"{username} 获取ticket失败.错误代码 {response_get_ticket.status_code}"
            )
        else:
            # logging.info(f"{username}获取ticket成功")
            # 导入ticket
            ticket = response_get_ticket.json()["ticket"]
            headers["x-captcha-ticket"] = ticket
            headers["pid"] = pid
            # 开始登录
            url_login = "https://api.codemao.cn/tiger/v3/web/accounts/login/security"
            data_login = {
                "identity": str(username),
                "password": str(password),
                "pid": pid,
                "agreement_ids": [-1],
            }
            response_login = self.session.post(
                url=url_login, headers=headers, data=dumps(data_login)
            )
            if response_login.status_code != 200:
                logging.error(
                    f"{username} 登录失败.错误代码 {response_login.status_code}"
                )

            else:
                print(f"{username}登录成功")
                self.is_login = True
                self.username = username
                # self.signature()
                if autosign:
                    if not (self.is_signatue()):
                        self.signature()

        return response_login

    def jubao_work(
        self, work_id, report_reason="抄袭", report_describe="抄袭作品"
    ) -> requests.Response:
        """举报一个作品,work_id是作品的id"""
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0WOW64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/86.0.4240.198 Safari/537.36",
            "Content-Type": "application/json",
        }
        url_jubao = "https://api.codemao.cn/nemo/v2/report/work"
        data_jubao = {
            "work_id": int(work_id),
            "report_reason": report_reason,
            "report_describe": report_describe,
        }
        response_jubao = self.session.post(
            url=url_jubao, headers=headers, data=dumps(data_jubao)
        )
        print(response_jubao.status_code)
        return response_jubao


class WorkPageUser(User):
    """封装用户对公开作品的操作"""

    def jubao_work(
        self, work_id, report_reason="抄袭", report_describe="抄袭作品"
    ) -> requests.Response:
        """举报一个作品,work_id是作品的id"""
        if not (self.is_login):
            raise ("用户未登录")
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0WOW64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/86.0.4240.198 Safari/537.36",
            "Content-Type": "application/json",
        }
        url_jubao = "https://api.codemao.cn/nemo/v2/report/work"
        data_jubao = {
            "work_id": int(work_id),
            "report_reason": report_reason,
            "report_describe": report_describe,
        }
        response_jubao = self.session.post(
            url=url_jubao, headers=headers, data=dumps(data_jubao)
        )
        print(response_jubao.status_code)
        return response_jubao

    def work_like(self, work_id) -> requests.Response:
        """点赞一个作品"""
        url_like = (
            f"https://api.codemao.cn/nemo/v2/works/{work_id}/like"  # .format(workid)
        )
        # url_p = "https://collection.codemao.cn/report/community"
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0WOW64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/86.0.4240.198 Safari/537.36",
            "Content-Type": "application/json",
        }
        # self.sesson.post(
        #     url=url_p,
        # data={
        #     "alg":"","type":0,"data":{"m":{"d":1,"p":"community","tst":False,"h":False},"e":{"resolution":"1707x960","ua":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36","platform":"win64","net":"4g","cpu":12,"density":1.5,"process_id":"995854af-0efe-49d8-94c4-0ab306436b13","uid":"68bb0945-c403-4391-b7b1-d4586be5b056","la":"zh-CN"},"b":[{"t":1738576705,"i":"e85617e7-a04a-4cd4-b3f2-bd5d380124af","e":"page_view_end","d":{"user_id":816081061,"dur":11,"url":"https://shequ.codemao.cn/work/230836484"}},{"t":1738576705,"i":"21e15fdb-4b98-4704-adee-fc149b52963f","e":"page_view_end","d":{"user_id":816081061,"dur":11,"url":"https://shequ.codemao.cn/work/230836484"}},{"t":1738576706,"i":"0b2bf50b-0d21-47b0-b876-ade59fae2417","e":"EVENT_PAGE","d":{"path":"/work/230836484","domain":"shequ.codemao.cn"}},{"t":1738576706,"i":"64eb4e60-e38e-474e-8a28-2a04c509aedf","e":"product_visit","d":{"user_id":"816081061","product_id":"230836484","visit_from":"https://shequ.codemao.cn/discover"}}]}},
        #     headers=headers)
        response_like = self.session.post(url=url_like, headers=headers)
        return response_like

    def view_work(self, work_id: str) -> requests.Response:
        response = self.session.get(
            f"https://api.codemao.cn/creation-tools/v1/works/{work_id}"
        )
        return response
        # if response.status_code == 200:
        #     return True
        # else:
        #     logging.error(
        #         f"请求失败，状态码: {response.status_code}, 响应: {response.text[:50]}"
        #     )
        #     return False


class UserInfo(User):
    """封装用户信息修改操作"""

    # 定义用户信息项类型
    UserInfoItem: typing.TypeAlias = typing.Literal[
        "nickname", "sex", "fullname", "description", "birthday", "avatar_url"
    ]

    # 用户信息字段列表
    USER_INFO_FIELDS = [
        "nickname",
        "sex",
        "fullname",
        "description",
        "birthday",
        "avatar_url",
    ]

    def update_user_info(
        self,
        nickname: str = "vnd",
        sex: int = 1,
        fullname: str = "我是奶龙",
        description: str = "vnd_is_not_developer [doge]大号lgz1111",
        birthday: int = 0,
        avatar_url: str = "https://cdn-community.bcmcdn.com/47/community/d2ViXzEwMDFfMTYzMzQ3OTk2XzE2MzM0Nzk5Nl8xNzU2Mzc4MjI0NjE4XzE3NjgwYmFh.jpeg",
    ) -> requests.Response:
        """批量修改用户信息"""
        url = "https://api.codemao.cn/tiger/v3/web/accounts/info"

        data = {
            "nickname": nickname,
            "sex": sex,
            "fullname": fullname,
            "description": description,
            "birthday": birthday,
            "avatar_url": avatar_url,
        }

        response = self.session.patch(url=url, data=dumps(data))
        return response

    def update_user_info_single_field(
        self, item: UserInfoItem, value: typing.Union[int, str]
    ) -> requests.Response:
        """修改单个用户信息字段"""
        # 获取当前用户信息

        url_getinfo = "https://api.codemao.cn/web/users/details"
        response_get = self.session.get(url=url_getinfo)

        if response_get.status_code != 200:
            raise Exception(f"获取用户信息失败: {response_get.status_code}")

        user_data = response_get.json()

        user_data["fullname"] = user_data["real_name"]
        # 构建更新数据，保留其他字段不变
        update_data = {}
        for field in self.USER_INFO_FIELDS:
            if field in user_data:
                update_data[field] = user_data[field]
            else:
                raise ValueError(f"用户信息中缺少字段: {field}")

        # 更新目标字段
        update_data[item] = value

        # 调用批量更新方法
        return self.update_user_info(**update_data)


def detect_file_format(file_path):
    with open(file_path, "rb") as f:
        header = f.read(8).hex().upper()
        # XLS文件头：D0 CF 11 E0 A1 B1 1A E1
        # XLSX文件头：50 4B 03 04
        return header


def login_all_usr(filepath="编程猫野生账号密码.csv") -> list[User]:
    """读取账密文件，批量登录，返回用户列表"""
    with concurrent.futures.ThreadPoolExecutor(max_workers=300) as executor:
        usrlist = []
        with open(filepath, "r", encoding="utf-8") as msglist:
            futures = []
            for line in msglist:
                # print(line)
                # 去掉最后一个字符（换行符）
                msg = line[0:-1].split(",")  # [0:-1]
                if len(msg) < 2:
                    continue
                usr = User()
                usrlist.append(usr)
                futures.append(executor.submit(usr.login, msg[0], msg[1]))

        concurrent.futures.wait(futures)

        for usr in usrlist:
            usr: User
            if not (usr.is_login):
                del usr
        return usrlist


def login_all_ust_xls(
    InputXlsx: str, OutputFile: str | None = None
) -> list[User] | None:
    from openpyxl import load_workbook

    CannotLogin = 0
    if os.path.exists(InputXlsx):
        Sheet = load_workbook(InputXlsx).active
        AllAccount = Sheet.max_row
        # workbook:xlrd.Book = xlrd.open_workbook(InputXlsx)
        # sheet = workbook.sheet_by_index(0)  # 选择第一个工作表
        # AllAccount:int = Sheet.nrows
        # print(sheet.cell_value(0, 0))  # 输出A1单元格值
        # logging.info(f"登录账号共{AllAccount}个")
        UserList = []
        # PasswordList = []
        infolist = []
        try:
            for Row in Sheet.iter_rows(
                min_row=1, min_col=2, max_col=3, values_only=True
            ):
                # for Row in range(4,AllAccount):
                usr = User()
                # username, password = Sheet.cell_value(Row, 2),Sheet.cell_value(Row, 3)
                username, password = Row
                if usr.login(username, password).ok:
                    if OutputFile:
                        userinfo = f"{username},{password}"
                        infolist.append(userinfo)
                    UserList.append(usr)
                else:
                    raise TypeError
                # UserList.append(username)
                # PasswordList.append(password)
            # LoginReponse = GetUserToken(UserList[_], PasswordList[_])
        except TypeError:
            CannotLogin += 1
            # logging.error(
            #     f"请求失败，状态码: {response.status_code}, 响应: {response.text[:50]}")
        logging.warning(
            f"未成功登录数量: {CannotLogin}，占比{CannotLogin / AllAccount}"
        )
        if OutputFile:
            with open(OutputFile, "a") as file:
                # file.write(LoginReponse + "\n")
                file.write("".join(infolist))
        return UserList

    else:
        logging.error(f"找不到输入的Xlsx文件: {InputXlsx}")