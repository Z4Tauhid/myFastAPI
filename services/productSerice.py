def get_all_products():
    return [
         {
            "id": 1,
            "name": "Laptop",
            "price": 1500,
            "in_stock": True,
            "secret_note": "Hidden laptop note"
        },
        {
            "id": 2,
            "name": "Phone",
            "price": 800,
            "in_stock": False,
            "secret_note": "Hidden phone note"
        },
        {
            "id": 3,
            "name": "Monitor",
            "price": 300,
            "in_stock": True,
            "secret_note": "Hidden monitor note"
        }
    ]

def create_product(product):
    return product