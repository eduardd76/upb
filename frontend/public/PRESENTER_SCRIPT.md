# Reasoning Models: From LLM Foundations to NOC Automation
## Presenter's Script for Master-Level Computer Science Students

**Duration:** ~2 hours (with Q&A breaks)
**Audience:** Master's students in Computer Science
**Prerequisites:** Basic understanding of neural networks, transformers, and machine learning fundamentals

---

## PART 1: INTRODUCTION (Slides 1-2)
*Estimated time: 5 minutes*

### Slide 1: Title Slide

> "Welcome everyone. Today we're going to explore one of the most exciting developments in AI over the past year—how large language models have learned to *reason*.

> Until recently, LLMs were essentially sophisticated pattern matchers. They could generate fluent text, translate languages, even write code—but they struggled with multi-step reasoning tasks. A simple math word problem that any middle schooler could solve would trip them up.

> What changed? In January 2025, DeepSeek published a paper that fundamentally shifted our understanding. They showed that sophisticated reasoning behaviors can *emerge* through pure reinforcement learning—without explicitly teaching the model how to think step by step.

> This presentation will take you from the foundational concepts all the way to the cutting edge of reasoning model research. By the end, you'll understand not just *what* these models can do, but *how* they learn to do it."

### Slide 2: Learning Objectives

> "Here's what we'll cover today. First, we'll review the architectural foundations—transformers, training pipelines, and mixture-of-experts. This ensures we're all speaking the same language.

> Then we'll dive into reasoning techniques: Chain-of-Thought prompting, self-consistency, and tree-of-thoughts. These are the prompting strategies that first unlocked reasoning in LLMs.

> The meat of today's session is the training paradigm shift. We'll explore RLVR—Reinforcement Learning with Verifiable Rewards—and the GRPO algorithm that makes it computationally feasible.

> We'll do a deep comparative analysis of how different labs approach reasoning: DeepSeek, OpenAI, Google, Microsoft, and Alibaba. Each has a distinct philosophy.

> Finally, we'll look at practical applications in NOC automation—how these reasoning capabilities translate to real-world network operations."

---

## PART 2: LLM FOUNDATIONS (Slides 3-6)
*Estimated time: 15 minutes*

### Slide 3: LLM Foundations

> "Let's establish our foundation. Modern LLMs are built on the transformer architecture, trained through a pipeline that typically includes pre-training, supervised fine-tuning, and alignment.

> The key insight is that these models learn to predict the next token in a sequence. Simple as that sounds, when you scale this to hundreds of billions of parameters and trillions of tokens, remarkable capabilities emerge.

> But here's the question that drove recent research: Is next-token prediction enough for reasoning? Or do we need something more?"

### Slide 4: Transformer Architecture

> "Quick refresher on transformers. The breakthrough was self-attention—allowing each token to attend to every other token in the sequence. This solved the long-range dependency problem that plagued RNNs.

> Multi-head attention lets the model learn different types of relationships simultaneously. One head might track syntactic structure, another semantic relationships, another coreference.

> For reasoning, what matters is that self-attention enables the model to 'look back' at its own previous outputs. When we generate Chain-of-Thought, the model can reference earlier reasoning steps to inform later ones.

> This is crucial for understanding why CoT works—it's not magic, it's architectural."

### Slide 5: Training Pipeline Evolution

> "The training pipeline has evolved significantly. Pre-training on raw text gives us the base model—vast knowledge, but no particular behavior.

> Supervised Fine-Tuning (SFT) teaches the model to follow instructions. You show it thousands of examples of questions and good answers.

> RLHF—Reinforcement Learning from Human Feedback—aligns the model with human preferences. This is where models learn to be helpful, harmless, and honest.

> But notice what's missing: nowhere in this pipeline do we explicitly teach reasoning. RLVR—Reinforcement Learning with Verifiable Rewards—changes that. It's a fourth stage specifically designed to induce reasoning behaviors."

### Slide 6: Mixture of Experts

> "Before we move on, let's talk about MoE—Mixture of Experts. This is crucial for understanding how DeepSeek achieves efficiency.

