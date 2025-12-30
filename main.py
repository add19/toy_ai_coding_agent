import argparse
import os
import sys
from config import MAX_ITER
from dotenv import load_dotenv
from google import genai
from google.genai import types
from prompts import system_prompt
from call_function import schema_get_files_info
from call_function import schema_get_file_content
from call_function import schema_run_python_file
from call_function import schema_write_file
from functions import function_execute

'''
generates response based on the desired configuration and past messages
'''
def llm_response(config, messages):
    response = client.models.generate_content(
                    model='gemini-2.5-flash', contents=messages,
                    config=config
                )
    return response

# loads the api key as part of the environment variables
load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")

if api_key == None:
    raise Exception("API KEY not found")

client = genai.Client(api_key=api_key)

parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument("user_prompt", type=str, help="User prompt")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
args = parser.parse_args()

# Now we can access `args.user_prompt`
prompt = args.user_prompt
verbose = args.verbose

messages = [types.Content(role="user", parts=[types.Part(text=prompt)])]

available_functions = types.Tool(
    function_declarations=[
        schema_get_files_info,
        schema_get_file_content,
        schema_write_file,
        schema_run_python_file
    ],
)
config = types.GenerateContentConfig(
    tools=[available_functions], system_instruction=system_prompt
)

for _ in range(MAX_ITER):
    response = llm_response(config, messages)
    if response.candidates is None:
        print("Empty list of candidates")
        break
    
    for candidate in response.candidates:
        messages.append(candidate.content)

    if response.usage_metadata == None:
        raise RuntimeError("Response doesn't contain any data due to failed request...")

    if verbose:
        print(f"User prompt: {prompt}")
        print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
        print(f"Response tokens: {response.usage_metadata.candidates_token_count}")        

    if not response.function_calls:
        print("Response:")
        print(response.text)
        break
    
    function_results = []
    for function_call in response.function_calls:
        # print(f"Calling function: {function_call.name}({function_call.args})")
        function_call_result =function_execute.call_function(function_call, verbose)
        result_list = function_call_result.parts
        if result_list is None:
            raise Exception("No response")
        if result_list[0].function_response is None or result_list[0].function_response.response is None:
            raise Exception("None function response")
        function_results.extend(function_call_result.parts)
        if verbose:
            print(f"-> {function_call_result.parts[0].function_response.response}")

    messages.append(types.Content(role="user", parts=function_results))
else:
    print("Agent hit maximum iterations without producing a final response.")
    sys.exit(1)

print(messages)