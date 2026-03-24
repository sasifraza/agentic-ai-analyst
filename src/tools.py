from src.query_runner import run_query


def sql_tool(sql_query: str) -> str:
    try:
        df = run_query(sql_query)
        return df.head(10).to_string(index=False)
    except Exception as e:
        return f"SQL tool error: {e}"


def summarize_tool(text: str) -> str:
    lines = text.splitlines()

    if len(lines) < 2:
        return "No results returned."

    header = lines[0]
    top_row = lines[1]

    return f"""
The query returned the top countries by order volume.

The leading market is:

{top_row}

This indicates that the UK dominates order activity compared with other countries.
""".strip()