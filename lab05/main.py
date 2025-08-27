import sys
import json

import requests

from utils import csv_output, API_KEY, MOVIES_URL, TV_URL


trending_type, time_period, result_format = sys.argv[1:]


headers:dict[str, str] = {'Authorization':'Bearer '+API_KEY}


if trending_type == 'movies':
    response = requests.get(MOVIES_URL+time_period, headers=headers)
    response_list = [{'title':item['title'], 'rating':item['vote_average']} for item in response.json()['results']]
    response_list = sorted(response_list, key=lambda entry:entry['rating'], reverse=True)

    if result_format == 'csv':
        csv_output(response_list)
    if result_format == 'json':
        json.dump(response_list, sys.stdout)

if trending_type == 'tv':
    response = requests.get(TV_URL+time_period, headers=headers)
    response_list = [{'title':item['name'], 'rating':item['vote_average']} for item in response.json()['results']]
    response_list = sorted(response_list, key=lambda entry:entry['rating'], reverse=True)

    if result_format == 'csv':
        csv_output(response_list)
    if result_format == 'json':
        json.dump(response_list, sys.stdout)

if trending_type == 'all':
    movies_response = requests.get(MOVIES_URL+time_period, headers=headers)
    movies_response_list = [{'title':item['title'], 'rating':item['vote_average']} for item in movies_response.json()['results']]
    movies_response_list = sorted(movies_response_list, key=lambda entry:entry['rating'], reverse=True)

    tv_response = requests.get(TV_URL+time_period, headers=headers)
    tv_response_list = [{'title':item['name'], 'rating':item['vote_average']} for item in tv_response.json()['results']]
    tv_response_list = sorted(tv_response_list, key=lambda entry:entry['rating'], reverse=True)

    if result_format == 'csv':
        print('Trending movies:')
        csv_output(movies_response_list)
        print('\nTrending tv shows')
        csv_output(tv_response_list)
    if result_format == 'json':
        print('Trending movies:')
        json.dump(movies_response_list, sys.stdout)
        print('\nTrending tv shows')
        json.dump(tv_response_list, sys.stdout)
