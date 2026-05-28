import asyncio
import json
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.genai import types
from app.agent import root_agent

async def run_f1_test(query: str):
    session_service = InMemorySessionService()
    user_id = "test_user"
    session_id = "test_session"
    await session_service.create_session(app_name="f1_expert_app", user_id=user_id, session_id=session_id)
    
    runner = Runner(agent=root_agent, app_name="f1_expert_app", session_service=session_service)
    
    print(f"\n{'='*80}")
    print(f"QUESTION: {query}")
    print(f"{'='*80}")
    
    new_message = types.Content(role="user", parts=[types.Part.from_text(text=query)])
    
    async for event in runner.run_async(user_id=user_id, session_id=session_id, new_message=new_message):
        # Capture Tool Calls (SQL)
        if event.content and event.content.parts:
            for part in event.content.parts:
                # Check for function call
                if hasattr(part, 'function_call') and part.function_call:
                    print(f"\n[AGENT GENERATED SQL]:")
                    print(f"---")
                    args = part.function_call.args
                    if args and 'sql_query' in args:
                        print(args['sql_query'])
                    else:
                        print(json.dumps(args, indent=2))
                    print(f"---")
        
        # Capture Final Response
        if event.is_final_response():
            print(f"\n[EXPERT ANALYST RESPONSE]:")
            print(event.content.parts[0].text)

async def main():
    questions = [
        "Which constructor has the most wins in Formula One history? Provide the count.",
        "Who are the top 5 drivers with the highest number of career pole positions?",
        "What is the largest number of pit stops recorded in a single race in our dataset, and which race was it?",
        "Which driver won a Grand Prix starting from the lowest grid position? Name the driver, the race, and the grid slot.",
        "Compare the average points per race for Lewis Hamilton and Max Verstappen across their careers."
    ]
    
    for q in questions:
        await run_f1_test(q)

if __name__ == "__main__":
    asyncio.run(main())
