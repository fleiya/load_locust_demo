from requests import request
from locust import HttpUser, between, task

from url_configs import current_leaderboard, current_user_leaderboard, test_api_host_name, get_user_by_wallet_address, \
    get_user_by_telegram_id, get_referral_code, check_referral_code, user_registration, update_balance

from utilities import get_random_account, get_random_wallet, wallet_address_generator



test_api_host_name = "https://api.example.com/"
current_leaderboard = "api/leaderboard"
current_user_leaderboard = "api/leaderboard/{wallet_address}"
get_user_by_wallet_address = "api/users/{wallet_address}"
get_user_by_telegram_id = "api/users/telegram-id/{id}"
get_referral_code = "api/generate-referral-code/{referral_code}"
check_referral_code = "api/check-referral-code/{referral_code}"
user_registration = "api/register"
update_balance = "api/update-balance"


class WebsiteUser(HttpUser):
    wait_time = between(1, 2)
    host = test_api_host_name

    # @task
    # def index(self):
    #     self.client.get("", headers={
    #         "Content-Type": "application/json",
    #         "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
    #     })
    #
    # @task
    # def get_leaderboards(self):
    #     self.client.get(current_leaderboard, headers={
    #         "Content-Type": "application/json",
    #         "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
    #     })
    #
    # @task
    # def get_user_leaderboard(self):
    #     self.client.get(current_user_leaderboard.format(wallet_address=get_random_account()), headers={
    #         "Content-Type": "application/json",
    #         "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
    #     })
    #
    # @task
    # def get_user_by_wallet_address(self):
    #     self.client.get(get_user_by_wallet_address.format(wallet_address=get_random_wallet()),
    #                     headers={
    #                         "Content-Type": "application/json",
    #                         "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
    #                     })
    #
    # @task
    # def get_user_by_telegramm_id(self):
    #     self.client.get(get_user_by_telegram_id.format(id=get_random_account()),
    #                     headers={
    #                         "Content-Type": "application/json",
    #                         "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
    #                     })
    #
    # @task
    # def get_referral_code(self):
    #     self.client.get(get_referral_code.format(referral_code=get_random_wallet()),
    #                     headers={
    #                         "Content-Type": "application/json",
    #                         "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
    #                     })
    #
    # @task
    # def generate_referral_code(self):
    #     code = request(method="GET", url=self.host + get_referral_code.format(referral_code=get_random_wallet()),
    #                    headers={
    #                        "Content-Type": "application/json",
    #                        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"})
    #     code = str(code.json()['code'])
    #     self.client.get(check_referral_code.format(referral_code=code),
    #                     headers={
    #                         "Content-Type": "application/json",
    #                         "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
    #                     })

    # POST API requests
    @task
    def user_registration(self):
        self.client.post(user_registration,
                         headers={
                             "Content-Type": "application/json",
                             "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, "
                                           "like Gecko) Chrome/91.0.4472.124 Safari/537.36"
                         },
                         json={"id_telegram": wallet_address_generator()})

    # @task
    # def update_balance(self):
    #     test_wallet = request(method="POST", url=self.host + user_registration,
    #                           headers={
    #                               "Content-Type": "application/json",
    #                               "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"},
    #                           json={"wallet_address": wallet_address_generator()})
    #
    #     print(test_wallet.json())
    #     test_wallet = str(test_wallet.json()['wallet_address'])
    #     self.client.post(update_balance,
    #                      headers={
    #                          "Content-Type": "application/json",
    #                          "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
    #                      },
    #                      json={"wallet_address": test_wallet, "score": 777})

    # POST / api / set - wallet - address
    #
    # Request
    # JSON:
    # wallet_address | required
    # id_telegram | required(edited)
