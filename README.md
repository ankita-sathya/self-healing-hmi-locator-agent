> **Unreviewed AI-generated prototype.** Passing generated tests does not establish feature completeness or production readiness.

# Self-Healing HMI Locator Agent

The Self-Healing HMI Locator Agent is a tool designed to identify and repair broken HMI automation selectors after UI layout updates. It uses an agentic AI QA approach to dynamically update the widget tree with new properties and repair selectors with missing or incorrect attributes.

## How to Run

To run the agent locally, follow these steps:

1. Ensure you have Python installed.
2. Clone the repository: `git clone https://github.com/ankita-sathya/self-healing-hmi-locator-agent.git`
3. Navigate to the project directory: `cd self-healing-hmi-locator-agent`
4. Run the agent using the following command: `PYTHONPATH=. pytest -q` or `python -m src.main`

## Live Trial

You can try the agent live at [https://ankita-sathya.github.io/self-healing-hmi-locator-agent/](https://ankita-sathya.github.io/self-healing-hmi-locator-agent/).
