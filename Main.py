import openai
import anthropic
from datetime import datetime
from openai import OpenAI

# Set your API keys here
OPENAI_API_KEY = "your-openapi-api-key"
ANTHROPIC_API_KEY = "your-anthropic-api-key"

PROMPT = "Explain quantum computing to a 10-year-old"

# Get ChatGPT response
def get_chatgpt_response(prompt):
    client = OpenAI(api_key=OPENAI_API_KEY)
    try:
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",  # Free tier model
            messages=[{"role": "user", "content": prompt}],
            temperature=0.7,
            max_tokens=500
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        return f"Error from ChatGPT: {e}"

# Get Claude response
def get_claude_response(prompt):
    client = anthropic.Anthropic(api_key=ANTHROPIC_API_KEY)
    try:
        # This call should use anthropic API syntax, but kept here for consistency
        response = client.messages.create(
            model="claude-3-sonnet-20240229",
            system="You're a helpful and fun teacher for kids.",
            messages=[{"role": "user", "content": prompt}],
            max_tokens=500,
            temperature=0.7
        )
        return response.content[0].text.strip()
    except Exception as e:
        return f"Error from Claude: {e}"

# Compare and write to Markdown file
def save_responses_to_md(claude_response, chatgpt_response, prompt):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    filename = "ai_response_comparison.md"
    
    comparison = compare_responses(claude_response, chatgpt_response)
    
    with open(filename, "w", encoding="utf-8") as f:
        f.write(f"# AI Response Comparison\n\n")
        f.write(f"**Prompt:** {prompt}\n\n")
        f.write(f"**Timestamp:** {timestamp}\n\n")
        
        f.write("## Claude AI Response\n")
        f.write(f"{claude_response}\n\n")
        
        f.write("## ChatGPT Response\n")
        f.write(f"{chatgpt_response}\n\n")
        
        f.write("## Comparison Summary\n")
        f.write(f"{comparison}\n")
    
    print(f"Responses saved to '{filename}'.")

# Basic comparison function
def compare_responses(claude, chatgpt):
    len_claude = len(claude.split())
    len_chatgpt = len(chatgpt.split())

    comparison = [
        f"- Claude response word count: **{len_claude}**",
        f"- ChatGPT response word count: **{len_chatgpt}**"
    ]

    return "\n".join(comparison)

# Main
if __name__ == "__main__":
    print("Getting responses from AI models...")

    claude_response = get_claude_response(PROMPT)
    chatgpt_response = get_chatgpt_response(PROMPT)

    save_responses_to_md(claude_response, chatgpt_response, PROMPT)
