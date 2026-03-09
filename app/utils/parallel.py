from concurrent.futures import ThreadPoolExecutor, as_completed

def run_parallel(tasks):
    results = {}

    with ThreadPoolExecutor(max_workers=len(tasks)) as executor:
        future_map = {
            executor.submit(func): name
            for name, func in tasks.items()
        }

        for future in as_completed(future_map):
            name = future_map[future]
            try:
                results[name] = future.result()
            except Exception as e:
                # 🔥 MCP-safe: never leave futures unfinished
                results[name] = {
                    "error": str(e)
                }

    return results