> The idea is simple: instead of activating all parameters for every token, route each token to a subset of specialized 'experts.' DeepSeek-V3 has 671 billion total parameters, but only 37 billion are active for any given token.

> Why does this matter for reasoning? It means we can have massive model capacity—which correlates with reasoning ability—without massive inference costs. DeepSeek trained V3 for around $5.5 million. Compare that to GPT-4's rumored $100+ million.

> The architectural innovations enabled the algorithmic ones. Without efficient MoE, large-scale RL for reasoning wouldn't be practical."

---

## PART 3: REASONING MODELS (Slides 7-10)
*Estimated time: 15 minutes*

### Slide 7: What is Reasoning?

> "So what do we actually mean by 'reasoning' in LLMs? Let me give you a working definition: the ability to decompose complex problems into steps, maintain consistent logic chains, and arrive at verifiable solutions.

> Standard LLM generation is pattern matching—give me something that looks like a good answer based on my training data. Reasoning is different. It's systematic problem decomposition.

> Look at this comparison table. Standard generation: direct answer from patterns, single forward pass, memorized knowledge, fast and cheap. Reasoning behavior: explicit step-by-step breakdown, chain-of-thought processing, derived conclusions, slower but more accurate.

> The key insight: reasoning isn't about having more knowledge. It's about *using* knowledge more effectively."

### Slide 8: Chain-of-Thought Prompting

> "Chain-of-Thought prompting was the breakthrough that started this whole field. The idea, from Wei et al. at Google in 2022, is remarkably simple: instead of asking for just the answer, ask the model to show its work.

> Here's the canonical example—a subnet calculation. Without CoT: 'How many usable IPs in 192.168.1.0/26?' The model might guess or hallucinate. With CoT: walk through it step by step. /26 means 26 network bits, so 6 host bits. 2^6 = 64 total addresses. Minus 2 for network and broadcast. 62 usable.

> Why does this work? Two reasons. First, it breaks the problem into subproblems the model can handle. Second—and this is key—it creates *intermediate tokens* that the model can attend to. The reasoning process becomes part of the context.

> But there's a catch: this is prompting. We're not changing the model, just how we interact with it. What if we could bake reasoning directly into the model's weights?"

### Slide 9: Self-Consistency

> "Self-consistency improves on basic CoT by sampling multiple reasoning paths and taking a majority vote on the final answer.

> The intuition is probabilistic. If the correct reasoning path has higher probability mass than any individual wrong path, sampling multiple times and voting will surface the correct answer.

> In practice: generate 10 different CoT solutions, extract the final answer from each, return whichever answer appears most frequently.

> This works because errors are usually inconsistent—different wrong paths lead to different wrong answers. But correct reasoning tends to converge.

> The downside? Compute cost. You're running inference multiple times for a single question."

### Slide 10: Tree-of-Thoughts

> "Tree-of-Thoughts extends this further. Instead of linear reasoning chains, we explore a tree of possibilities. At each step, generate multiple candidate next-steps, evaluate them, prune unpromising branches, and continue.

> This is essentially search over the space of reasoning traces. You can use breadth-first search, depth-first search, or beam search depending on the problem structure.

> ToT excels at problems requiring exploration and backtracking—puzzles, planning problems, mathematical proofs where you might need to try multiple approaches.

> But again, this is an inference-time technique. The model itself hasn't changed. Now let's look at how we can train models to reason natively."

---

## PART 4: TRAINING PARADIGMS (Slides 11-13)
*Estimated time: 15 minutes*

### Slide 11: RLVR Paradigm

> "RLVR—Reinforcement Learning with Verifiable Rewards—is the paradigm shift. Instead of human feedback, we use automatically verifiable outcomes.

> Think about it: for math problems, we can check if the answer is correct. For code, we can run tests. For logical puzzles, we can verify the solution. These domains have ground truth.

> The insight is that we don't need to reward the *process*—we just reward the *outcome*. If the final answer is correct, positive reward. If not, negative or zero reward. Let the model figure out how to get there.

