# Coupon Manager Task
# Implemented task from fan-dev branch

class CouponManager:
    def __init__(self):
        self.coupons = []
    
    def add_coupon(self, coupon):
        self.coupons.append(coupon)
    
    def list_coupons(self):
        return self.coupons
