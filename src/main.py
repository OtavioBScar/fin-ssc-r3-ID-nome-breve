from dotenv import load_dotenv
import os

class Main:
    def __init__(self):
        load_dotenv() 
        self.assets_path = os.getenv("ASSETS_PATH")

    def run(self):
        print("App está rodando!")
        print(f"Caminho para a pasta assets: {self.assets_path}")

if __name__ == "__main__":
    app = Main()
    app.run()
    
