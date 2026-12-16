import copy
from dataclasses import dataclass, field

@dataclass
class ServerConfig:
    env: str
    cpu_cores: int
    installed_packages: list[str] = field(default_factory=list)

    def clone(self) -> "ServerConfig":
        return copy.deepcopy(self)


base_server = ServerConfig(env="production", cpu_cores=8, installed_packages=["nginx", "docker", "python3.12"])

ai_server = base_server.clone()
ai_server.cpu_cores = 32
ai_server.installed_packages.append("pytorch")

print("原版範本：", base_server)
print("複製微調：", ai_server)