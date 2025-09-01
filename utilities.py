import random
import uuid

random_accounts = open('accounts.csv', 'r').readlines()
random_wallets = open('wallets.csv', 'r').readlines()


def get_random_account():
    random_number = random.randrange(len(random_accounts) - 1)
    random_account = random_accounts[random_number].replace('\n', '').replace('%0A', '')
    return random_account


def get_random_wallet():
    random_number = random.randrange(len(random_wallets) - 1)
    random_wallet = random_wallets[random_number].replace('\n', '').replace('%0A', '')
    return random_wallet


def wallet_address_generator():
    wallet_id = str(uuid.uuid4())
    test_wallet = "test" + wallet_id[8:].replace("-", "")
    return test_wallet
