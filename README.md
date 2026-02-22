# Agentic Animation Extraction System

Convert a `script.txt` file into timestamped animation assets via a modular multi-agent pipeline.

## Run

```bash
python main.py --script ./script.txt
```

Generated assets are saved into `./animations/<timestamp>.mp4` next to the script.

## Environment

Set an OpenAI-compatible key for LangChain:

```bash
export OPENAI_API_KEY=your_key_here
```

Install Remotion runtime (required for rendering):

```bash
cd remotion
npm install
cd ..
```

## Architecture

- `models/`: shared Pydantic contracts
- `agents/`: LangChain LLM agents for script analysis, planning, prompt direction, and generation
- `tools/`: animation generation, **Remotion rendering**, and file persistence tools
- `remotion/`: Remotion composition project used by renderer
- `orchestrator.py`: pipeline coordinator
- `main.py`: CLI entry point
