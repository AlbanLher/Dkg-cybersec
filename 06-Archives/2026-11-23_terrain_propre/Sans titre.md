```mermaid
graph TD
    subgraph Agents ["🤖 Agentic AI Layer"]
        A1[LLM Reasoning Engine]
        A2[Tool Calling & Orchestration]
    end

    subgraph Validation ["⚙️ Strict Schema & Validation"]
        V1[Pydantic V2 Models]
        V2[SHACL Shapes Validation]
    end

    subgraph HITM ["👤 Human-in-the-Loop HITM"]
        H1[Human Oversight & Validation]
        H2[Policy / Security Guardrails]
    end

    subgraph Graph ["🕸️ Dynamic Knowledge Graph"]
        G1[(RDF / OWL Triplestore)]
        G2[Context & Memory Updates]
    end

    A1 --> A2
    A2 -->|Generates Triplets| V1
    V1 -->|Validate Types| V2
    V2 -->|Requires Approval| H1
    H1 -->|Validated Write| G1
    G1 -->|Context Inferences / SPARQL| A1

    classDef ai fill:#1e293b,stroke:#38bdf8,stroke-width:2px,color:#fff
    classDef kg fill:#0f172a,stroke:#a855f7,stroke-width:2px,color:#fff
    classDef human fill:#1c1917,stroke:#f97316,stroke-width:2px,color:#fff
    classDef valid fill:#064e3b,stroke:#10b981,stroke-width:2px,color:#fff

    class A1,A2 ai
    class V1,V2 valid
    class H1,H2 human
    class G1,G2 kg


```
