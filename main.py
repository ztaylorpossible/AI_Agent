import os
import sys
import argparse
from dotenv import load_dotenv
from google import genai
from google.genai import types
from prompts import system_prompt
from call_function import available_functions, call_function

def main():
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    if api_key == None:
        raise RuntimeError("Gemini API Key was not found")

    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

    client = genai.Client(api_key=api_key)
    model = 'gemini-2.5-flash'
    finished = False

    for _ in range(20):
        response = client.models.generate_content(
            model=model,
            contents=messages,
            config=types.GenerateContentConfig(
                tools=[available_functions], system_instruction=system_prompt, temperature=0
            )
        )

        if response.candidates:
            for i in range(0, len(response.candidates)):
                candidate = response.candidates[i]
                if candidate.content != None:
                    messages.append(candidate.content)

        metadata = response.usage_metadata

        if args.verbose:
            print(f"User prompt: {args.user_prompt}")
            if metadata != None:
                print(f"Prompt tokens: {metadata.prompt_token_count}")
                print(f"Response tokens: {metadata.candidates_token_count}")
            else:
                raise RuntimeError("No response metadata, possible failed request")

        if response.function_calls:
            function_responses = []
            for call in response.function_calls:
                print(f"Calling function: {call.name}({call.args})")
                function_call_result = call_function(call, args.verbose)
                if function_call_result.parts == None or len(function_call_result.parts) == 0:
                    raise Exception(f"Result of function {call.name} has empty 'parts' list")
                function_response = function_call_result.parts[0].function_response
                if function_response == None:
                    raise Exception(f"Empty function response in part for function {call.name}")
                if function_response.response == None:
                    raise Exception(f"Empty response in function response in part for function {call.name}")
                function_responses.append(function_call_result.parts[0])
                if args.verbose:
                    print(f"-> {function_response.response}")
            messages.append(types.Content(role="user", parts=function_responses))
        else:
            print(response.text)
            finished = True
            break

    if not finished:
        print("Model reached looping limit. Terminating process.")
        sys.exit(1)

if __name__ == "__main__":
    main()
