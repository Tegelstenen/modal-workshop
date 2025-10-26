import modal

image = modal.Image.debian_slim().pip_install("fastapi[standard]")

app = modal.App(name="example-basic-web", image=image)


@app.function(image=image)
@modal.concurrent(max_inputs=100)
@modal.asgi_app()
def fastapi_app():
    from fastapi import FastAPI, Request    
    from pydantic import BaseModel
    
    class GoodbyeRequest(BaseModel):
        name: str

    web_app = FastAPI()

    @web_app.get("/hello")
    async def hello():
        return "Hello world!"
    
    @web_app.get("/greet")
    async def greet(user: str) -> str:
        return f"Hello {user}!"
    
    @web_app.post("/goodbye")
    def goodbye(req: GoodbyeRequest) -> str:
        return f"Goodbye {req.name}!"

    return web_app