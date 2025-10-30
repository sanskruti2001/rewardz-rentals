import requests

def fetch_book_details_from_openlibrary(title):
    """
    Fetch book details (author, number_of_pages) from OpenLibrary API using the title.
    """
    url = f"https://openlibrary.org/search.json?title={title}"
    response = requests.get(url)

    if response.status_code == 200:
        data = response.json()
        if data['docs']:
            book_data = data['docs'][0]  # take first match
            number_of_pages = (
                book_data.get('number_of_pages_median')
                or book_data.get('number_of_pages')
                or 100  # default fallback
            )
            author = ', '.join(book_data.get('author_name', []))
            return {
                'title': title,
                'author': author,
                'number_of_pages': number_of_pages
            }
    return None
