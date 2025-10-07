import requests

def fetch_description(book_title, author=""):
    query = f"{book_title} {author}"
    url = f"https://www.googleapis.com/books/v1/volumes?q={query}"
    response = requests.get(url)
    data = response.json()
    
    try:
        return data['items'][0]['volumeInfo'].get('description', 'No description found.')
    except:
        return "No description found."


