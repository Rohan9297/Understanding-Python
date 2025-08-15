# encapsualtion:-hiding the data
class ConfigurationManager:
    def __init__(self):
        self.__settings = {}  # Private dictionary to store settings

    def set_config(self, key, value):
        self.__settings[key] = value
        print(f"Set configuration: {key} = {value}")

    def get_config(self, key):
        return self.__settings.get(key, "Setting not found")

    def list_configs(self):
        return self.__settings.copy()

    def delete_config(self, key):
        if key in self.__settings:
            del self.__settings[key]
            print(f"Deleted configuration: {key}")
        else:
            print(f"Configuration {key} does not exist.")

# Usage
config = ConfigurationManager()
config.set_config("database_host", "localhost")
config.set_config("max_connections", 100)
print(config.get_config("database_host"))
print(config.list_configs())
config.delete_config("max_connections")
