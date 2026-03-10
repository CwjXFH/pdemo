from abc import ABC
from typing import Protocol, TypeVar, runtime_checkable

# T和Any的异同点就是都可以表示任意类型，但T指定类型后，类型就固定了
T = TypeVar("T")

print(T.__name__)


class Drawable(Protocol):
    def draw(self) -> None: ...


def render(shape: Drawable) -> None:
    shape.draw()


# 泛型协议
@runtime_checkable
class Repository[T](Protocol):
    def get(self, rid: str) -> T | None: ...

    def save(self, entity: T) -> None: ...


class Box[T](ABC):
    def __init__(self, val: T):
        self.val = val

    def get(self) -> T:
        return self.val


b = Box[int](100)
print(b.get())
c = Box[str]("abc")
print(c.get())
