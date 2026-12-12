from app.repo.cart_repo import CartRepository
from app.repo.cartitem_repo import CartItemRepository
from app.schema.cart_schema import CreateCart


class CartService:
    def __init__(self, cartrepo:CartRepository, cart_item_repo : CartItemRepository):
        self.cart_repo: CartRepository =cartrepo
        self.cartitem_repo: CartItemRepository=cart_item_repo
        
    def create_cart(self,create_cart:CreateCart):
        return self.cart_repo.create_cart_repo(create_cart)
    
    def get_cart_by_id(self,cart_id:int):
        return self.cart_repo.create_cart_repo(cart_id)
    
    def get_cart_by_user_id(self,user_id:int):
        return self.cart_repo.create_cart_repo(user_id)
    
    
def get_total_bill(self, user_id: int):
    cart_items = self.cart_repository.get_cart_items_by_user_id(
        user_id
    )
    if not cart_items:
        return {
            "message": "Cart is empty",
            "items": [],
            "total_bill": 0
        }
    total_bill = 0
    items = []
    for item in cart_items:
        food = item.food
        subtotal = food.price * item.quantity
        total_bill += subtotal
        items.append({
            "food_name": food.name,
            "price": food.price,
            "quantity": item.quantity,
            "subtotal": subtotal
        })
    return {
        "items": items,
        "total_bill": total_bill
    }
