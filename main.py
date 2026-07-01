import argparse
import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types
from prompts import system_prompt
from call_function import available_functions, call_function

load_dotenv()

def generate_content(client, message):
    return client.models.generate_content(
        model='gemini-2.5-flash', 
        contents=message,
        config=types.GenerateContentConfig(
            tools=[available_functions],
            system_instruction=system_prompt, 
            temperature=0
        )
    )
    
def main():
    parser = argparse.ArgumentParser(description="AI Agent Chatbot")
    parser.add_argument("user_prompt", type=str, help="The prompt to send to Gemini")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    
    args = parser.parse_args()

    api_key = os.environ.get("GEMINI_API_KEY")

    if api_key  is None:
        raise RuntimeError("GEMINI_API_KEY environment variable not found!")

    client = genai.Client(api_key=api_key)

    messages: list[types.Content] = [
        types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]
    
    max_iterations = 20
    for iteration in range(max_iterations):
        response = generate_content(client,messages)

        if response.usage_metadata is None: 
            raise RuntimeError("Failed to retrieve usage metadata from Gemini API.")
        
        if response.candidates:
            for candidate in response.candidates:
                if candidate.content:
                    messages.append(candidate.content)
        if not response.function_calls:
            print(response.text)
            break
        
        
        if args.verbose:
            print(f"User prompt: {args.user_prompt}")
            print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
            print(f"Response tokens: {response.usage_metadata.candidates_token_count}")
    
        function_results = []
        
        for function_call in response.function_calls:
            function_call_result = call_function(function_call, verbose=args.verbose)
            
            if not function_call_result.parts:
                raise Exception("Function call result parts list is empty!")
            
            if function_call_result.parts[0].function_response is None:
                raise Exception("function_response object is None!")
                
            if function_call_result.parts[0].function_response.response is None:
                raise Exception("Function response field is None!")
            
            function_results.append(function_call_result.parts[0])
            
            if args.verbose:
                print(f"-> {function_call_result.parts[0].function_response.response}")
        messages.append(types.Content(role="user", parts=function_results))
    else:
        print("Error: Max iterations reached without a final response.")
        sys.exit(1)

if __name__ == "__main__":
    main()
