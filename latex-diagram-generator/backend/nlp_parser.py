def parse_description(description: str) -> str:
    if "flowchart" in description.lower():
        return (
            "\\node (start) [draw, rectangle] at (0,0) {Start};\\n"
            "\\node (process) [draw, rectangle] at (0,-2) {Process};\\n"
            "\\node (decision) [draw, diamond] at (0,-4) {Decision};\\n"
            "\\node (end) [draw, rectangle] at (0,-6) {End};\\n"
            "\\draw [->] (start) -- (process);\\n"
            "\\draw [->] (process) -- (decision);\\n"
            "\\draw [->] (decision) -- (end);"
        )
    return "% Default empty diagram"