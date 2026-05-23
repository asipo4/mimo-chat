#!/usr/bin/env python3
"""
MiMo Chat — Beautiful Terminal AI Chatbot
Powered by MiMo V2.5 (Xiaomi)
"""

import os
import sys
import json
import httpx
from datetime import datetime
from pathlib import Path

# Rich imports for beautiful terminal UI
from rich.console import Console
from rich.markdown import Markdown
from rich.panel import Panel
from rich.prompt import Prompt
from rich.text import Text
from rich.table import Table
from rich.box import ROUNDED
from rich.theme import Theme

# ── Configuration ───────────────────────────────────────────────────
MIMO_API_KEY = os.getenv("MIMO_API_KEY", "tp-seapt2fasaj2qlkii4tjqryuigtuj6tj59d721nkjvl5zdus")
MIMO_BASE_URL = os.getenv("MIMO_BASE_URL", "https://token-plan-sgp.xiaomimimo.com/v1")
MIMO_MODEL = os.getenv("MIMO_MODEL", "mimo-v2.5-pro")

SYSTEM_PROMPT = """You are MiMo Chat, a helpful, knowledgeable, and friendly AI assistant powered by MiMo V2.5 from Xiaomi.

Your characteristics:
- Be concise but thorough
- Use markdown formatting when helpful (bold, italic, code, lists)
- Be direct and get to the point
- Show personality — be warm and engaging
- If you don't know something, say so honestly
- For code, always use proper markdown code blocks with language tags"""

# ── Custom Theme ────────────────────────────────────────────────────
custom_theme = Theme({
    "info": "cyan",
    "warning": "yellow",
    "error": "bold red",
    "success": "bold green",
    "user": "bold blue",
    "assistant": "bold magenta",
    "system": "dim white",
})

console = Console(theme=custom_theme)

# ── Chat History ────────────────────────────────────────────────────
chat_history = []
TOTAL_TOKENS = 0

# ── History File ────────────────────────────────────────────────────
HISTORY_DIR = Path.home() / ".mimo-chat"
HISTORY_FILE = HISTORY_DIR / "history.json"


def load_history():
    """Load chat history from file."""
    global chat_history
    if HISTORY_FILE.exists():
        try:
            with open(HISTORY_FILE, "r") as f:
                chat_history = json.load(f)
        except:
            chat_history = []


def save_history():
    """Save chat history to file."""
    HISTORY_DIR.mkdir(exist_ok=True)
    with open(HISTORY_FILE, "w") as f:
        json.dump(chat_history, f, indent=2)


# ── MiMo API Client ────────────────────────────────────────────────
def mimo_chat(prompt: str, stream: bool = False) -> str:
    """Send a chat completion request to MiMo API."""
    global TOTAL_TOKENS

    messages = [{"role": "system", "content": SYSTEM_PROMPT}]
    messages.extend(chat_history[-10:])  # Keep last 10 messages for context
    messages.append({"role": "user", "content": prompt})

    try:
        with httpx.Client(timeout=60.0) as client:
            response = client.post(
                f"{MIMO_BASE_URL}/chat/completions",
                headers={
                    "Authorization": f"Bearer {MIMO_API_KEY}",
                    "Content-Type": "application/json",
                },
                json={
                    "model": MIMO_MODEL,
                    "messages": messages,
                    "temperature": 0.7,
                    "max_tokens": 2000,
                },
            )
            response.raise_for_status()
            data = response.json()

            # Track tokens
            if "usage" in data:
                TOTAL_TOKENS += data["usage"].get("total_tokens", 0)

            return data["choices"][0]["message"]["content"]

    except httpx.HTTPStatusError as e:
        return f"❌ API Error: {e.response.status_code} — {e.response.text}"
    except httpx.RequestError as e:
        return f"❌ Connection Error: {str(e)}"
    except Exception as e:
        return f"❌ Error: {str(e)}"


# ── Display Functions ───────────────────────────────────────────────
def display_welcome():
    """Display welcome banner."""
    banner = """
╔══════════════════════════════════════════════════════════════╗
║                                                              ║
║   ███╗   ███╗██╗███╗   ███╗ ██████╗                        ║
║   ████╗ ████║██║████╗ ████║██╔═══██╗                       ║
║   ██╔████╔██║██║██╔████╔██║██║   ██║                       ║
║   ██║╚██╔╝██║██║██║╚██╔╝██║██║   ██║                       ║
║   ██║ ╚═╝ ██║██║██║ ╚═╝ ██║╚██████╔╝                       ║
║   ╚═╝     ╚═╝╚═╝╚═╝     ╚═╝ ╚═════╝                       ║
║                                                              ║
║   🤖 MiMo Chat — Terminal AI Assistant                       ║
║   Powered by MiMo V2.5 (Xiaomi)                              ║
║                                                              ║
╚══════════════════════════════════════════════════════════════╝
"""
    console.print(banner, style="cyan")

    # Display info table
    table = Table(box=ROUNDED, show_header=False, border_style="cyan")
    table.add_column("Key", style="bold")
    table.add_column("Value")
    table.add_row("Model", f"[bold]{MIMO_MODEL}[/bold]")
    table.add_row("API", MIMO_BASE_URL)
    table.add_row("Commands", "[dim]/help /clear /history /save /quit[/dim]")
    console.print(table)
    console.print()


