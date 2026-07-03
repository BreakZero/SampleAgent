from openai import OpenAI

class OpenAICompatibleClient:
    """
    一个用于调用 OpenAI Responses API 的客户端。
    """
    def __init__(self, model: str, api_key: str):
        self.model = model
        self.client = OpenAI(api_key=api_key)

    def generate(self, prompt: str, system_prompt: str) -> str:
        """调用LLM API来生成回应。"""
        print("正在调用大语言模型...")
        try:
            response = self.client.responses.create(
                model=self.model,
                instructions=system_prompt,
                input=prompt,
            )
            answer = response.output_text
            print("大语言模型响应成功。")
            return answer
        except Exception as e:
            print(f"调用LLM API时发生错误: {e}")
            return "错误:调用语言模型服务时出错。"