> This is profound. We're not teaching the model *how* to reason. We're creating an environment where reasoning *emerges* as the optimal strategy for maximizing reward."

### Slide 12: GRPO Algorithm

> "GRPO—Group Relative Policy Optimization—is DeepSeek's key algorithmic contribution. It makes RLVR computationally feasible.

> The problem with standard PPO: you need four models. Policy model, reference model, reward model, and critic/value model. The critic alone doubles your memory requirements.

> GRPO's insight: estimate advantages from within-group comparisons. For each prompt, generate G outputs. Compute rewards for each. The advantage for output i is how much better it did than the group average, normalized by standard deviation.

> Mathematically: A_i = (r_i - mean(r)) / std(r). Simple, elegant, and it eliminates the need for a learned value function.

> Result: ~50% memory reduction compared to PPO, enabling RL training at scale on massive models."

### Slide 13: Inference Compute Scaling

> "There's a fascinating finding about inference-time compute. The traditional scaling paradigm is: bigger models are better. But recent work shows you can also scale by giving models more time to think.

> If you let a model generate longer reasoning traces—more tokens of 'thinking'—performance improves, even without changing the model. This is test-time compute scaling.

> DeepSeek-R1 outputs can be 10,000+ tokens of reasoning for complex problems. The model is literally 'thinking longer' about hard questions.

> There's a tradeoff frontier between model scale and inference compute. Sometimes a smaller model thinking longer beats a bigger model thinking shorter. This has huge implications for deployment."

---

## PART 5: VENDOR APPROACHES (Slides 14-18)
*Estimated time: 20 minutes*

### Slide 14: Industry CoT Overview

> "Let's compare how different labs approach reasoning. This is where it gets interesting—there's genuine disagreement about the best approach.

> DeepSeek: Pure RL. Let reasoning emerge from outcome rewards.
> OpenAI: RLHF with process supervision. Human feedback on each step.
> Google: Prompting-first. Reasoning as emergent property of scale.
> Microsoft: Synthetic data. Curate perfect training examples.
> Alibaba/Qwen: Self-improvement. Model generates its own training data.

> Each reflects different beliefs about how reasoning should be induced."

### Slide 15: DeepSeek Approach

> "DeepSeek's philosophy is radical: human-defined reasoning patterns might actually *limit* model exploration. If we show the model how humans reason, it learns to imitate—but imitation has a ceiling.

> Instead, they apply RL directly to the base model with only outcome-based rewards. No SFT on reasoning traces. No process reward models. Just: 'Did you get the right answer?'

> GRPO makes this computationally feasible. The result was DeepSeek-R1-Zero—trained via pure RL, no supervised examples of reasoning whatsoever.

> What emerged? Self-verification, reflection, backtracking, even these 'Aha moments' where the model says things like 'Wait, let me reconsider...' None of this was explicitly trained. It emerged because it helps get correct answers."

### Slide 16: OpenAI Approach

> "OpenAI's approach is different. They believe in process supervision—rewarding not just the final answer but each intermediate step.

> The intuition: if you only reward outcomes, the model might learn hacky shortcuts that happen to work on training data but don't generalize. Process supervision ensures the reasoning itself is sound.

> Their 2023 paper 'Let's Verify Step by Step' showed PRMs outperforming outcome-based rewards on MATH benchmark: 78.2% vs lower with ORMs.

> The O1 series represents this philosophy scaled up. Heavy emphasis on verified reasoning steps, safety controls, and alignment.

> The downside? You need human annotators to label each step as correct or incorrect. That's expensive and doesn't scale as easily."

### Slide 17: Other Vendors

> "Google's position is that reasoning is an emergent capability of scale. Their original CoT paper showed it only works well on models above ~100B parameters. They emphasize prompting techniques over training modifications.

> Microsoft with Phi models takes a data-centric approach. Their claim: with perfect synthetic data, small models can outperform larger ones. Phi-4 at 14B parameters beats much larger models on reasoning benchmarks.

> Alibaba's Qwen team pursues self-improvement. The model generates reasoning traces, a reward model scores them, and the good ones become training data. Iterate.

> Each approach has merit. The field hasn't converged on a winner yet."

