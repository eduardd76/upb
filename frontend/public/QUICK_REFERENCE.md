# Quick Reference - Presentation Speaking Notes
## One-liner prompts for each slide

---

### PART 1: INTRODUCTION
| Slide | Key Point |
|-------|-----------|
| 1. Title | "Until recently, LLMs struggled with reasoning. DeepSeek showed reasoning can EMERGE through RL without being explicitly taught." |
| 2. Objectives | "Foundations → Reasoning techniques → Training paradigm shift → Vendor comparison → Applications" |

### PART 2: LLM FOUNDATIONS  
| Slide | Key Point |
|-------|-----------|
| 3. LLM Foundations | "Next-token prediction at scale produces remarkable capabilities—but is it enough for reasoning?" |
| 4. Transformers | "Self-attention lets the model 'look back' at its own reasoning steps. This is WHY CoT works." |
| 5. Training Pipeline | "Pre-training → SFT → RLHF → now RLVR. Fourth stage specifically for reasoning." |
| 6. MoE | "671B params but only 37B active. Efficiency enables scale enables reasoning." |

### PART 3: REASONING MODELS
| Slide | Key Point |
|-------|-----------|
| 7. What is Reasoning | "Not more knowledge—better USE of knowledge. Systematic decomposition vs pattern matching." |
| 8. CoT | "Show your work. Creates intermediate tokens the model can attend to. Simple but powerful." |
| 9. Self-Consistency | "Sample multiple paths, vote on answer. Errors are inconsistent; correct reasoning converges." |
| 10. Tree-of-Thoughts | "Search over reasoning space. Great for exploration/backtracking problems." |

### PART 4: TRAINING PARADIGMS
| Slide | Key Point |
|-------|-----------|
| 11. RLVR | "Verifiable rewards. Don't teach HOW to reason—reward correct outcomes, let reasoning emerge." |
| 12. GRPO | "Eliminate critic model. A_i = (r_i - mean) / std. 50% memory reduction vs PPO." |
| 13. Inference Compute | "Longer thinking = better answers. Trade model size for inference time." |

### PART 5: VENDOR APPROACHES
| Slide | Key Point |
|-------|-----------|
| 14. Overview | "DeepSeek: Pure RL. OpenAI: Process supervision. Google: Scale. Microsoft: Data. Qwen: Self-improve." |
| 15. DeepSeek | "Human patterns might LIMIT exploration. Pure RL, outcome rewards only. R1-Zero proves it works." |
| 16. OpenAI | "Process supervision: reward each step. More annotation but catches errors early." |
| 17. Other Vendors | "Google: emergence from scale. Microsoft: perfect data beats big models. Qwen: self-improvement loops." |
| 18. Comparison | "DeepSeek most surprising. Sophisticated reasoning without supervision." |

### PART 6: DEEPSEEK DEEP DIVE
| Slide | Key Point |
|-------|-----------|
| 19. R1-Zero | "15.6% → 71.0% → 86.7% on AIME. Pure RL, no reasoning examples. Proof that emergence is real." |
| 20. 4-Stage Pipeline | "Cold Start → Reasoning RL → Rejection Sampling → All-Scenario RL. Fixes R1-Zero's issues." |
| 21. Aha Moment | "Step 8,000: model starts saying 'wait, let me reconsider.' EMERGENT metacognition." |
| 22. Distillation | "47% direct RL vs 72.6% distillation. 25 point gap! Imitation easier than discovery." |
| 23. Model Family | "GRPO from DeepSeekMath (Feb 2024). Code training helps math reasoning." |
| 24. What Didn't Work | "MCTS: branching too high. PRMs: overhead not worth it. Pure RL: needs pipeline for production." |

### PART 7: COT EVOLUTION
| Slide | Key Point |
|-------|-----------|
| 25. Evolution | "Pre-training: latent. Pure RL: emergent. Cold Start + RL: refined and practical." |

### PART 8: APPLICATIONS
| Slide | Key Point |
|-------|-----------|
| 26. NOC | "Multi-step diagnosis is perfect for reasoning models. Systematic investigation, not pattern matching." |
| 27. Config Gen | "Explains WHY each setting is correct. Verification through reasoning audit." |

### PART 9: FUTURE & CHALLENGES
| Slide | Key Point |
|-------|-----------|
| 28. Limitations | "Hallucination persists. Compute costs scale with reasoning length. Open-domain verification unsolved." |
| 29. Future | "Longer traces, multimodal, formal verification, more efficiency, specialization vs generalization." |
| 30. Deployment | "Start constrained. Use distilled models. Verify. Monitor. Budget for compute." |

### PART 10: CONCLUSION
| Slide | Key Point |
|-------|-----------|
| 31. Hands-On | "Try CoT vs direct. Try 'wait, let me reconsider.' Compare results." |
| 32. Takeaways | "1) Reasoning emerges from RL. 2) GRPO makes it practical. 3) Distillation transfers it." |
| 33. References | "R1 paper essential. Also: V3, DeepSeekMath, OpenAI PRMs, Wei CoT, STaR." |
| 34. Resources | "HuggingFace models, GitHub code, API access. Start with 7B/14B distilled." |
| 35. Thank You | "Paradigm shift: reasoning emerges without demonstration. Questions?" |

---

## KEY NUMBERS TO REMEMBER

| Metric | Value | Context |
|--------|-------|---------|
| R1-Zero AIME improvement | 15.6% → 71.0% | Pass@1 before/after RL |
| R1-Zero with voting | 86.7% | Matches OpenAI o1 |
| GRPO memory savings | ~50% | vs PPO |
| Distillation vs Direct RL | 72.6% vs 47.0% | 25 point gap on 32B model |
| V3-Base params | 671B total, 37B active | MoE architecture |
| Pre-training cost | ~$5.5M | V3 training |
| Training tokens | 14.8T | V3 pre-training |
| Aha moment step | ~8,000 | When self-reflection emerged |

---

## TRANSITIONS

**After Foundations → Reasoning:**
> "Now that we have the architectural foundation, let's see how these models actually reason..."

**After Reasoning → Training:**
> "These prompting techniques work, but they don't change the model. What if we could train reasoning directly into the weights?"

**After Training → Vendors:**
> "Now let's see how different labs apply these principles in practice..."

**After Vendors → DeepSeek Deep Dive:**
> "Let's go deep on DeepSeek because their results are the most technically surprising..."

**After Deep Dive → Applications:**
> "Theory is great, but where does this actually get used? Let's look at practical applications..."

**After Applications → Future:**
> "Before we conclude, let's acknowledge limitations and look at where the field is heading..."

---

## IF SHORT ON TIME

**Cut these sections (in order):**
1. Slides 3-4 (Foundations detail) - assume students know transformers
2. Slide 9 (Self-consistency) - mention briefly
3. Slide 17 (Other vendors) - summarize verbally
4. Slide 30 (Deployment) - skip or summarize
5. Slides 26-27 (Applications) - skip if audience isn't NOC-focused

**Must keep:**
- Slides 11-12 (RLVR/GRPO) - core concepts
- Slides 19-21 (R1-Zero, Pipeline, Aha) - key results
- Slide 22 (Distillation) - practical insight
- Slide 32 (Takeaways) - summary
