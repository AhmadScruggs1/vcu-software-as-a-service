import requests
import os
from dotenv import load_dotenv
import time

#load_env file
load_dotenv()

#Get the token from the env file
TOKEN = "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"

#GitHub API endpoint
API_URL = "https://api.github.com"

#Authentication header
headers = {
    "Authorization" : f"token {TOKEN}"
}
#Get top repositories

def get_top_repositories():
    url = f'{API_URL}/search/repositories'
    params = {
        'q': 'stars:>0',  # Query for repositories with more than 0 stars
        'sort': 'stars',
        'order': 'desc',
        'per_page': 10  # Get top 10 repositories
    }
    response = requests.get(url, headers=headers, params=params)

    if response.status_code == 403:
        print("Rate limit exceeded. Waiting for 10 minutes.")
        time.sleep(600)  # Wait for 10 minutes
        return get_top_repositories()  # Retry

    response.raise_for_status()
    return response.json().get('items', [])

#Function to get any issues
def get_recent_bug_issue(repo_full_name):
    url = f'{API_URL}/repos/{repo_full_name}/issues'
    params = {'state': 'open', 'labels': 'bug', 'sort': 'created', 'direction': 'desc'}
    response = requests.get(url, headers=headers, params=params)

    if response.status_code == 403:
        print("Rate limit exceeded. Waiting for 10 minutes.")
        time.sleep(600)  # Wait for 10 minutes
        return get_recent_bug_issue(repo_full_name)  # Retry

    response.raise_for_status()
    issues = response.json()
    if issues:
        return issues[0].get('body', 'none')
    return 'none'


#Main logic
def main():
    repos = get_top_repositories()
    top_repos = repos[:10]  # Limit to top 10

    for repo in top_repos:
        repo_name = repo['full_name']
        stars = repo['stargazers_count']
        print(f"{repo_name}, {stars}")

        issue_text = get_recent_bug_issue(repo_name)
        print("Bug Issue:")
        print(issue_text)
        print("-" * 50)

if __name__ == '__main__':
    main()