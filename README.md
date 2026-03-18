# Google ADK Agent Collection

A collection of AI agents built with the [Google Agent Development Kit (ADK)](https://github.com/google/adk-python), powered by Gemini models.

## Agents

### `my_agent` — Trip Planner
Multi-agent trip planning system. Given a destination, dates, budget, and traveler count, it orchestrates three specialists in sequence:
- **Hotel Specialist** — recommends hotels across budget ranges
- **Local Guide** — provides attractions, dining, and a day-by-day itinerary
- **Budget Refiner** — optimizes the full plan to fit the budget

### `blogpost_agent` — Travel Blog Writer
Transforms a structured trip itinerary into an engaging first-person travel blog post focused on Day 1 of the trip.

### `trip_blog_qa_system` — End-to-End Travel Workflow
Master supervisor that chains `my_agent` → `blogpost_agent` → `wildlife_blog_qa` into a single pipeline: plan a trip, write a blog post, then generate a quiz about it.

### `wildlife_blog_qa` — Blog Q&A Quiz System
Reads a wildlife blog post, generates 5 quiz questions, and administers an interactive quiz to the user one question at a time.

### `youtube_shorts` — YouTube Shorts Creator
Generates complete YouTube Short video concepts using three agents:
- **ShortsScriptwriter** — writes a script with Google Search grounding
- **ShortsVisualizer** — creates visual shot concepts for each scene
- **ConceptFormatter** — combines both into a final Markdown layout (Hook, Script & Visuals table, CTA)

### `multi_tool_agent` — Weather & Time Agent
Simple agent with two Python tools: `get_weather(city)` and `get_current_time(city)`. Good starting point for tool-use patterns.

### `hangout_agent` — Local Navigation Guide
Answers questions about roads, streets, and neighborhoods using the model's built-in knowledge — no external tools required.

### `agent_using_visual_builder` — Visual Builder Template
Starter template for agents configured via the ADK visual builder (YAML-based).

## Setup

### Prerequisites
- Python 3.11+
- A [Google AI Studio](https://aistudio.google.com/) API key (or Vertex AI credentials)

### Install dependencies

```bash
pip install -r requirements.txt
```

### Configure environment variables

Copy the example env file and fill in your API key:

```bash
cp .env.example .env
# then edit .env and set your GOOGLE_API_KEY
```

Each agent directory can also have its own `.env` file if you want per-agent keys. The format is the same:

```
GOOGLE_GENAI_USE_VERTEXAI=0
GOOGLE_API_KEY=your_key_here
```

### Run an agent

Use the ADK CLI to launch any agent:

```bash
adk run my_agent
```

Or run the web UI:

```bash
adk web
```

## Docker

A `Dockerfile` is included for running agents in a container:

```bash
docker build -t adk-agents .
docker run -it --env-file .env adk-agents
```

## Project Structure

```
my-adk-agent/
├── my_agent/                  # Trip planner (multi-agent)
├── blogpost_agent/            # Travel blog writer
├── trip_blog_qa_system/       # End-to-end travel pipeline
├── wildlife_blog_qa/          # Blog Q&A quiz system
├── youtube_shorts/            # YouTube Shorts creator
├── multi_tool_agent/          # Weather & time tools demo
├── hangout_agent/             # Local navigation guide
├── agent_using_visual_builder/ # Visual builder template
├── requirements.txt
├── Dockerfile
└── .env.example
```

## License

MIT
