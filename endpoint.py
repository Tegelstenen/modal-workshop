import modal

image = modal.Image.debian_slim().pip_install()
app = modal.App(name="example-basic-web", image=image)


@app.function()
@modal.fastapi_endpoint()
def hello():
    return "Hello world!"


# @app.function()
# @modal.fastapi_endpoint(docs=True)
# def greet() -> :
    # return f"Hello {user}!"
    
# @app.function()
# @modal.fastapi_endpoint(, docs=True)
# def goodbye(data: dict) -> str:
#     name = data.get("name") or "world"
#     return f"Goodbye {name}!"