import requests
def get_response(url, json, header=None, parse=False, r_type="get"):
    """
    Sends a POST request and returns a string with the status or error message.

    Parameters:
        url (str): The URL endpoint to send the POST request to.
        json (dict): The data to be sent in the request body.
        header (dict, optional): The headers for the request.

    Returns:
        str: The response message, including error handling if necessary.
        :param url:
        :param json:
        :param header:
        :param r_type:
        :param parse:
    """
    try:
        if r_type == "post":
            response = requests.post(url=url, json=json, headers=header, timeout=10)
        else:
            response = requests.get(url=url, headers=header, timeout=10)

        response.raise_for_status()

        if parse:
            try:
                return response.json()
            except ValueError:
                return f"Failed to parse response as JSON. Raw response: {response.text}"
        else:
            return "Request Successful"

    except requests.exceptions.HTTPError as e:
        # Try to get the response JSON from the error response, if possible
        try:
            error_json = e.response.json()
            return error_json.get("message", str(e))
        except Exception as e:
            return str(e)

    except requests.exceptions.Timeout as e:
        return f"Request timed out: {e}"
    except requests.exceptions.TooManyRedirects as e:
        return f"Too many redirects: {e}"
    except requests.exceptions.ConnectionError as e:
        return f"Network error: {e}"
    except requests.exceptions.RequestException as e:
        return f"Request failed: {e}"
    except Exception as e:
        return f"An unexpected error occurred: {e}"


class Pixela:
    def __init__(self):
        super().__init__()
        self.username = ""
        self.password = ""
        self.url = "https://pixe.la/v1/users"

    def authenticate_user(self, username, password):
        self.username = username
        self.password = password

        self.header = {"X-USER-TOKEN": self.password}
        json_data = {
            "username": self.username,
            "token": self.password,
            "agreeTermsOfService": "yes",
            "notMinor": "yes"
        }

        response = get_response(url=self.url, json=json_data, header=self.header, r_type="post")
        if "already exist" in response:
            return (f"{response} Click below to visit your account<br>"
                                 f'<a href="https://pixe.la/@{self.username}" style="color: green; font-size: 20px; font-weight: bold; ">https://pixe.la/@{self.username}</a>')
        else:
            print(response)
            return str(response)

    def get_graph_info(self):
        graph_info_url = f"{self.url}/{self.username}/graphs"

        response = get_response(url=graph_info_url, json=None, header=self.header, parse=True, r_type="get")
        try:
            response = response["graphs"]
            return response
        except (KeyError, TypeError):
             "No Graph Found. Create A Graph (Try to login again. It might solve your issue)"

    def select_graph(self, graph_data):
        url = f"{self.url}/users/{self.username}/graphs"

        get_response(url=url, json=graph_data, header=self.header, parse=False, r_type="post")

    def update_graph(self, graph_id, update_data):
        url = f"{self.url}/{self.username}/graphs/{graph_id}"

        response = get_response(url=url, json=update_data, header=self.header, parse=False, r_type="post")
        return response

    def create_graph(self, graph_data):
        url = f"{self.url}/{self.username}/graphs"

        response = get_response(url=url, json=graph_data, header=self.header, parse=False, r_type="post")
        return response
