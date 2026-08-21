import requests

def test_shuffle():
    url = "http://flask-app:5000/shuffle"
    input_data = {'data': [1, 2, 3, 4, 5]}
    response = requests.post(url, json=input_data)
    assert response.status_code == 200
    json_data = response.json()
    original_list = json_data['original list']
    shuffled_list = json_data['shuffled list']
    assert original_list == input_data['data'], "Original list does not match input data."
    assert original_list != shuffled_list, "Shuffled list is the same as the original list."
    assert sorted(original_list) == sorted(shuffled_list), "Shuffled list does not contain the same elements as the original list."