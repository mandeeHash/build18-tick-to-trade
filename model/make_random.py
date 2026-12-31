import random
from itch import parse

STOCKS = [b"AAPL", b"AAP", b"NVDA", b"GOOG", b"GOOGL", b"AMD", b"GM", b"F"]

def make_random(n: int, seed: int) -> tuple[bytes, list[dict]]:
    rng = random.Random(seed)
    orders = []
    message = b""
    for i in range(n):
        order_type = rng.choice([b"X", b"A", b"F", b"E", b"C"])

        match order_type:
            
            case b"X"|b"E"|b"C": 
                if order_type == b"X":
                    order_data = rng.randbytes(22)
                elif order_type == b"E":
                    order_data = rng.randbytes(30)
                else:
                    order_data = rng.randbytes(35)
                one_message = order_type + order_data
                message = message + len(one_message).to_bytes(2, "big") + one_message
            
            case b"A"|b"F": 
                unused_data = rng.randbytes(18)
                is_buy_bytes = rng.choice([b"B", b"S"])
                shares = rng.randint(1, 10000)
                shares_bytes = shares.to_bytes(4, "big")
                price =  rng.randint(1, 5000000) 
                price_bytes = price.to_bytes(4, "big")
                stock = rng.choice(STOCKS).ljust(8)
                if order_type == b"A": 
                    one_message = order_type + unused_data + is_buy_bytes + shares_bytes +stock + price_bytes
                else: 
                    one_message = order_type + unused_data + is_buy_bytes + shares_bytes +stock + price_bytes + b"GSCO"
                message = message + len(one_message).to_bytes(2, "big") + one_message

        if order_type == b"A" or order_type == b"F": 
            order = {
                "is_buy": is_buy_bytes == b"B",
                "shares": shares,
                "stock": stock,
                "price": price
            }
            orders.append(order)

    return message, orders
        
data, expected = make_random(1000, 1)
print(parse(data) == expected)




        

        