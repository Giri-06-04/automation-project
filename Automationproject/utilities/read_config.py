import configparser
config = configparser.RawConfigParser()
config.read("conftest/config.ini")
class ReadConfig:
    @staticmethod
    def get_application_url():
        return config.get("common", "baseURL")

    @staticmethod
    def get_browser():
        return config.get("browser", "browser")

    @staticmethod
    def get_username():
        return config.get("login", "username")

    @staticmethod
    def get_password():
        return config.get("login", "password")

    @staticmethod
    def get_implicit_wait():
        return config.getint("timeouts", "implicit_wait")

    @staticmethod
    def get_explicit_wait():
        return config.getint("timeouts", "explicit_wait")