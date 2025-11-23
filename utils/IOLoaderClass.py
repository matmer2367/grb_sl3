import json

class IOLoaderClass:
    def set_vars_dict(self, data: dict):
        raise NotImplementedError()
    
    def __dict__(self) -> dict:
        raise NotImplementedError()
    
    def load_from_file(self, path: str):
        with open(path, "r") as f:
            data = json.load(f)
            self.set_vars_dict(data)
    
    def save_to_file(self, path: str):
        data = self.__dict__()
        with open(path, "w") as f:
            json.dump(data, f)