def display_help():
    """Display help information."""
    table = Table(title="📖 Available Commands", box=ROUNDED, border_style="cyan")
    table.add_column("Command", style="bold cyan")
    table.add_column("Description")
    table.add_row("/help", "Show this help message")
    table.add_row("/clear", "Clear chat history")
    table.add_row("/history", "Show chat history")
    table.add_row("/save", "Save conversation to file")
    table.add_row("/tokens", "Show token usage")
    table.add_row("/quit or /exit", "Exit MiMo Chat")
    table.add_row("Ctrl+C", "Force exit")
    console.print(table)


def display_history():
    """Display chat history."""
    if not chat_history:
        console.print("[dim]No chat history yet.[/dim]")
        return

    for i, msg in enumerate(chat_history, 1):
        role = msg["role"]
        content = msg["content"]

        if role == "user":
            console.print(f"\n[bold blue]👤 You ({i}):[/bold blue]")
            console.print(content)
        else:
            console.print(f"\n[bold magenta]🤖 MiMo ({i}):[/bold magenta]")
            console.print(Markdown(content))

    console.print()


def display_tokens():
    """Display token usage."""
    console.print(f"\n[bold]📊 Token Usage:[/bold]")
    console.print(f"   Total tokens used: [cyan]{TOTAL_TOKENS:,}[/cyan]")
    console.print(f"   Messages in history: [cyan]{len(chat_history)}[/cyan]")
    console.print()


def save_conversation():
    """Save conversation to a markdown file."""
    if not chat_history:
        console.print("[dim]Nothing to save.[/dim]")
        return

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    save_path = HISTORY_DIR / f"chat_{timestamp}.md"

    with open(save_path, "w") as f:
        f.write(f"# MiMo Chat — {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        f.write(f"Model: {MIMO_MODEL}\n\n---\n\n")

        for msg in chat_history:
            role = "👤 You" if msg["role"] == "user" else "🤖 MiMo"
            f.write(f"### {role}\n\n{msg['content']}\n\n---\n\n")

    console.print(f"[success]✅ Conversation saved to: {save_path}[/success]")


# ── Main Chat Loop ──────────────────────────────────────────────────
def main():
    """Main chat loop."""
    global chat_history

    display_welcome()
    load_history()

    if chat_history:
        console.print(f"[dim]📎 Loaded {len(chat_history)} previous messages.[/dim]\n")

    while True:
        try:
            # Get user input
            user_input = Prompt.ask("\n[bold blue]👤 You[/bold blue]")

            # Handle empty input
            if not user_input.strip():
                continue

            # Handle commands
            if user_input.startswith("/"):
                cmd = user_input.lower().strip()

                if cmd in ["/quit", "/exit"]:
                    save_history()
                    console.print("\n[cyan]👋 Goodbye! Chat history saved.[/cyan]\n")
                    break

                elif cmd == "/help":
                    display_help()
                    continue

                elif cmd == "/clear":
                    chat_history = []
                    console.print("[success]✅ Chat history cleared.[/success]")
                    continue

                elif cmd == "/history":
                    display_history()
                    continue

                elif cmd == "/save":
                    save_conversation()
                    continue

                elif cmd == "/tokens":
                    display_tokens()
                    continue

                else:
                    console.print(f"[warning]⚠️  Unknown command: {cmd}[/warning]")
                    console.print("[dim]Type /help for available commands.[/dim]")
                    continue

            # Show thinking indicator
            with console.status("[bold cyan]🤖 MiMo is thinking...", spinner="dots"):
                response = mimo_chat(user_input)

            # Add to history
            chat_history.append({"role": "user", "content": user_input})
            chat_history.append({"role": "assistant", "content": response})

            # Display response
            console.print()
            console.print(Panel(
                Markdown(response),
                title="🤖 MiMo",
                border_style="magenta",
                box=ROUNDED,
                padding=(1, 2),
            ))

            # Auto-save every 5 messages
            if len(chat_history) % 10 == 0:
                save_history()

        except KeyboardInterrupt:
            save_history()
            console.print("\n\n[cyan]👋 Goodbye! Chat history saved.[/cyan]\n")
            break

        except Exception as e:
            console.print(f"\n[error]❌ Error: {str(e)}[/error]")


# ── Entry Point ─────────────────────────────────────────────────────
if __name__ == "__main__":
    main()
