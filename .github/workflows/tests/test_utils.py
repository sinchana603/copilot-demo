from text_utils import count_words

def test_count_words():
    assert count_words("Hello world") == 2
    assert count_words("") == 0
    assert count_words("One more test case") == 4
