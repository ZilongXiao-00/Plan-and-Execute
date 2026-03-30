from Executor import Executor
from Planner import Planner
from llm_cli import LLM
import os
from dotenv import load_dotenv

load_dotenv()

class PlanAndSolveAgent:
    def __init__(self, llm_client: LLM):
        """
        初始化智能体，同时创建规划器和执行器实例。
        """
        self.llm_client = llm_client
        self.planner = Planner(self.llm_client)
        self.executor = Executor(self.llm_client)

    def run(self, question: str):
        """
        运行智能体的完整流程:先规划，后执行。
        """
        print(f"\n--- 开始处理问题 ---\n问题: {question}")
        
        # 1. 调用规划器生成计划
        plan = self.planner.plan(question)
        
        # 检查计划是否成功生成
        if not plan:
            print("\n--- 任务终止 --- \n无法生成有效的行动计划。")
            return

        # 2. 调用执行器执行计划
        final_answer = self.executor.execute(question, plan)
        
        print(f"\n--- 任务完成 ---\n最终答案: {final_answer}")

if __name__ == '__main__':
    # 1. 加载环境变量 (API_KEY 等)
    load_dotenv()

    # 2. 初始化 LLM 客户端
    # 假设你的 LLM 类在初始化时会自动从环境变量读取配置
    llm_client = LLM()

    # 3. 创建 PlanAndSolveAgent 实例
    # 注意：Planner 和 Executor 在 __init__ 中会被自动创建
    agent = PlanAndSolveAgent(llm_client=llm_client)

    # 4. 定义一个复杂的、需要多步拆解的问题
    # Plan-and-Solve 擅长处理这种需要“先查 A，再查 B，最后对比”的问题
    question = "对比英伟达 RTX 5090 和 RTX 4090 的核心规格差异，并给出 2026 年的升级建议。"

    print("🚀 [Plan-and-Solve] 智能体启动...")
    
    # 5. 运行智能体
    try:
        agent.run(question)
    except Exception as e:
        print(f"❌ 运行过程中发生错误: {e}")