### Slide 18: Comparison Matrix

> "Let me summarize the comparison. This table shows approach, reward mechanism, and key innovation for each vendor.

> DeepSeek: Pure RL, outcome-based rewards, emergent 'Aha moments' without human supervision.
> OpenAI: RLHF, process supervision, granular step verification.
> Google: Prompting, exemplar-based, reasoning from scale.
> Microsoft: Synthetic data, quality-focused, small models that punch above weight.
> Qwen: Self-improvement, iterative RM updates, model guides its own training.

> My take? DeepSeek's results are the most surprising. That sophisticated reasoning emerges without supervision challenges assumptions about what models need to be taught."

---

## PART 6: DEEPSEEK DEEP DIVE (Slides 19-24)
*Estimated time: 25 minutes*

### Slide 19: R1-Zero: Proof of Concept

> "Let's go deep on DeepSeek's work because it's the most technically surprising result of the past year.

> R1-Zero started from DeepSeek-V3-Base—671 billion parameters, 37 billion active. No supervised fine-tuning. No examples of reasoning. Just the pre-trained base model.

> They applied GRPO with rule-based rewards. For math: regex match against ground truth. For code: execute tests. No neural reward models that could be gamed.

> Training: 10,400 steps, 1.6 epochs. Output length grew from 32K to 65K tokens as the model learned that longer thinking helps.

> Results on AIME 2024—a challenging high school math olympiad. Before RL: 15.6%. After RL: 71.0%. With majority voting: 86.7%, matching OpenAI's o1.

> This wasn't incremental improvement. The model went from barely functional to competitive with the best in the world."

### Slide 20: R1 4-Stage Pipeline

> "R1-Zero proved the concept but had issues. Poor readability—outputs were hard to follow. Language mixing—Chinese and English jumbled together. Weak performance on non-reasoning tasks.

> DeepSeek-R1 uses a four-stage pipeline to fix these while preserving the reasoning capability.

> Stage 1: Cold Start SFT. Thousands of curated long CoT examples. Not to teach reasoning—R1-Zero showed that emerges from RL—but to establish readable format. Think of it as teaching the model to express its reasoning clearly.

> Stage 2: Reasoning-Oriented RL. Large-scale GRPO on math, coding, science, logic. Plus language consistency rewards to prevent mixing.

> Stage 3: Rejection Sampling. Generate 600K reasoning samples, filter for quality. Add 200K non-reasoning samples. SFT on this combined dataset.

> Stage 4: All-Scenario RL. Final GRPO combining rule-based rewards for reasoning with model-based rewards for helpfulness and safety.

> The result is a model that reasons as well as R1-Zero but generates human-readable outputs."

### Slide 21: The Aha Moment

> "This slide shows my favorite finding from the DeepSeek research—the 'Aha moment.'

> Around training step 8,000, researchers observed a qualitative shift in model behavior. The model started using words like 'wait,' 'check,' 'reevaluate.' It began pausing mid-generation, reconsidering its approach, catching its own errors.

> Here's an actual example from the paper. Initial attempt: 'Let me calculate... 24 × 3 = 72...' Then an error. Then: 'Wait, wait. Wait. That's an aha moment I need to reevaluate...' Self-correction. Correct solution.

> This was NOT programmed. Nobody trained the model to say 'wait.' It emerged because self-reflection improves final answers, and the RL reward signal encouraged behaviors that improve final answers.

> Three stats: Step ~8,000 when it emerged. 5x increase in accuracy after emergence. Zero human examples needed.

> This is emergent cognition. The model discovered metacognition through reward optimization."

### Slide 22: Distillation Results

> "Here's a crucial finding for practical deployment: distillation beats direct RL on smaller models.

> Compare two 32B parameter models. R1-Zero-Qwen-32B, trained via direct RL from scratch: 47.0% on AIME. R1-Distill-Qwen-32B, distilled from the large R1 model: 72.6% on AIME.

> That's a 25 percentage point gap. Same architecture, same size, very different training approaches.

