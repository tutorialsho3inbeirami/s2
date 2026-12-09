import pytest
from s2.main import say_hello
def test_say_hello():
    assert say_hello() == "Hello, World!"