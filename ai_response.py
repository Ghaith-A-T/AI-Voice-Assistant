import cohere
from config import COHERE_API_KEY, MODEL_NAME

co = cohere.ClientV2(api_key=COHERE_API_KEY)


def generate_response(user_text):
    try:
        response = co.chat(
            model=MODEL_NAME,
            messages=[
                {
                    "role": "user",
                    "content": user_text
                }
            ]
        )

        reply = response.message.content[0].text

        print("\n🤖 AI Response:")
        print(reply)

        return reply

    except Exception as e:
        print("❌ Error:")
        print(e)
        return None


if __name__ == "__main__":
    text = input("Enter your message: ")
    generate_response(text)