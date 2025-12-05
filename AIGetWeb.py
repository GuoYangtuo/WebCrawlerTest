import asyncio, requests
from crawl4ai import *

def call_deepseek(prompt, system_prompt="你是一个AI助手，请根据用户的问题给出回答"):
    
    api_key = "sk-48d5645fd30347fe905e51c2d431113f"
    url = "https://api.deepseek.com/v1/chat/completions"
    
    # 请求头
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }
    
    # 请求体
    data = {
        "model": "deepseek-chat",
        "messages": [
            { 
                "role": "system", 
                "content": system_prompt
            },
            {
                "role": "user",
                "content": prompt
            }          
        ],
        "stream": False  # 非流式输出
    }
    
    # 发送请求
    try:
        response = requests.post(url, headers=headers, json=data, timeout=60)
        response.raise_for_status()  # 如果状态码不是 200，会抛出异常
        
        result = response.json()
        return result
    except requests.exceptions.RequestException as e:
        print(f"请求失败: {str(e)}")
        if hasattr(e, 'response') and e.response is not None:
            print(f"响应内容: {e.response.text}")
        raise

async def main(university_name):
    async with AsyncWebCrawler() as crawler:
        result = await crawler.arun(
            url=f"https://daxue.hao86.com/{university_name}/",
        )
        result_text = result.markdown.split("国内外大学信息查询")[1].split("专业分数线")[0]
        
        #保存原始数据到md文件
        with open(f"{university_name}_original.md", "w", encoding="utf-8") as f:
            f.write(result_text)
        
        system_prompt = """角色设定：
你是一名信息结构化和知识库开发的专家,请始终保持专业态度。你的任务是将markdown数据整理为适合LLM驱动的 RAG 知识库的结构化、易读格式。 

任务要求：

1. 内容解析 
    - 识别 markdown 数据中的关键内容和主要结构。
2. 结构化整理
    - 以清晰的标题和分层逻辑组织信息，使其易于检索和理解。 
    - 保留所有可能对回答用户查询有价值的细节。 
3. 创建 FAQ （如适用） 
    - 根据内容提炼出常见问题，并提供清晰、直接的解答。 
4. 提升可读性 
    - 采用项目符号、编号列表、段落分隔等格式优化排版，使内容更直观。
5. 优化输出 
    - 严格去除 AI 生成的附加说明，仅保留清理后的核心数据。 

响应规则： 

1.完整性:确保所有相关信息完整保留,避免丢失对搜索和理解有价值的内容。 
2.精准性: FAQ需紧密围绕内容,确保清晰、简洁且符合用户需求。 
3.结构优化：确保最终输出便于分块存储、向量化处理，并支持高效检索。"""
        user_prompt = "数据输入：\n<markdown>"+result_text+"</markdown>"
        
        deepseek_result = call_deepseek(user_prompt, system_prompt)
        print(deepseek_result["choices"][0]["message"]["content"])

        #保存到md文件
        with open(f"{university_name}.md", "w", encoding="utf-8") as f:
            f.write(deepseek_result["choices"][0]["message"]["content"])

if __name__ == "__main__":
    asyncio.run(main("北京林业大学"))
    