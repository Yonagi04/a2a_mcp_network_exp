import asyncio
from uuid import uuid4
from a2a.client import A2ACardResolver
from a2a.types import (
    AgentCard,
)
import asyncclick as click
import httpx
import time
from typing import List

from utilities.a2a.agent_connect import AgentConnector
from utilities.common.network_logger import network_logger


async def run_multi_thread_test(agent: str, session_id: str, num_threads: int, prompt: str) -> list[dict]:
    """
    并发发送多个请求并收集结果
    返回: [{"thread_id": int, "success": bool, "latency": float, "response": str}, ...]
    """
    # 1. 获取 Agent Card（一次性，避免重复请求）
    async with httpx.AsyncClient(timeout=300.0) as httpx_client:
        resolver = A2ACardResolver(base_url=agent.rstrip('/'), httpx_client=httpx_client)
        card = await resolver.get_agent_card()
    connector = AgentConnector(card)

    # 2. 定义单个线程的请求任务
    async def send_request(thread_id: int) -> dict:
        request_id = f"load-test-t{thread_id}-{uuid4().hex[:8]}"
        log_entry = network_logger.log_a2a_request(
            source=f"client-{thread_id}",
            destination=card.name,
            request_id=request_id,
            message=prompt,
            request_data={"session_id": session_id, "thread_id": thread_id}
        )

        start = time.time()
        success = True
        response = None
        error_msg = None

        try:
            response = await connector.send_task(message=prompt, session_id=session_id)
        except Exception as e:
            success = False
            error_msg = str(e)
            response = f"Error: {str(e)}"

        latency = time.time() - start

        network_logger.log_a2a_response(
            entry=log_entry,
            response_time_seconds=latency,
            success=success,
            result=response[:500] if response else None,
            error=error_msg
        )

        return {
            "thread_id": thread_id,
            "success": success,
            "latency": latency,
            "response": response,
            "error": error_msg
        }

    # 3. 使用 asyncio.gather() 并发执行所有请求
    tasks = [send_request(i) for i in range(num_threads)]
    results = await asyncio.gather(*tasks, return_exceptions=True)

    # 4. 处理异常结果
    processed_results = []
    for i, result in enumerate(results):
        if isinstance(result, Exception):
            processed_results.append({
                "thread_id": i,
                "success": False,
                "latency": 0,
                "response": None,
                "error": str(result)
            })
        else:
            processed_results.append(result)

    return processed_results


def print_test_summary(results: list[dict], total_time: float):
    """输出测试结果汇总"""
    successes = [r for r in results if r.get("success")]
    failures = [r for r in results if not r.get("success")]
    latencies = [r["latency"] for r in successes]

    print("\n" + "=" * 60)
    print("              LOAD TEST RESULTS")
    print("=" * 60)
    print(f"Total Requests:     {len(results)}")
    print(f"Successful:         {len(successes)}")
    print(f"Failed:            {len(failures)}")
    if results:
        print(f"Success Rate:      {len(successes)/len(results)*100:.1f}%")
    print(f"Total Time:        {total_time:.3f}s")
    if total_time > 0:
        print(f"Requests/sec:      {len(results)/total_time:.2f}")

    if latencies:
        print("-" * 60)
        print("              LATENCY STATISTICS")
        print("-" * 60)
        print(f"Avg Latency:       {sum(latencies)/len(latencies):.3f}s")
        print(f"Min Latency:       {min(latencies):.3f}s")
        print(f"Max Latency:       {max(latencies):.3f}s")
        sorted_latencies = sorted(latencies)
        p50_idx = len(sorted_latencies)//2
        p95_idx = int(len(sorted_latencies)*0.95)
        p99_idx = int(len(sorted_latencies)*0.99)
        if p50_idx < len(sorted_latencies):
            print(f"P50 Latency:       {sorted_latencies[p50_idx]:.3f}s")
        if p95_idx < len(sorted_latencies):
            print(f"P95 Latency:       {sorted_latencies[p95_idx]:.3f}s")
        if p99_idx < len(sorted_latencies):
            print(f"P99 Latency:       {sorted_latencies[p99_idx]:.3f}s")

    print("=" * 60)

    # 输出每个线程的详细结果
    print("\n              THREAD RESULTS")
    print("-" * 60)
    for r in results:
        status = "SUCCESS" if r["success"] else "FAILED"
        resp_preview = str(r['response'])[:40] if r['response'] else r.get('error', 'N/A')
        print(f"Thread {r['thread_id']:2d}: [{status}] Latency: {r['latency']:.3f}s | {resp_preview}...")


@click.command()
@click.option("--agent", default="http://127.0.0.1:10001", help="Base URL of the A2A agent server")
@click.option("--session", default=0, help="Session ID (use 0 to generate a new one)")
@click.option("--mode", default="single", type=click.Choice(["single", "multi"]), help="Test mode: single or multi-threaded")
@click.option("--threads", default=1, help="Number of concurrent requests (only for multi mode)")
async def cli(agent: str, session: str, mode: str, threads: int):
    """
    CLI to send user messages to an A2A agent using an A2A client
    and display the responses. Supports single-threaded interactive mode
    or multi-threaded load testing mode.
    """

    session_id = uuid4().hex if str(session) == "0" else session

    # 单线程交互模式
    if mode == "single":
        while True:
            prompt = click.prompt("\nWhat do you want to send to the agent. Type ':q' or 'quit' to exit")

            if prompt.strip().lower() in ["quit", ":q"]:
                break

            card: AgentCard = None

            async with httpx.AsyncClient(timeout=300.0) as httpx_client:
                resolver = A2ACardResolver(
                        base_url=agent.rstrip('/'),
                        httpx_client=httpx_client
                )

                card = await resolver.get_agent_card()

            connector = AgentConnector(card)

            # Log cmd -> host_agent request
            request_id = str(uuid4())
            log_entry = network_logger.log_a2a_request(
                source="cmd",
                destination=card.name,
                request_id=request_id,
                message=prompt,
                request_data={"session_id": session_id}
            )

            start = time.time()
            success = True
            response = None
            error_msg = None

            try:
                response = await connector.send_task(message=prompt, session_id=session_id)
            except Exception as e:
                success = False
                error_msg = str(e)
                response = f"Error: {str(e)}"

            latency = time.time() - start

            network_logger.log_a2a_response(
                entry=log_entry,
                response_time_seconds=latency,
                success=success,
                result=response[:500] if response else None,
                error=error_msg
            )

            print("\nAgent says:", response)
    else:
        # 多线程测试模式
        prompt = click.prompt("\nEnter the question for all threads (or ':q' to exit)")

        if prompt.strip().lower() in ["quit", ":q"]:
            return

        print(f"\nStarting multi-thread test with {threads} threads...")
        print(f"Question: {prompt}")

        test_start = time.time()
        results = await run_multi_thread_test(agent, session_id, threads, prompt)
        total_time = time.time() - test_start

        print_test_summary(results, total_time)

if __name__ == "__main__":
    asyncio.run(cli())
    