> Why? The hypothesis is that reasoning patterns are easier to imitate than to discover. The large model did the hard work of discovering how to reason through RL. Smaller models can then learn by imitation.

> This has huge practical implications. You don't need to run expensive RL on every model. Train one large model via RL, then distill to smaller models for deployment.

> DeepSeek released distilled models from 1.5B to 70B parameters. Even the 7B model achieves 55.5% on AIME—impressive for a model that small."

### Slide 23: Model Family Evolution

> "Let's trace how DeepSeek got here. This wasn't overnight—it's 18 months of systematic progress.

> January 2024: DeepSeek-Coder. Repository-level code training. Important because code data helps mathematical reasoning.

> February 2024: DeepSeekMath. This is where GRPO was introduced. 120B math tokens curated from web data. 51.7% on MATH benchmark.

> May 2024: DeepSeek-V2. MLA attention with 93.3% KV cache compression. This made large context lengths practical.

> December 2024: DeepSeek-V3. The base model for R1. 14.8 trillion tokens of pre-training. Multi-token prediction.

> January 2025: DeepSeek-R1. Pure RL reasoning emergence.

> Key insight: GRPO didn't appear out of nowhere. It was developed for math training in early 2024, refined over multiple model generations, then applied at scale for R1.

> Also note: code training enhances math reasoning. DeepSeekMath was initialized from Coder-Base. They found it improved not just math but general reasoning."

### Slide 24: What Didn't Work

> "Science is also about negative results. What didn't work for DeepSeek?

> Monte Carlo Tree Search. MCTS works great for games with discrete action spaces. But token generation has exponentially larger branching factors. Every token is a choice, and sequences are thousands of tokens long. The search space explodes.

> Process Reward Models. OpenAI showed PRMs help—78.2% vs ORMs on MATH. But DeepSeek found three issues: hard to define fine-grained steps for general reasoning, hard to determine intermediate step correctness, and susceptible to reward hacking. At scale, the overhead wasn't worth it.

> R1-Zero limitations. Pure RL produced reasoning but with practical issues: poor readability, language mixing, weak on non-reasoning tasks. These required the 4-stage pipeline to fix.

> The lesson: pure RL proves reasoning can emerge, but production models need hybrid approaches. The emergence is real; the engineering to make it practical is substantial."

---

## PART 7: COT EVOLUTION (Slide 25)
*Estimated time: 5 minutes*

### Slide 25: CoT Evolution

> "Let me synthesize the evolution of Chain-of-Thought from pre-training to production.

> Pre-training: Latent capability. Models trained on math and code develop internal representations of reasoning, but they're not activated by default. The capability exists in the weights but needs to be elicited.

> Pure RL: Emergent CoT. R1-Zero shows that RL with outcome rewards can activate and amplify these latent capabilities. The model discovers that generating explicit reasoning traces improves final answers.

> Cold Start + RL: Refined CoT. The full R1 pipeline adds formatting constraints and multi-task capability while preserving the emergent reasoning.

> Key metrics to remember: DeepSeek-V3 pre-training was 14.8 trillion tokens. R1-Zero RL was just 1.6 epochs—a tiny fraction of that compute. The reasoning capability was always latent; RL just surfaced it."

---

## PART 8: APPLICATIONS (Slides 26-27)
*Estimated time: 10 minutes*

### Slide 26: NOC Applications

> "Let's ground this in practical applications. Network Operations Centers are perfect use cases for reasoning models.

> NOC tasks typically involve multi-step diagnosis. An alert fires. You need to gather data, correlate symptoms, hypothesize root causes, verify, and remediate. This is exactly the kind of systematic reasoning these models excel at.

> Example workflow: Model receives an alert about high latency. It reasons: 'First, I should check which services are affected. Looking at the metrics... the database cluster shows elevated response times. Let me correlate with recent changes... a deployment happened 30 minutes ago. Checking the deployment logs...'

> This isn't pattern matching—it's structured investigation. The model is explicitly reasoning through the diagnostic process."

### Slide 27: Config Generation

> "Another application: network configuration generation. This requires understanding constraints, protocols, and interdependencies.

