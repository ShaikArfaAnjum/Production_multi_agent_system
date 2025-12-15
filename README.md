# PRODUCTION_MULTI_AGENT_SYSTEM

## Overview
This project is a *production-ready multi-agent system* capable of performing multiple tasks including:  
- *Calculations* (e.g., arithmetic operations)  
- *Web search* (retrieves information from given queries)  
- *Summarization* (summarizes long text into concise summaries)  
- *Text generation/writing* (creates essays, paragraphs, or responses)  

It is built as the *Module 3 capstone project* in the Agentic AI Developer Certification Program, enhancing the Module 2 prototype to a real-world, safe, and user-friendly system.

---

## Key Features
- *Input Validation:* Ensures tasks are valid strings and not empty or too long.  
- *Error Handling:* Gracefully manages system errors and provides informative logs.  
- *Logging:* Records all tasks, errors, and execution status in logs/system.log.  
- *Multi-Agent Coordination:* Routes tasks to the correct tool (calculator, search, summarizer, writer).  
- *Production Readiness:* Designed to be robust, testable, and safe for real users.  

---

## Improvements from Module 2
| Feature | Module 2 | Module 3 (This Project) |
|---------|----------|------------------------|
| Input Validation | None | Checks for string type, empty input, and length limit |
| Error Handling | Basic | Detailed error logging with system-safe responses |
| Logging | None | Comprehensive logging of all tasks and outputs |
| User Interface | Command-line | Streamlit-based interface (future-ready) |
| Production Readiness | Prototype | Safe, robust, and testable for real-world use |

---

## Technologies Used
- *Python 3.11*
- *Logging module* for monitoring
- *Streamlit* for potential UI integration
- Modular code structure with agents/ and tools/

---

## How to Use
1. Clone the repository:
   ```bash
   git clone https://github.com/ShaikArfaAnjum/PRODUCTION_MULTI_AGENT_SYSTEM.git