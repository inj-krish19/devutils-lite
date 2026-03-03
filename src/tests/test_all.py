from devutils_lite import validate_email, slugify, chunk_list


def test_validate_email():
    assert validate_email("test@example.com")
    assert not validate_email("invalid-email")


def test_slugify():
    assert slugify("Hello World!") == "hello-world"


def test_chunk_list():
    result = chunk_list([1, 2, 3, 4], 2)
    assert result == [[1, 2], [3, 4]]