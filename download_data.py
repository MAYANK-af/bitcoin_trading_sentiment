import os
import requests

def download_file_from_google_drive(id, destination):
    URL = "https://docs.google.com/uc?export=download"

    session = requests.Session()

    response = session.get(URL, params={'id': id}, stream=True)
    token = get_confirm_token(response)

    if token:
        params = {'id': id, 'confirm': token}
        response = session.get(URL, params=params, stream=True)

    save_response_content(response, destination)    

def get_confirm_token(response):
    for key, value in response.cookies.items():
        if key.startswith('download_warning'):
            return value

    return None

def save_response_content(response, destination):
    CHUNK_SIZE = 32768

    with open(destination, "wb") as f:
        for chunk in response.iter_content(CHUNK_SIZE):
            if chunk: # filter out keep-alive new chunks
                f.write(chunk)

if __name__ == "__main__":
    # Historical Data ID: 1IAfLZwu6rJzyWKgBToqwSmmVYU6VbjVs
    # Fear Greed Index ID: 1PgQC0tO8XN-wqkNyghWc_-mnrYv_nhSf
    
    print("Downloading Historical Data...")
    download_file_from_google_drive('1IAfLZwu6rJzyWKgBToqwSmmVYU6VbjVs', 'historical_trader_data.csv')
    print("Historical Data downloaded.")
    
    print("Downloading Fear Greed Index...")
    download_file_from_google_drive('1PgQC0tO8XN-wqkNyghWc_-mnrYv_nhSf', 'fear_greed_index.csv')
    print("Fear Greed Index downloaded.")
