# Sensor-Dynamics-Agentic-Solver

An AI-driven framework designed to automate the translation of complex sensor dynamics and advanced engineering mathematics into deployable embedded systems. 

## 🎯 Project Vision
Translating high-level mathematical models (e.g., first-order and second-order differential equations) into physical hardware behavior is a time-consuming process. This Agentic Solver acts as a bridge: it processes sensor signal flow diagrams, solves differentiability problems, and automatically synthesizes C code for microcontrollers while providing PCB routing constraints.

## 🧠 Core Capabilities
- **Mathematical Reasoning Engine:** Automatically derives time constants ($\tau$) from sensor differential equations (e.g., $\tau \frac{dy(t)}{dt} + y(t) = K u(t)$).
- **Code Synthesis for Keil C51:** Translates abstract dynamic models into optimized 8051 C code, handling real-time data acquisition loops.
- **EDA & Fabrication Synergy:** Generates component selection and layout guidelines compatible with the JLC (嘉立创) platform based on hardware constraints.

## 📂 Repository Structure
- `/agent_logic/` - Python-based prompt chains and differential equation solver logic.
- `/firmware_deploy/` - Auto-generated 8051 source code for dynamic sensor simulation.

## 💡 Why This Requires Massive LLM Tokens
The system heavily relies on Chain-of-Thought (CoT) prompting to solve advanced engineering mathematics. The Agent must maintain the state of complex signal flow diagrams and mathematical proofs across long conversational contexts before finalizing the embedded hardware logic.
