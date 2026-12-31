from itch import parse
from make_random import make_random


#test functions

def test_known_messages():
    data = bytes.fromhex(
        "00 24 41 00 01 00 00 1f 1a ce d9 f0 00 00 00 00 00 00 00 03 e9"
        "42 00 00 01 2c 41 41 50 4c 20 20 20 20 00 1c ea 58"
        "00 17 58 00 01 00 00 1f 1a ce d9 f1 f4 00 00 00 00 00 00 03 e9"
        "00 00 00 64"
        "00 24 41 00 02 00 00 1f 1a ce d9 f0 00 00 00 00 00 00 00 03 ea"
        "53 00 00 00 32 46 20 20 20 20 20 20 20 00 01 e2 08"
    )
    result = parse(data)
    assert(result ==[{'stock': b'AAPL    ', 'is_buy': True, 'shares': 300, 'price': 1895000}, 
                     {'stock': b'F       ', 'is_buy': False, 'shares': 50, 'price': 123400}])

def test_random():
    data_bytes, orders = make_random(1000,1)
    assert(orders == parse(data_bytes))

def test_same_seed():
    assert(make_random(1000,1) == make_random(1000,1))
    assert(make_random(1000,1) != make_random(1000,10))

