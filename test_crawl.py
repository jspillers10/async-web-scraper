import unittest
from crawl import normalize_url, get_h1_from_html, get_first_paragraph_from_html, get_urls_from_html, extract_page_data

class TestCrawl(unittest.TestCase):
    def test_normalize_url(self):
        input_url = "https://blog.boot.dev/path"
        actual = normalize_url(input_url)
        expected = "blog.boot.dev/path"
        self.assertEqual(actual, expected)

    def test_normalize_url_slash(self):
        input_url = "https://blog.boot.dev/path/"
        actual = normalize_url(input_url)
        expected = "blog.boot.dev/path"
        self.assertEqual(actual, expected)

    def test_normalize_url_capitals(self):
        input_url = "https://BLOG.boot.dev/path"
        actual = normalize_url(input_url)
        expected = "blog.boot.dev/path"
        self.assertEqual(actual, expected)

    def test_normalize_url_http(self):
        input_url = "http://BLOG.boot.dev/path"
        actual = normalize_url(input_url)
        expected = "blog.boot.dev/path"
        self.assertEqual(actual, expected)

    def test_get_h1_from_html(self):
        html = "<html><body><h1>Hello World</h1></body></html>"
        actual = get_h1_from_html(html)
        self.assertEqual(actual, "Hello World")

    def test_get_h1_from_html_no_h1(self):
        html = "<html><body><p>No heading here</p></body></html>"
        actual = get_h1_from_html(html)
        self.assertEqual(actual, "")

    def test_get_h1_from_html_with_nested_tags(self):
        html = "<html><body><h1><span>Nested</span> Content</h1></body></html>"
        actual = get_h1_from_html(html)
        self.assertEqual(actual, "Nested Content")

    def test_get_h1_from_html_returns_first_h1(self):
        html = "<html><body><h1>First</h1><h1>Second</h1></body></html>"
        actual = get_h1_from_html(html)
        self.assertEqual(actual, "First")

    def test_get_first_paragraph_from_html(self):
        html = "<html><body><p>Hello World</p></body></html>"
        actual = get_first_paragraph_from_html(html)
        self.assertEqual(actual, "Hello World")

    def test_get_first_paragraph_from_html_no_p(self):
        html = "<html><body><h1>No paragraph here</h1></body></html>"
        actual = get_first_paragraph_from_html(html)
        self.assertEqual(actual, "")

    def test_get_first_paragraph_from_html_with_nested_tags(self):
        html = "<html><body><p><a href='#'>Link</a> text</p></body></html>"
        actual = get_first_paragraph_from_html(html)
        self.assertEqual(actual, "Link text")

    def test_get_first_paragraph_from_html_returns_first_p(self):
        html = "<html><body><p>First</p><p>Second</p></body></html>"
        actual = get_first_paragraph_from_html(html)
        self.assertEqual(actual, "First")

    def test_get_first_paragraph_from_html_main_priority(self):
        input_body = '''<html><body>
            <p>Outside paragraph.</p>
            <main>
                <p>Main paragraph.</p>
            </main>
        </body></html>'''
        actual = get_first_paragraph_from_html(input_body)
        expected = "Main paragraph."
        self.assertEqual(actual, expected)

    def test_get_urls_from_html_absolute(self):
        input_url = "https://blog.boot.dev"
        input_body = '<html><body><a href="https://blog.boot.dev"><span>Boot.dev</span></a></body></html>'
        actual = get_urls_from_html(input_body, input_url)
        expected = ["https://blog.boot.dev"]
        self.assertEqual(actual, expected)

    def test_get_urls_from_html_relative(self):
        input_url = "https://blog.boot.dev"
        input_body = '<html><body><a href="/about">About</a></body></html>'
        actual = get_urls_from_html(input_body, input_url)
        expected = ["https://blog.boot.dev/about"]
        self.assertEqual(actual, expected)

    def test_get_urls_from_html_multiple(self):
        input_url = "https://blog.boot.dev"
        input_body = '''<html><body>
            <a href="https://blog.boot.dev/one">One</a>
            <a href="https://blog.boot.dev/two">Two</a>
        </body></html>'''
        actual = get_urls_from_html(input_body, input_url)
        expected = ["https://blog.boot.dev/one", "https://blog.boot.dev/two"]
        self.assertEqual(actual, expected)

    def test_get_urls_from_html_no_links(self):
        input_url = "https://blog.boot.dev"
        input_body = "<html><body><p>No links here</p></body></html>"
        actual = get_urls_from_html(input_body, input_url)
        expected = []
        self.assertEqual(actual, expected)

    def test_get_urls_from_html_no_href(self):
        input_url = "https://blog.boot.dev"
        input_body = '<html><body><a>No href</a></body></html>'
        actual = get_urls_from_html(input_body, input_url)
        expected = []
        self.assertEqual(actual, expected)

    def test_extract_page_data_basic(self):
        input_url = "https://blog.boot.dev"
        input_body = '''<html><body>
            <h1>Test Title</h1>
            <p>This is the first paragraph.</p>
            <a href="/link1">Link 1</a>
            <img src="/image1.jpg" alt="Image 1">
        </body></html>'''
        actual = extract_page_data(input_body, input_url)
        expected = {
            "url": "https://blog.boot.dev",
            "h1": "Test Title",
            "first_paragraph": "This is the first paragraph.",
            "outgoing_links": ["https://blog.boot.dev/link1"],
            "image_urls": ["https://blog.boot.dev/image1.jpg"]
        }
        self.assertEqual(actual, expected)

    def test_extract_page_data_empty(self):
        input_url = "https://blog.boot.dev"
        input_body = "<html><body></body></html>"
        actual = extract_page_data(input_body, input_url)
        expected = {
            "url": "https://blog.boot.dev",
            "h1": "",
            "first_paragraph": "",
            "outgoing_links": [],
            "image_urls": []
        }
        self.assertEqual(actual, expected)

    def test_extract_page_data_multiple_images(self):
        input_url = "https://blog.boot.dev"
        input_body = '''<html><body>
            <h1>Gallery</h1>
            <p>Some images below.</p>
            <img src="/img1.png">
            <img src="https://other.com/img2.png">
        </body></html>'''
        actual = extract_page_data(input_body, input_url)
        expected = {
            "url": "https://blog.boot.dev",
            "h1": "Gallery",
            "first_paragraph": "Some images below.",
            "outgoing_links": [],
            "image_urls": ["https://blog.boot.dev/img1.png", "https://other.com/img2.png"]
        }
        self.assertEqual(actual, expected)

    def test_extract_page_data_relative_image(self):
        input_url = "https://blog.boot.dev/posts/my-post"
        input_body = '''<html><body>
            <h1>My Post</h1>
            <p>Hello world.</p>
            <img src="/assets/photo.jpg">
        </body></html>'''
        actual = extract_page_data(input_body, input_url)
        expected = {
            "url": "https://blog.boot.dev/posts/my-post",
            "h1": "My Post",
            "first_paragraph": "Hello world.",
            "outgoing_links": [],
            "image_urls": ["https://blog.boot.dev/assets/photo.jpg"]
        }
        self.assertEqual(actual, expected)

if __name__ == "__main__":
    unittest.main()
