# test_api_host_name = 'https://admin.prodtest1.space/'
test_api_host_name = 'https://api.example.com/'  

# List of API endpoints

current_user_leaderboard = 'api/leaderboard/{wallet_address}'  # GET method
current_leaderboard = 'api/leaders'  # GET leaderboard

get_user_by_wallet_address = 'api/users/{wallet_address}'  # GET
get_user_by_telegram_id = 'api/users/telegram-id/{id}'  # GET

get_referral_code = 'api/generate-referral-code/{referral_code}'  # GET

check_referral_code = 'api/check-referral-code/{referral_code}'  # GET

# user_registration = 'api/users'  # POST
user_registration = 'register'  # POST
update_balance = 'api/update-balance'  # POST
set_activity = '/api/set-activity'  # POST
set_wallet_address = '/api/set-wallet-address'  # POST