> A reasoning model doesn't just generate configs—it explains why each setting is correct. 'For this BGP peering, I need to set the remote AS to 65001 because that's the provider's AS number. The route map should filter RFC1918 space because this is an internet-facing peer. Setting hold time to 90 seconds because...'

> Verification becomes tractable. Instead of blindly trusting generated configs, you can audit the reasoning. If the logic is sound, the config is likely correct.

> This is where process transparency matters. In production systems, you want to understand *why* a model made a decision, not just what decision it made."

---

## PART 9: FUTURE & CHALLENGES (Slides 28-30)
*Estimated time: 10 minutes*

### Slide 28: Limitations

> "Let's be honest about limitations. These models are impressive but not infallible.

> Hallucination persists. Reasoning models can generate plausible-looking reasoning chains that lead to wrong answers. The chain might be internally consistent but start from false premises.

> Compute cost is significant. Long reasoning traces mean many tokens generated. Inference costs scale linearly with output length. For some applications, a 10,000 token reasoning trace is prohibitive.

> Verification remains hard. For math and code, we can check answers. But for open-ended reasoning—legal arguments, medical diagnoses, strategic decisions—automated verification is an unsolved problem.

> The models are still fundamentally autocomplete systems. They predict likely next tokens. The reasoning is emergent from that process, but it's not human-like cognition."

### Slide 29: Future Directions

> "Where is this heading? Several exciting directions.

> Longer reasoning traces. Current models top out around 64K tokens of reasoning. What happens with 256K? 1M? Does reasoning continue to improve?

> Multi-modal reasoning. Combining text reasoning with visual or structured data understanding. Reason about diagrams, tables, charts.

> Formal verification integration. Can we couple neural reasoning with symbolic verification? Generate a proof sketch, verify with a proof assistant, iterate.

> More efficient training. GRPO reduced costs 50%. Can we do better? Reduce it another 50%? Make RL-based reasoning training accessible to academic labs?

> Specialization vs generalization. Do we want one model that reasons about everything, or specialized reasoning models for math, code, law, medicine?"

### Slide 30: Deployment Roadmap

> "Practical deployment considerations.

> Start with constrained domains. Math, code, formal logic—where answers are verifiable. Build confidence before expanding.

> Use distilled models. The 7B and 14B distilled models are surprisingly capable. Start small, scale up as needed.

> Implement verification layers. Don't trust reasoning blindly. Build automated checks where possible, human review for high-stakes decisions.

> Monitor for drift. Reasoning quality can degrade with distribution shift. Track accuracy metrics over time.

> Plan for compute costs. Long reasoning traces are expensive. Budget appropriately, consider caching common reasoning patterns."

---

## PART 10: PRACTICE & CONCLUSION (Slides 31-35)
*Estimated time: 15 minutes*

### Slide 31: Hands-On Exercise

> "Let's do a practical exercise. I want you to try prompting a reasoning model—Claude, GPT-4, or DeepSeek if you have access.

> Task: Take a multi-step technical problem from your domain. Network troubleshooting, algorithm design, system architecture.

> First, ask for a direct answer without CoT. Note the response quality.

> Then, ask the same question but request step-by-step reasoning. Compare.

> Finally, try the 'wait, let me reconsider' technique. Ask the model to generate reasoning, then explicitly prompt it to double-check its work.

> What do you observe? Where does reasoning help? Where does it fail?"

### Slide 32: Key Takeaways

> "Three pillars to remember from today.

> First: Reasoning can emerge through RL without explicit supervision. DeepSeek proved this with R1-Zero. We don't need to teach models how humans reason—we can create conditions where reasoning emerges as the optimal strategy.

> Second: GRPO makes this practical. By eliminating the critic model and using group-relative advantages, DeepSeek reduced compute requirements by half. This is what enables reasoning training at scale.

> Third: Distillation transfers reasoning effectively. Train one large model via RL, distill to smaller models for deployment. The 25 percentage point gap between distillation and direct RL on small models is striking.

> The evolution: Prompting (2022) → RLHF with PRMs (2023) → Pure RL emergence (2025). The field moves fast.

