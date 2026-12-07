name: str = "Aswin Subhash"
age: int = 27
height: float = 172.5
is_employed: bool = True

# def greet(name:str, age: int) -> str:
#     return f"My name is {name} and I'm {age} old"


def introduce(name: str, age: int, height: float, is_employed: bool = False) -> str:
    status = "Employed" if is_employed else "Unemployed"
    return f"My name is {name}, {age} year old with height of {height} and I'm {status}"


print(introduce(name=name, age=age, height=height, is_employed=is_employed))
print(introduce(name, 30, height))


