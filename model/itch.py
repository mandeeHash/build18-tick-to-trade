def parse(data: bytes) -> list[dict]:
    orders = []
    pos = 0
    
    while (pos < len(data)):
        length = int.from_bytes(data[pos:pos+2], "big")
        order = data[pos+2 : pos+2+length] 
        if (order[0:1] == b"A" or order[0:1] == b"F"):
            is_buy = (order[19:20] == b"B")
            shares = int.from_bytes(order[20:24], "big")
            stock = order[24:32]
            price = int.from_bytes(order[32:36], "big")
            order_dict = {
                    "stock": stock,
                    "is_buy": is_buy,
                    "shares": shares,
                    "price": price
                } 
            orders.append(order_dict) 

        pos = pos + length + 2
    return orders
        
data = bytes.fromhex(
    "00 24 41 00 01 00 00 1f 1a ce d9 f0 00 00 00 00 00 00 00 03 e9"
    "42 00 00 01 2c 41 41 50 4c 20 20 20 20 00 1c ea 58"
    "00 17 58 00 01 00 00 1f 1a ce d9 f1 f4 00 00 00 00 00 00 03 e9"
    "00 00 00 64"
    "00 24 41 00 02 00 00 1f 1a ce d9 f0 00 00 00 00 00 00 00 03 ea"
    "53 00 00 00 32 46 20 20 20 20 20 20 20 00 01 e2 08"
)
print(parse(data))
    
