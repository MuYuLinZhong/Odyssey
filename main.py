import asyncio
from agent_framework.openai import OpenAIResponsesClient

import asyncio
from agent_framework.openai import OpenAIChatClient

async def explicit_config_example():
    agent = OpenAIChatClient(
        model_id="deepseek-v3.2",
        api_key='',
        base_url="https://dashscope.aliyuncs.com/compatible-mode/v1"
    ).create_agent(
        instructions="You are a helpful assistant, but you only speak chinese",
    )

    result = await agent.run("现在是几点，杭州的气温多少度")
    print(result.text)
    
asyncio.run(explicit_config_example())
