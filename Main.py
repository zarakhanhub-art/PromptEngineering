from Groq import generate_response
def prompt_engineering():
    print("Welcome to the Prompt Engineering Demo!")
    vague=input("Enter a vague prompt: ")
    print("\nGenerating response using Groq...")
    response = generate_response(vague)
    print(f"Response: {response}")
    specific=input("\nNow enter a more specific prompt: ")
    print("\nGenerating response using Groq...")    
    response = generate_response(specific)
    print(f"Response: {response}")
    contextual=input("\nFinally, enter a prompt with additional context: ")
    print("\nGenerating response using Groq...")        
    response = generate_response(contextual)
    print(f"Response: {response}")  
if __name__ == "__main__":

    prompt_engineering()