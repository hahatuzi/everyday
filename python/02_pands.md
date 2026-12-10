model_dump 是 Pydantic V2 中‌将模型实例转换为 Python 字典的核心方法‌，用来把对象数据序列化，方便存数据库、发 API 响应或记日志

```py
from pydantic import BaseModel
class User(BaseModel):
id: int
name: str
user = User(id=1, name="Alice")
user_dict = user.model_dump()
print(user_dict)  # 输出: {'id': 1, 'name': 'Alice'}

# ‌排除敏感字段‌：用 exclude 参数过滤掉密码等不想暴露的字段，支持字段名集合或嵌套规则。
safe_dict = user.model_dump(exclude={"password"})
# 只包含特定字段‌：用 include 参数只输出关心的字段，适合构建精简的 API 响应
partial_dict = user.model_dump(include={"id", "name"})
# ‌使用字段别名‌：如果字段定义了别名（如数据库字段名），加 by_alias=True 确保输出别名而非原始属性名
aliased_dict = user.model_dump(by_alias=True)

```