> Finally, note that DeepSeek open-sourced everything—models, training methodology, 800K distillation samples, all under MIT license. This is a gift to the research community."

### Slide 33: Paper References

> "For your further reading, here are the key papers.

> Core DeepSeek: The R1 paper (2501.12948) is essential. Also read the V3 technical report and the DeepSeekMath paper where GRPO was introduced.

> Foundational work: OpenAI's 'Let's Verify Step by Step' for process supervision. The original CoT paper by Wei et al. STaR for self-taught reasoning. PPO for understanding the RL baseline.

> Related: Microsoft's Phi-4 for the synthetic data approach. Qwen2.5-Math for self-improvement. Test-time compute scaling papers.

> I've included links to GitHub, HuggingFace, and API documentation. The models are available for you to experiment with."

### Slide 34: Resources

> "Additional resources for hands-on work.

> HuggingFace has all the DeepSeek models—R1, R1-Zero, and the distilled variants from 1.5B to 70B. The API is available for those who want to try without local hardware.

> The training code is on GitHub if you want to understand or reproduce the methodology.

> I recommend starting with the distilled 7B or 14B models—they run on consumer GPUs and are surprisingly capable."

### Slide 35: Thank You

> "That's the end of our formal presentation. Let me summarize the key message:

> We're witnessing a fundamental shift in how AI systems learn to reason. The discovery that sophisticated reasoning behaviors emerge through pure reinforcement learning—without human demonstration—opens new research directions and challenges our assumptions about what neural networks need to be taught.

> The practical implications are significant. Reasoning models aren't just better at benchmarks—they're qualitatively different in how they approach problems. For complex technical domains like network operations, this means AI systems that can genuinely assist with diagnosis, planning, and problem-solving.

> Questions? I'm happy to go deeper on any topic we covered."

---

## Q&A PREPARATION

**Anticipated questions and suggested responses:**

**Q: How do reasoning models handle hallucination?**
> "They're not immune. The reasoning chain can be internally consistent but start from false premises. Verification layers are essential. In verifiable domains like math and code, we can check answers. In open domains, human review remains necessary for high-stakes decisions."

**Q: Why did DeepSeek choose outcome-based over process-based rewards?**
> "They cite three issues with PRMs: difficulty defining fine-grained steps, challenge determining intermediate correctness, and susceptibility to reward hacking. At their scale, the annotation overhead and hacking risks outweighed the benefits OpenAI demonstrated on smaller setups."

**Q: Can these techniques work for non-English languages?**
> "Yes, but with caveats. R1-Zero actually exhibited language mixing—switching between Chinese and English mid-reasoning. The full R1 pipeline adds language consistency rewards to fix this. Multilingual reasoning is an active research area."

**Q: What's the compute cost comparison between reasoning models and standard LLMs?**
> "Inference is more expensive due to longer outputs—a 10,000 token reasoning trace costs roughly 10x a 1,000 token direct answer. But you often get qualitatively better results. The tradeoff depends on task difficulty and accuracy requirements."

**Q: How do I choose between model sizes for deployment?**
> "Start with distilled 7B or 14B for prototyping—they're surprisingly capable and run on consumer GPUs. Move to 32B or larger for production if accuracy requirements justify the cost. Benchmark on your specific tasks; general benchmarks don't always predict domain-specific performance."

---

## PRESENTATION TIPS

1. **Pace yourself:** This is dense material. Allow time for questions after each major section.

2. **Use the slides as scaffolding:** The slides are information-dense. Your verbal delivery should add context and intuition, not just read the text.

3. **Encourage interaction:** Master's students should engage with the material. Pause for questions, ask for their intuitions before revealing answers.

4. **Connect to their research:** Ask students how these techniques might apply to their thesis topics.

5. **Acknowledge uncertainty:** This is cutting-edge research. It's okay to say "we don't fully understand why this works" or "this is still debated."

6. **Demo if possible:** If you have API access, live demos are powerful. Show the model reasoning through a problem in real-time.

---

*Last updated: January 2025*
*Presentation covers research through DeepSeek-R1 (January 2025)*
