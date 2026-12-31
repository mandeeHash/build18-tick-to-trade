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



    
