from app.extensions import Marshmallow
from app.models.cart import Cart

ma = Marshmallow()

class CartSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = Cart
        load_instance = True    # 역직렬화 (JSON(프론트) -> 객체(백엔드))
        include_fk = True  