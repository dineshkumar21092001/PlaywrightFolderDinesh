print("MeenachiSokka")
print("Start of Code")
import pytest

@pytest.fixture(scope ="function")
def fun1():
    price=10
    print("Inside fun1")
    yield "price"
    print("After Yield")

def test_fun1(fun1):
    print(fun1.price)
    print("Inside test_fun1")

