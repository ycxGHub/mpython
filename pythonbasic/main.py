import requests
import util

headers = {
    "Content-Type": "application/json",
    "Authorization": "rpa_K05X0B4NH3WU0EHZC5VJMKKO4IOR342ZJE8J5OX217qpxi"
}
job_id = "ygtmry548yyiwn"
config = util.load_config()
data = {"input": config}


def make_request(data):
    response = requests.post(
        f'https://api.runpod.ai/v2/{job_id}/run', headers=headers, json=data)
    match (response.status_code, response):
        case 200, response:
            print(response.text)
        case _:
            pass
