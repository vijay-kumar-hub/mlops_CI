import pytest

def square(n):
  return n**2

def test_square():
  assert square(2)==4 ,"test failed: square of 2 is 4"

def test_invalid():
  with pytest.raises(TypeError):
    square("string")