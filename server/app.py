from openenv.core.env_server.http_server import create_app

from .my_env_environment import MyEnvironment
from models import MyAction, MyObservation

app = create_app(
    MyEnvironment,
    MyAction,
    MyObservation,
    env_name="my_env",
    max_concurrent_envs=1,
)

def main():
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

if __name__ == "__main__":
    main()