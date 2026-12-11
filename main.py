from dotenv import load_dotenv
from langchain.chat_models import init_chat_model

load_dotenv()  # Load environment variables from .env file


MODEL_NAME = "gpt-4o"

def main():
    llm = init_chat_model(model=MODEL_NAME,model_provider="openai", temperature=0)
    response = llm.invoke("Introduce yourself as CloudDetective AI in one sentence")

    print(response.content)



if __name__ == "__main__":
    main()