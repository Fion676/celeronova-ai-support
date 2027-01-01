---
trigger: glob
globs: "**/app.py, **/safety_guardrails.py, **/spec_adapters.py, **/tech_rundown.py, **/rag_engine.py, **/translator.py, **/api/**, **/services/**"
---

# Deterministic Technician Safety Guardrails

1. **Code Before Prompt:** High-risk hardware hazards must be intercepted by deterministic middleware (`safety_guardrails.py`) BEFORE calling the LLM/RAG engine. Do not rely on system prompts alone.
2. **Mandatory Escalation Triggers:** Immediately return `ESCALATE_CERTIFIED_TECH` (external safe checks only) for:
   - AC/refrigerator refrigerant lines, sealed cooling systems, or gas leaks
   - Mains AC voltage (110V–240V), inverter boards, or internal appliance wiring
   - Microwave high-voltage capacitors / magnetrons
   - Swollen, punctured, or smoking lithium-ion batteries
3. **No Silent Bypass:** Every new chat, diagnostic, or support endpoint must pass user input through `check_safety_hazard()` first (and post-check generated output).
