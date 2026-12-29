# Literature Survey: CropMate AI: Multi-Agent Agricultural Advisory System Using Large Language Models

## 1. Title & Overview

This literature survey synthesizes recent academic research situated at the intersection of Large Language Models (LLMs), multi-agent architectures, and intelligent agricultural systems. Modern agricultural advisory platforms increasingly demand multi-faceted capabilities—ranging from automated crop disease and pest management (Ahmedm & Luan, 2026) and dense crop analysis via synergistic vision-transformer models (Owais et al., 2026) to unified knowledge question-answering systems (Lu et al., 2026). Simultaneously, advancements in autonomous multi-agent engineering provide robust design patterns for orchestrating complex, collaborative workflows (Händler, 2023; Ben Hassouna et al., 2026; Nizar et al., 2026). 

This survey provides a structural overview of these foundational works to guide the conceptualization and deployment of **CropMate AI**, a multi-agent agricultural advisory system powered by LLMs.

---

## 2. Summary Table

| No. | Title | Authors | Year | DOI |
| :--- | :--- | :--- | :--- | :--- |
| 1 | AgriM-LLM: An Agriculture-Specific Multimodal Large Language Model for Intelligent Crop Disease and Pest Management | Youssef Ahmedm, Ruotong Luan | 2026 | [10.20944/preprints202601.0646.v1](https://doi.org/10.20944/preprints202601.0646.v1) |
| 2 | A large language model-based unified system for forest biomass estimation and knowledge question answering | Cunli Lu, Liuyan Wang, Yuan Zhou | 2027 | [10.1016/j.compag.2026.112563](https://doi.org/10.1016/j.compag.2026.112563) |
| 3 | SAMConvFormer+LLM: Exploring synergistic fusion of Segment Anything Model with joint convolutional transformer and large language model to advance dense agricultural crop analysis | Muhammad Owais, Israa Fahmy, Lakmal Seneviratne | 2026 | [10.1016/j.compag.2025.111192](https://doi.org/10.1016/j.compag.2025.111192) |
| 4 | A Taxonomy for Autonomous LLM-Powered Multi-Agent Architectures | Thorsten Händler | 2023 | [10.5220/0012239100003598](https://doi.org/10.5220/0012239100003589) |
| 5 | LLM-Agent-UMF: LLM-based Agent Unified Modeling Framework for Seamless Design of Multi Active/Passive Core-Agent Architectures | Amine Ben Hassouna, Hana Chaari, Ines Belhaj | 2026 | [10.1016/j.inffus.2025.103865](https://doi.org/10.1016/j.inffus.2025.103865) |
| 6 | Agent-as-a-Graph: Knowledge Graph-Based Tool and Agent Retrieval for LLM Multi-Agent Systems | Faheem Nizar, Elias Lumer, Anmol Gulati | 2026 | [10.5220/0014473600004052](https://doi.org/10.1016/j.inffus.2025.103865) |

---

## 3. Key Themes & Findings

### Theme A: Domain-Specific Multimodal LLMs in Agriculture
Domain adaptation of foundational models is critical for addressing specialized agricultural tasks. Ahmedm and Luan (2026) introduced AgriM-LLM, establishing a specialized multimodal LLM tailored for intelligent crop disease and pest management. Their work highlights how fine-tuning models on agricultural semantics directly impacts diagnostic accuracy. Similarly, Owais et al. (2026) demonstrated the synergistic fusion of the Segment Anything Model (SAM) with joint convolutional transformers and LLMs (`SAMConvFormer+LLM`), achieving advanced dense agricultural crop analysis. Furthermore, Lu et al. (2026) presented a unified system for ecological and environmental parameters (such as forest biomass estimation) combined with domain-specific knowledge question answering, proving that unified architectures can seamlessly bridge quantitative estimation with qualitative advisory queries.

### Theme B: Autonomous Multi-Agent Taxonomies and Frameworks
Orchestrating multiple autonomous entities requires structured organizational designs. Händler (2023) established a foundational taxonomy for autonomous LLM-powered multi-agent architectures, providing criteria for classifying agent behaviors, communication patterns, and task allocation strategies. Building on systemic architectures, Ben Hassouna et al. (2026) introduced the LLM-Agent Unified Modeling Framework (`LLM-Agent-UMF`) to enable the seamless design of active/passive core-agent collaborative structures, ensuring stable interoperability across heterogeneous tasks.

### Theme C: Knowledge Graphs and Dynamic Agent/Tool Retrieval
As multi-agent ecosystems scale, efficient tool selection and agent routing become paramount. Nizar et al. (2026) proposed the `Agent-as-a-Graph` framework, utilizing Knowledge Graphs (KGs) to optimize tool and agent retrieval for LLM-based multi-agent systems. This graph-centric design ensures that agents dynamically and precisely invoke specialized agricultural tools, databases, or companion agents based on contextual relevance.

---

## 4. Research Gaps & Future Scope

1. **Real-Time Multi-Agent Orchestration in Field Environments:** While current frameworks like *LLM-Agent-UMF* (Ben Hassouna et al., 2026) and taxonomies by Händler (2023) provide theoretical blueprints, their real-time application in edge-computed agricultural advisory systems—where network connectivity may be intermittent—remains underexplored.
2. **Integration of Dense Visual Analysis with Conversational Advisory Agents:** Although *SAMConvFormer+LLM* (Owais et al., 2026) and *AgriM-LLM* (Ahmedm & Luan, 2026) advance computer vision and multimodal disease diagnostics, bridging dense field imagery outputs directly into multi-agent collaborative workflows (e.g., automated treatment planning combined with economic cost-benefit analysis) requires tighter semantic integration.
3. **Dynamic Scalability via Knowledge Graphs:** While *Agent-as-a-Graph* (Nizar et al., 2026) demonstrates efficient tool and agent retrieval, adapting these knowledge graph schemas to handle rapidly evolving, localized agricultural data streams (e.g., real-time weather alerts, localized pest outbreaks, and regional fertilizer markets) is a critical area for future research.

---

## 5. References

* Ahmedm, Y., & Luan, R. (2026). AgriM-LLM: An Agriculture-Specific Multimodal Large Language Model for Intelligent Crop Disease and Pest Management. *Preprints*, 10.20944/preprints202601.0646.v1.
* Lu, C., Wang, L., & Zhou, Y. (2027). A large language model-based unified system for forest biomass estimation and knowledge question answering. *Computers and Electronics in Agriculture*, 2026, 112563. DOI: 10.1016/j.compag.2026.112563.
* Owais, M., Fahmy, I., & Seneviratne, L. (2026). SAMConvFormer+LLM: Exploring synergistic fusion of Segment Anything Model with joint convolutional transformer and large language model to advance dense agricultural crop analysis. *Computers and Electronics in Agriculture*, 2026, 111192. DOI: 10.1016/j.compag.2025.111192.
* Händler, T. (2023). A Taxonomy for Autonomous LLM-Powered Multi-Agent Architectures. *Proceedings of the International Conference on Agents and Artificial Intelligence*, 2023. DOI: 10.5220/0012239100003598.
* Ben Hassouna, A., Chaari, H., & Belhaj, I. (2026). LLM-Agent-UMF: LLM-based Agent Unified Modeling Framework for Seamless Design of Multi Active/Passive Core-Agent Architectures. *Information Fusion*, 2026, 103865. DOI: 10.1016/j.inffus.2025.103865.
* Nizar, F., Lumer, E., & Gulati, A. (2026). Agent-as-a-Graph: Knowledge Graph-Based Tool and Agent Retrieval for LLM Multi-Agent Systems. *Proceedings of the International Conference on Agents and Artificial Intelligence*, 2026. DOI: 10.5220/0014473600004052.