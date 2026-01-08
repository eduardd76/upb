#!/usr/bin/env python3
"""
Generate PowerPoint presentation for AI Reasoning Models course
"""

from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.oxml.ns import nsmap
from pptx.oxml import parse_xml

class RgbColor:
    """Simple RGB color class"""
    def __init__(self, r, g, b):
        self.r = r
        self.g = g
        self.b = b
    
    def __str__(self):
        return f"{self.r:02x}{self.g:02x}{self.b:02x}"

# Colors (dark theme)
BG_COLOR = RgbColor(13, 17, 23)  # Dark background
PRIMARY = RgbColor(56, 189, 248)  # Cyan
SECONDARY = RgbColor(168, 85, 247)  # Purple
ACCENT = RgbColor(52, 211, 153)  # Green
TEXT_WHITE = RgbColor(255, 255, 255)
TEXT_MUTED = RgbColor(156, 163, 175)
CARD_BG = RgbColor(30, 41, 59)

def set_slide_background(slide, color=BG_COLOR):
    """Set slide background color"""
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = color

def add_title_text(slide, text, top, font_size=44, color=TEXT_WHITE, bold=True):
    """Add a title text box"""
    txBox = slide.shapes.add_textbox(Inches(0.5), Inches(top), Inches(12.5), Inches(1))
    tf = txBox.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = text
    p.font.size = Pt(font_size)
    p.font.color.rgb = color
    p.font.bold = bold
    p.alignment = PP_ALIGN.CENTER
    return txBox

def add_subtitle(slide, text, top, font_size=20, color=TEXT_MUTED):
    """Add subtitle text"""
    txBox = slide.shapes.add_textbox(Inches(0.5), Inches(top), Inches(12.5), Inches(0.6))
    tf = txBox.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = text
    p.font.size = Pt(font_size)
    p.font.color.rgb = color
    p.alignment = PP_ALIGN.CENTER
    return txBox

def add_body_text(slide, text, left, top, width, height, font_size=16, color=TEXT_WHITE):
    """Add body text box"""
    txBox = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(width), Inches(height))
    tf = txBox.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = text
    p.font.size = Pt(font_size)
    p.font.color.rgb = color
    return txBox

def add_bullet_points(slide, points, left, top, width, height, font_size=16, color=TEXT_WHITE):
    """Add bullet point list"""
    txBox = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(width), Inches(height))
    tf = txBox.text_frame
    tf.word_wrap = True
    
    for i, point in enumerate(points):
        if i == 0:
            p = tf.paragraphs[0]
        else:
            p = tf.add_paragraph()
        p.text = f"• {point}"
        p.font.size = Pt(font_size)
        p.font.color.rgb = color
        p.space_after = Pt(8)
    return txBox

def add_card(slide, title, content, left, top, width, height, accent_color=PRIMARY):
    """Add a card-style content box"""
    # Card background
    shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(height))
    shape.fill.solid()
    shape.fill.fore_color.rgb = CARD_BG
    shape.line.color.rgb = accent_color
    shape.line.width = Pt(2)
    
    # Title
    title_box = slide.shapes.add_textbox(Inches(left + 0.2), Inches(top + 0.15), Inches(width - 0.4), Inches(0.4))
    tf = title_box.text_frame
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = accent_color
    
    # Content
    content_box = slide.shapes.add_textbox(Inches(left + 0.2), Inches(top + 0.5), Inches(width - 0.4), Inches(height - 0.6))
    tf = content_box.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = content
    p.font.size = Pt(12)
    p.font.color.rgb = TEXT_MUTED

def create_presentation():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    
    blank_layout = prs.slide_layouts[6]  # Blank layout
    
    # ========== SLIDE 1: Title ==========
    slide = prs.slides.add_slide(blank_layout)
    set_slide_background(slide)
    add_title_text(slide, "Reasoning Models", 1.5, font_size=60)
    
    # Gradient subtitle
    txBox = slide.shapes.add_textbox(Inches(0.5), Inches(2.5), Inches(12.5), Inches(1))
    tf = txBox.text_frame
    p = tf.paragraphs[0]
    p.text = "From LLM Foundations to NOC Automation"
    p.font.size = Pt(36)
    p.font.color.rgb = PRIMARY
    p.alignment = PP_ALIGN.CENTER
    
    add_subtitle(slide, "Master-Level Course • Politehnica Bucharest", 3.8, font_size=24)
    add_subtitle(slide, "35 Slides • 2 Hours • Hands-On Labs", 4.5, font_size=18, color=PRIMARY)
    
    # ========== SLIDE 2: Learning Objectives ==========
    slide = prs.slides.add_slide(blank_layout)
    set_slide_background(slide)
    add_title_text(slide, "Learning Objectives", 0.5)
    add_subtitle(slide, "What you'll master by the end of this session", 1.1)
    
    objectives = [
        "Understand the architectural foundations: Transformers, MoE, and training pipelines",
        "Master reasoning techniques: Chain-of-Thought, Self-Consistency, Tree-of-Thoughts",
        "Learn the RLVR paradigm and GRPO algorithm for training reasoning",
        "Compare vendor approaches: DeepSeek, OpenAI, Google, Microsoft, Alibaba",
        "Apply reasoning models to NOC automation use cases"
    ]
    add_bullet_points(slide, objectives, 1, 2, 11, 4, font_size=20)
    
    # ========== SLIDE 3: LLM Foundations ==========
    slide = prs.slides.add_slide(blank_layout)
    set_slide_background(slide)
    add_title_text(slide, "LLM Foundations", 0.5)
    add_subtitle(slide, "The building blocks of modern language models", 1.1)
    
    add_card(slide, "Core Architecture", "Transformer-based models with self-attention mechanisms enabling parallel processing and long-range dependencies", 0.5, 2, 4, 2.2, PRIMARY)
    add_card(slide, "Training Pipeline", "Pre-training → Supervised Fine-Tuning → RLHF → RLVR (Reinforcement Learning with Verifiable Rewards)", 4.7, 2, 4, 2.2, SECONDARY)
    add_card(slide, "Scale Matters", "Reasoning capabilities emerge at scale: 100B+ parameters, trillions of training tokens", 8.9, 2, 4, 2.2, ACCENT)
    
    add_body_text(slide, "Key Question: Is next-token prediction enough for reasoning, or do we need something more?", 1, 5, 11, 1, font_size=18, color=PRIMARY)
    
    # ========== SLIDE 4: Transformer Architecture ==========
    slide = prs.slides.add_slide(blank_layout)
    set_slide_background(slide)
    add_title_text(slide, "Transformer Architecture", 0.5)
    add_subtitle(slide, "The foundation of all modern LLMs", 1.1)
    
    components = [
        "Multi-head attention: Learn different relationship types simultaneously",
        "Self-attention: Each token attends to every other token in sequence",
        "Positional encoding: Preserve sequence order information",
        "Feed-forward networks: Process attention outputs"
    ]
    add_bullet_points(slide, components, 0.5, 2, 6, 3, font_size=18)
    
    add_card(slide, "Why This Matters for Reasoning", "Self-attention enables the model to 'look back' at its own previous outputs. When generating Chain-of-Thought, the model can reference earlier reasoning steps.", 7, 2, 5.5, 2.5, ACCENT)
    
    # ========== SLIDE 5: Training Pipeline Evolution ==========
    slide = prs.slides.add_slide(blank_layout)
    set_slide_background(slide)
    add_title_text(slide, "Training Pipeline Evolution", 0.5)
    add_subtitle(slide, "The evolution from base models to reasoning capabilities", 1.1)
    
    # Pipeline stages
    stages = [
        ("Pre-training", "Raw text", "Billions of tokens", "Base model"),
        ("SFT", "Instruction pairs", "10K-100K", "Assistant"),
        ("RLHF", "Human preferences", "10K-50K", "Aligned model"),
        ("RLVR", "Verifiable problems", "Millions", "Reasoning model")
    ]
    
    for i, (name, data, scale, output) in enumerate(stages):
        left = 0.5 + i * 3.2
        add_card(slide, name, f"Data: {data}\nScale: {scale}\nOutput: {output}", left, 2, 2.8, 2, [PRIMARY, SECONDARY, ACCENT, PRIMARY][i])
    
    add_body_text(slide, "2025 Breakthrough: DeepSeek R1 demonstrated that reasoning emerges from RL on verifiable tasks, NOT just from scaling model parameters.", 0.5, 5, 12, 1, font_size=16, color=ACCENT)
    
    # ========== SLIDE 6: Mixture of Experts ==========
    slide = prs.slides.add_slide(blank_layout)
    set_slide_background(slide)
    add_title_text(slide, "Mixture of Experts (MoE)", 0.5)
    add_subtitle(slide, "Sparse activation enables massive scale with reasonable compute", 1.1)
    
    add_card(slide, "DeepSeek V3", "671B parameters total, only 37B active per token\nTraining cost: ~$5.5M vs $100M+ for dense models", 0.5, 2, 5.5, 2, PRIMARY)
    add_card(slide, "Cost Reduction", "~$5M training vs $50-500M for dense models of similar capability", 0.5, 4.2, 5.5, 1.5, SECONDARY)
    
    add_card(slide, "Router Network", "Selects top-k experts per token\nTypically k=2 active experts\nEnables scale without proportional compute", 6.5, 2, 6, 3.7, ACCENT)
    
    # ========== SLIDE 7: What is Reasoning? ==========
    slide = prs.slides.add_slide(blank_layout)
    set_slide_background(slide)
    add_title_text(slide, 'What is "Reasoning" in LLMs?', 0.5)
    add_subtitle(slide, "Systematic problem decomposition with verifiable logic", 1.1)
    
    add_card(slide, "Standard Generation", "• Direct answer from patterns\n• Single forward pass\n• Memorized knowledge\n• Fast, cheap", 0.5, 2, 5.5, 2.5, TEXT_MUTED)
    add_card(slide, "Reasoning Behavior", "• Step-by-step breakdown\n• Chain-of-thought processing\n• Derived conclusions\n• Slower, more accurate", 7, 2, 5.5, 2.5, ACCENT)
    
    add_body_text(slide, "Definition: The ability to decompose complex problems into steps, maintain consistent logic chains, and arrive at verifiable solutions.", 0.5, 5, 12, 1, font_size=18, color=PRIMARY)
    
    # ========== SLIDE 8: Chain-of-Thought ==========
    slide = prs.slides.add_slide(blank_layout)
    set_slide_background(slide)
    add_title_text(slide, "Chain-of-Thought (CoT) Prompting", 0.5)
    add_subtitle(slide, "Breaking down problems into explicit reasoning steps", 1.1)
    
    add_card(slide, "Question", "How many usable IPs in 192.168.1.0/26?", 0.5, 2, 5.5, 1.2, TEXT_MUTED)
    add_card(slide, "CoT Response", "1. /26 = 26 network bits, 6 host bits (32-26=6)\n2. Total addresses = 2^6 = 64\n3. Usable = 64 - 2 = 62\n4. Network: .0, Broadcast: .63\n5. Range: .1 to .62 ✓\n\nAnswer: 62 usable IP addresses", 0.5, 3.4, 5.5, 3, ACCENT)
    
    benefits = [
        "Transparency: Audit the reasoning process",
        "Accuracy: Catches errors in intermediate steps",
        "Generalization: Works on novel problems"
    ]
    add_bullet_points(slide, benefits, 7, 2.5, 5.5, 3, font_size=16)
    
    # ========== SLIDE 9: Self-Consistency ==========
    slide = prs.slides.add_slide(blank_layout)
    set_slide_background(slide)
    add_title_text(slide, "Self-Consistency", 0.5)
    add_subtitle(slide, "Multiple reasoning paths, majority vote on answer", 1.1)
    
    add_body_text(slide, "Sample multiple CoT solutions → Extract answers → Return most frequent answer", 1, 2, 11, 0.8, font_size=20, color=PRIMARY)
    
    add_card(slide, "Why It Works", "Errors are inconsistent - different wrong paths lead to different wrong answers.\nCorrect reasoning tends to converge on the same answer.", 0.5, 3, 6, 2, ACCENT)
    add_card(slide, "Trade-off", "Higher accuracy but N× compute cost.\nTypically sample 5-64 reasoning paths.", 7, 3, 5.5, 2, SECONDARY)
    
    # ========== SLIDE 10: Tree-of-Thoughts ==========
    slide = prs.slides.add_slide(blank_layout)
    set_slide_background(slide)
    add_title_text(slide, "Tree-of-Thoughts", 0.5)
    add_subtitle(slide, "Exploring multiple reasoning branches with evaluation and pruning", 1.1)
    
    add_body_text(slide, "Generate multiple candidate next-steps → Evaluate each → Prune unpromising → Continue search", 0.5, 2, 12, 0.8, font_size=18, color=PRIMARY)
    
    methods = [
        "Breadth-First Search: Explore all options at each level",
        "Depth-First Search: Go deep on promising paths first",
        "Beam Search: Keep top-k candidates at each step"
    ]
    add_bullet_points(slide, methods, 0.5, 3, 6, 2.5, font_size=16)
    
    add_card(slide, "Best For", "Problems requiring exploration and backtracking:\n• Puzzles\n• Planning\n• Mathematical proofs", 7, 3, 5.5, 2.5, ACCENT)
    
    # ========== SLIDE 11: RLVR Paradigm ==========
    slide = prs.slides.add_slide(blank_layout)
    set_slide_background(slide)
    add_title_text(slide, "RLVR: Reinforcement Learning with Verifiable Rewards", 0.5)
    add_subtitle(slide, "Train reasoning through outcome-based rewards", 1.1)
    
    add_card(slide, "The Insight", "For math, code, and logic: we can automatically verify if answers are correct.\nNo need for human feedback - use ground truth!", 0.5, 2, 6, 2, PRIMARY)
    add_card(slide, "The Method", "Reward correct final answers, ignore the process.\nLet the model discover HOW to reason.", 7, 2, 5.5, 2, SECONDARY)
    
    rewards = [
        "Math: Regex match against ground truth",
        "Code: Execute tests, check pass/fail",
        "Logic: Verify solution satisfies constraints"
    ]
    add_bullet_points(slide, rewards, 0.5, 4.5, 6, 2, font_size=16)
    
    add_body_text(slide, "Key: We're not teaching HOW to reason. We create an environment where reasoning EMERGES as the optimal strategy.", 0.5, 6.2, 12, 0.6, font_size=16, color=ACCENT)
    
    # ========== SLIDE 12: GRPO Algorithm ==========
    slide = prs.slides.add_slide(blank_layout)
    set_slide_background(slide)
    add_title_text(slide, "GRPO: Group Relative Policy Optimization", 0.5)
    add_subtitle(slide, "DeepSeek's key algorithmic innovation for efficient RL", 1.1)
    
    add_card(slide, "The Problem with PPO", "Requires 4 models: Policy, Reference, Reward, Critic\nCritic model doubles memory requirements", 0.5, 2, 5.5, 1.8, TEXT_MUTED)
    add_card(slide, "GRPO Solution", "Eliminate critic model entirely!\nEstimate advantages from within-group comparisons", 7, 2, 5.5, 1.8, ACCENT)
    
    add_body_text(slide, "Formula: Aᵢ = (rᵢ - mean(r)) / std(r)", 3, 4.2, 7, 0.6, font_size=24, color=PRIMARY)
    add_body_text(slide, "For each prompt, generate G outputs. Advantage = how much better than group average.", 1, 4.9, 11, 0.6, font_size=16, color=TEXT_MUTED)
    
    add_card(slide, "Result", "~50% memory reduction vs PPO\nEnables RL training on 671B parameter models", 3, 5.7, 7, 1.2, ACCENT)
    
    # ========== SLIDE 13: Inference Compute Scaling ==========
    slide = prs.slides.add_slide(blank_layout)
    set_slide_background(slide)
    add_title_text(slide, "Inference Compute Scaling", 0.5)
    add_subtitle(slide, "Longer thinking = better answers", 1.1)
    
    add_card(slide, "Traditional Scaling", "Bigger models = better results\nBut training and inference costs scale too", 0.5, 2, 5.5, 1.8, TEXT_MUTED)
    add_card(slide, "Test-Time Scaling", "Let models think longer (more tokens)\nSmaller model + more thinking can beat larger model", 7, 2, 5.5, 1.8, ACCENT)
    
    add_body_text(slide, "DeepSeek-R1 outputs can be 10,000+ tokens of reasoning for complex problems.", 0.5, 4.3, 12, 0.6, font_size=18, color=PRIMARY)
    
    add_card(slide, "Implication", "Trade-off frontier between model scale and inference compute.\nCan deploy smaller, cheaper models that 'think harder'.", 2, 5.2, 9, 1.5, SECONDARY)
    
    # ========== SLIDE 14: Industry CoT Overview ==========
    slide = prs.slides.add_slide(blank_layout)
    set_slide_background(slide)
    add_title_text(slide, "Industry CoT Approaches: Overview", 0.5)
    add_subtitle(slide, "How leading AI labs approach Chain-of-Thought reasoning", 1.1)
    
    vendors = [
        ("DeepSeek", "Pure RL", PRIMARY),
        ("OpenAI", "RLHF + Process", SECONDARY),
        ("Google", "Prompting", ACCENT),
        ("Microsoft", "Synthetic Data", RgbColor(234, 179, 8)),
        ("Alibaba", "Self-Improve", RgbColor(236, 72, 153))
    ]
    
    for i, (name, approach, color) in enumerate(vendors):
        left = 0.5 + i * 2.5
        add_card(slide, name, approach, left, 2, 2.2, 1.5, color)
    
    add_card(slide, "Key Differentiators", "Reward: Outcome-based (DeepSeek) vs Process-based (OpenAI)\nPhilosophy: Scale-first (Google) vs Data-first (Microsoft) vs RL-first (DeepSeek)", 0.5, 4, 12, 2, PRIMARY)
    
    # ========== SLIDE 15: DeepSeek Approach ==========
    slide = prs.slides.add_slide(blank_layout)
    set_slide_background(slide)
    add_title_text(slide, "DeepSeek: Pure RL Approach", 0.5)
    add_subtitle(slide, "Emergent reasoning via Reinforcement Learning without human priors", 1.1)
    
    add_card(slide, "Core Philosophy", "Human-defined reasoning patterns LIMIT model exploration.\nInstead: incentivize reasoning through RL, bypassing traditional SFT.", 0.5, 2, 6, 2, PRIMARY)
    
    add_card(slide, "GRPO vs PPO", "PPO: 4 models, memory intensive\nGRPO: No value model, 50% memory reduction", 0.5, 4.2, 6, 1.8, SECONDARY)
    
    add_card(slide, "Evolution", "R1-Zero: Pure RL, emergent behaviors\n(Self-verification, backtracking, 'Aha moments')\n\nR1: Added cold start for readability", 7, 2, 5.5, 4, ACCENT)
    
    # ========== SLIDE 16: OpenAI Approach ==========
    slide = prs.slides.add_slide(blank_layout)
    set_slide_background(slide)
    add_title_text(slide, "OpenAI: RLHF & Process Supervision", 0.5)
    add_subtitle(slide, "Human alignment through granular step-by-step verification", 1.1)
    
    add_card(slide, "Core Philosophy", "Align models with human intent using RLHF.\nProcess supervision: reward each step, not just final answer.", 0.5, 2, 6, 2, SECONDARY)
    
    add_card(slide, "Process vs Outcome", "Outcome: Judge final answer only\nProcess: Judge each intermediate step ✓/✗\n\nResult: 78.2% on MATH with PRMs", 7, 2, 5.5, 2.5, ACCENT)
    
    add_card(slide, "Trade-off", "More reliable reasoning but requires extensive human annotation.\nDoesn't scale as easily as outcome-based approaches.", 2.5, 5, 8, 1.5, TEXT_MUTED)
    
    # ========== SLIDE 17: Other Vendors ==========
    slide = prs.slides.add_slide(blank_layout)
    set_slide_background(slide)
    add_title_text(slide, "Google, Microsoft & Alibaba Approaches", 0.5)
    add_subtitle(slide, "Scale-first, Data-first, and Self-improvement strategies", 1.1)
    
    add_card(slide, "Google - Scale & Prompting", "Reasoning is emergent at >100B params\nFew-shot prompting unlocks latent capabilities\nNo training modification needed", 0.5, 2, 4, 2.8, ACCENT)
    
    add_card(slide, "Microsoft - Synthetic Data", "Quality over quantity\nPhi-4: 14B beats much larger models\nStrategic curriculum learning", 4.7, 2, 4, 2.8, RgbColor(234, 179, 8))
    
    add_card(slide, "Alibaba (Qwen) - Self-Improve", "Model generates training data\nIterative RM updates\nSelf-improvement through entire pipeline", 8.9, 2, 4, 2.8, RgbColor(236, 72, 153))
    
    add_body_text(slide, "Common Thread: All recognize reasoning requires more than just scaling - the training recipe matters.", 0.5, 5.5, 12, 0.8, font_size=16, color=PRIMARY)
    
    # ========== SLIDE 18: Comparison Matrix ==========
    slide = prs.slides.add_slide(blank_layout)
    set_slide_background(slide)
    add_title_text(slide, "Vendor Comparison Summary", 0.5)
    add_subtitle(slide, "Side-by-side comparison of reasoning approaches", 1.1)
    
    # Table header
    add_body_text(slide, "Vendor          Approach          Reward             Key Innovation", 0.8, 2, 11.5, 0.5, font_size=16, color=PRIMARY)
    
    # Table rows
    rows = [
        "DeepSeek        Pure RL           Outcome-based      Emergent 'Aha moments'",
        "OpenAI          RLHF              Process-based      Step-by-step verification",
        "Google          Prompting         Exemplar-based     Emergence from scale",
        "Microsoft       Synthetic Data    Quality-focused    Small models beat big",
        "Qwen            Self-Improve      Iterative RM       Model guides own training"
    ]
    for i, row in enumerate(rows):
        add_body_text(slide, row, 0.8, 2.6 + i * 0.5, 11.5, 0.5, font_size=14, color=TEXT_MUTED)
    
    add_card(slide, "Most Novel", "DeepSeek's emergent reasoning without human supervision", 0.5, 5.3, 4, 1.2, PRIMARY)
    add_card(slide, "Most Reliable", "OpenAI's process supervision for math", 4.7, 5.3, 4, 1.2, SECONDARY)
    add_card(slide, "Most Efficient", "Microsoft's data-first small models", 8.9, 5.3, 4, 1.2, ACCENT)
    
    # ========== SLIDE 19: R1-Zero Proof of Concept ==========
    slide = prs.slides.add_slide(blank_layout)
    set_slide_background(slide)
    add_title_text(slide, "DeepSeek-R1-Zero: Proof of Concept", 0.5)
    add_subtitle(slide, "Proving reasoning emerges through reinforcement learning alone", 1.1)
    
    add_card(slide, "Base Model", "DeepSeek-V3-Base\n671B total parameters\n37B active per token", 0.5, 2, 4, 2.2, PRIMARY)
    
    add_card(slide, "Training Method", "• Pure RL - No supervised fine-tuning\n• Rule-based rewards - No neural RMs\n• 10,400 steps across 1.6 epochs\n• Output: 32K → 65K tokens", 4.7, 2, 4.2, 2.2, SECONDARY)
    
    add_card(slide, "AIME 2024 Results", "Before RL:         15.6%\nAfter RL (pass@1):  71.0%\nMajority voting:    86.7%\n\n→ Matches OpenAI o1!", 9.2, 2, 3.6, 2.2, ACCENT)
    
    add_body_text(slide, "Key Finding: Sophisticated reasoning emerged without explicit training - validating that human-defined patterns may limit exploration.", 0.5, 5, 12, 1, font_size=16, color=PRIMARY)
    
    # ========== SLIDE 20: 4-Stage Pipeline ==========
    slide = prs.slides.add_slide(blank_layout)
    set_slide_background(slide)
    add_title_text(slide, "DeepSeek-R1: The 4-Stage Pipeline", 0.5)
    add_subtitle(slide, "From R1-Zero's raw emergence to production-ready reasoning", 1.1)
    
    stages = [
        ("1. Cold Start SFT", "Bootstrap readable reasoning\nThousands of curated CoT examples", PRIMARY),
        ("2. Reasoning RL", "Large-scale GRPO training\nMath, coding, science, logic", SECONDARY),
        ("3. Rejection Sampling", "600K reasoning + 200K other\nQuality-filtered SFT", ACCENT),
        ("4. All-Scenario RL", "Final multi-objective GRPO\nRule + model rewards", RgbColor(234, 179, 8))
    ]
    
    for i, (title, content, color) in enumerate(stages):
        left = 0.3 + i * 3.2
        add_card(slide, title, content, left, 2, 3, 2.2, color)
    
    add_card(slide, "R1-Zero Issues Fixed", "Poor readability, language mixing, weak non-reasoning performance", 0.5, 4.8, 6, 1.2, RgbColor(239, 68, 68))
    add_card(slide, "R1 Result", "Production-ready reasoning with human-friendly formatting", 7, 4.8, 5.5, 1.2, ACCENT)
    
    # ========== SLIDE 21: Aha Moment ==========
    slide = prs.slides.add_slide(blank_layout)
    set_slide_background(slide)
    add_title_text(slide, 'The "Aha Moment" Phenomenon', 0.5)
    add_subtitle(slide, "Emergence of self-reflection and error correction during RL training", 1.1)
    
    add_card(slide, "What Happened at Step 8,000?", "• Sudden spike in 'wait' usage\n• Reflective vocabulary emerged\n  ('check', 'reevaluate', 'wait')\n• Self-correction behavior\n  (fixes own mistakes mid-reasoning)", 0.5, 2, 6, 3, RgbColor(234, 179, 8))
    
    add_card(slide, "Example Trajectory", "Initial: 'Let me calculate... 24 × 3 = 72...'\n\n❌ Error: '...so the answer is 72.'\n\n💡 Aha: 'Wait, wait. Wait. That's an aha\nmoment I need to reevaluate...'\n\n✓ Correct: 'The correct answer is 48.'", 7, 2, 5.5, 3.5, ACCENT)
    
    add_body_text(slide, "~8,000 training step   |   5× accuracy increase   |   0 human examples needed", 1, 6, 11, 0.5, font_size=18, color=PRIMARY)
    
    # ========== SLIDE 22: Distillation Results ==========
    slide = prs.slides.add_slide(blank_layout)
    set_slide_background(slide)
    add_title_text(slide, "Distillation Beats Direct RL", 0.5)
    add_subtitle(slide, "Knowledge distillation dramatically outperforms direct RL on smaller models", 1.1)
    
    add_card(slide, "Direct RL from Scratch", "DeepSeek-R1-Zero-Qwen-32B\n\n47.0%\nAIME 2024", 1.5, 2, 4.5, 2.5, TEXT_MUTED)
    add_card(slide, "Distillation from R1", "DeepSeek-R1-Distill-Qwen-32B\n\n72.6%\nAIME 2024", 7, 2, 4.5, 2.5, ACCENT)
    
    add_body_text(slide, "+25.6% improvement with distillation", 4, 4.7, 5, 0.5, font_size=24, color=PRIMARY)
    
    add_body_text(slide, "Model                    AIME    MATH-500  LiveCodeBench", 1, 5.5, 11, 0.4, font_size=14, color=PRIMARY)
    models = ["R1-Distill-Qwen-7B       55.5%   92.8%     37.6%",
              "R1-Distill-Qwen-14B      69.7%   93.9%     53.1%",
              "R1-Distill-Qwen-32B      72.6%   94.3%     57.2%",
              "R1-Distill-Llama-70B     70.0%   94.5%     57.5%"]
    for i, m in enumerate(models):
        add_body_text(slide, m, 1, 5.9 + i*0.35, 11, 0.35, font_size=12, color=TEXT_MUTED)
    
    # ========== SLIDE 23: Model Family Evolution ==========
    slide = prs.slides.add_slide(blank_layout)
    set_slide_background(slide)
    add_title_text(slide, "DeepSeek Model Family Evolution", 0.5)
    add_subtitle(slide, "From code to reasoning: the evolution timeline", 1.1)
    
    add_body_text(slide, "Model               Date      Key Contribution", 0.8, 2, 11.5, 0.4, font_size=16, color=PRIMARY)
    
    timeline = [
        "DeepSeek-Coder      Jan 2024   Repository-level code training",
        "DeepSeekMath        Feb 2024   Introduced GRPO; 51.7% MATH ★",
        "DeepSeek-V2         May 2024   MLA attention (93% KV compression)",
        "DeepSeek-Coder-V2   Jun 2024   338 languages; 75.7% MATH",
        "DeepSeek-V3         Dec 2024   14.8T tokens; distillation from R1",
        "DeepSeek-R1         Jan 2025   Pure RL reasoning emergence ★"
    ]
    for i, row in enumerate(timeline):
        color = PRIMARY if "★" in row else TEXT_MUTED
        add_body_text(slide, row, 0.8, 2.5 + i * 0.45, 11.5, 0.4, font_size=14, color=color)
    
    add_card(slide, "Key Insight", "GRPO from DeepSeekMath (Feb 2024) → scaled to R1 (Jan 2025)\nCode training enhances math reasoning!", 2, 5.5, 9, 1.2, ACCENT)
    
    # ========== SLIDE 24: What Didn't Work ==========
    slide = prs.slides.add_slide(blank_layout)
    set_slide_background(slide)
    add_title_text(slide, "What Didn't Work", 0.5)
    add_subtitle(slide, "Approaches that DeepSeek tried and abandoned during R1 development", 1.1)
    
    add_card(slide, "Monte Carlo Tree Search ❌", "Problem: Token generation creates exponentially larger search spaces than games.\n• Value model training challenging\n• Branching factor too high\n• Compute overhead not justified", 0.5, 2, 4, 2.8, RgbColor(239, 68, 68))
    
    add_card(slide, "Process Reward Models ⚠️", "Why DeepSeek avoided PRMs:\n1. Hard to define fine-grained steps\n2. Hard to verify intermediate correctness\n3. Susceptible to reward hacking", 4.7, 2, 4, 2.8, RgbColor(234, 179, 8))
    
    add_card(slide, "R1-Zero Limitations ⚠️", "Issues with pure RL:\n• Poor readability\n• Language mixing (CN/EN)\n• Weak non-reasoning tasks\n\n✓ Fixed by 4-stage pipeline", 8.9, 2, 4, 2.8, SECONDARY)
    
    add_body_text(slide, "Lesson: Pure RL proves reasoning emergence, but production models need hybrid approaches.", 0.5, 5.5, 12, 0.6, font_size=16, color=ACCENT)
    
    # ========== SLIDE 25: CoT Evolution ==========
    slide = prs.slides.add_slide(blank_layout)
    set_slide_background(slide)
    add_title_text(slide, "CoT Evolution: Pre-training to RL", 0.5)
    add_subtitle(slide, "How reasoning capabilities develop through the training pipeline", 1.1)
    
    add_card(slide, "Pre-Training: Latent", "Data: 14.8T tokens (math, code, text)\nCapability exists but not activated\nNeeds prompting to elicit", 0.5, 2, 4, 2.5, TEXT_MUTED)
    
    add_card(slide, "Pure RL: Emergent", "GRPO with outcome rewards\nModel discovers reasoning helps\nSpontaneous 'Aha moments'", 4.7, 2, 4, 2.5, SECONDARY)
    
    add_card(slide, "Cold Start + RL: Refined", "Readable formatting\nMulti-task capability\nProduction-ready output", 8.9, 2, 4, 2.5, ACCENT)
    
    add_body_text(slide, "Key Insight: Pre-training was 14.8T tokens. RL was just 1.6 epochs. Reasoning was always latent; RL surfaced it.", 0.5, 5.3, 12, 0.8, font_size=16, color=PRIMARY)
    
    # ========== SLIDE 26: NOC Applications ==========
    slide = prs.slides.add_slide(blank_layout)
    set_slide_background(slide)
    add_title_text(slide, "NOC Applications", 0.5)
    add_subtitle(slide, "Reasoning models for Network Operations Center automation", 1.1)
    
    add_card(slide, "Multi-Step Diagnosis", "Alert fires → Gather data → Correlate symptoms → Hypothesize root causes → Verify → Remediate\n\nThis is exactly what reasoning models excel at!", 0.5, 2, 6, 2.5, PRIMARY)
    
    add_card(slide, "Example Workflow", "Model: 'First, check affected services... Database cluster shows elevated response times. Correlating with recent changes... deployment 30 minutes ago. Checking deployment logs...'", 7, 2, 5.5, 2.5, ACCENT)
    
    add_body_text(slide, "This isn't pattern matching - it's structured investigation. The model explicitly reasons through diagnostics.", 0.5, 5.2, 12, 0.8, font_size=16, color=PRIMARY)
    
    # ========== SLIDE 27: Config Generation ==========
    slide = prs.slides.add_slide(blank_layout)
    set_slide_background(slide)
    add_title_text(slide, "Config Generation", 0.5)
    add_subtitle(slide, "Reasoning models explain WHY each setting is correct", 1.1)
    
    add_card(slide, "Traditional Generation", "Generate config based on patterns.\nNo explanation of choices.\nHard to verify correctness.", 0.5, 2, 5.5, 2, TEXT_MUTED)
    
    add_card(slide, "Reasoning Generation", "'For BGP peering, remote AS = 65001 because that's the provider's AS. Route map filters RFC1918 because this is internet-facing. Hold time 90s because...'\n\nVerifiable through reasoning audit!", 7, 2, 5.5, 2.5, ACCENT)
    
    add_body_text(slide, "Process transparency: Understand WHY a model made a decision, not just WHAT decision it made.", 0.5, 5, 12, 0.8, font_size=18, color=PRIMARY)
    
    # ========== SLIDE 28: Limitations ==========
    slide = prs.slides.add_slide(blank_layout)
    set_slide_background(slide)
    add_title_text(slide, "Limitations", 0.5)
    add_subtitle(slide, "Current challenges with reasoning models", 1.1)
    
    limitations = [
        "Hallucination persists: Plausible reasoning chains can lead to wrong answers",
        "Compute cost: 10,000 token reasoning trace = 10× inference cost",
        "Verification: Open-domain reasoning (law, medicine) lacks automated verification",
        "Not human cognition: Still fundamentally autocomplete systems"
    ]
    add_bullet_points(slide, limitations, 0.5, 2, 12, 3.5, font_size=18)
    
    add_body_text(slide, "These models are impressive but not infallible. Verification layers remain essential.", 0.5, 5.5, 12, 0.6, font_size=16, color=PRIMARY)
    
    # ========== SLIDE 29: Future Directions ==========
    slide = prs.slides.add_slide(blank_layout)
    set_slide_background(slide)
    add_title_text(slide, "Future Directions", 0.5)
    add_subtitle(slide, "Where reasoning model research is heading", 1.1)
    
    directions = [
        "Longer reasoning traces: 64K → 256K → 1M tokens of thinking?",
        "Multi-modal reasoning: Text + vision + structured data",
        "Formal verification: Neural reasoning + symbolic proof assistants",
        "More efficient training: Beyond 50% reduction from GRPO",
        "Specialization: Domain-specific reasoning models (math, code, law)"
    ]
    add_bullet_points(slide, directions, 0.5, 2, 12, 4, font_size=18)
    
    # ========== SLIDE 30: Deployment Roadmap ==========
    slide = prs.slides.add_slide(blank_layout)
    set_slide_background(slide)
    add_title_text(slide, "Deployment Roadmap", 0.5)
    add_subtitle(slide, "Practical considerations for production deployment", 1.1)
    
    steps = [
        "Start with constrained domains: Math, code, logic (verifiable answers)",
        "Use distilled models: 7B/14B are surprisingly capable, run on consumer GPUs",
        "Implement verification layers: Automated checks + human review for high-stakes",
        "Monitor for drift: Track accuracy metrics over time",
        "Plan for compute costs: Long reasoning traces are expensive"
    ]
    add_bullet_points(slide, steps, 0.5, 2, 12, 4, font_size=18)
    
    # ========== SLIDE 31: Hands-On Exercise ==========
    slide = prs.slides.add_slide(blank_layout)
    set_slide_background(slide)
    add_title_text(slide, "Hands-On Exercise", 0.5)
    add_subtitle(slide, "Try these prompting experiments with Claude, GPT-4, or DeepSeek", 1.1)
    
    exercises = [
        "1. Take a multi-step technical problem from your domain",
        "2. Ask for direct answer WITHOUT CoT - note quality",
        "3. Ask same question WITH 'think step by step' - compare",
        "4. Try 'wait, let me reconsider' technique - prompt to double-check",
        "5. Observe: Where does reasoning help? Where does it fail?"
    ]
    add_bullet_points(slide, exercises, 0.5, 2, 12, 3.5, font_size=18)
    
    add_body_text(slide, "Experiment with your own domain problems. The models are available on HuggingFace and via API.", 0.5, 5.5, 12, 0.6, font_size=16, color=ACCENT)
    
    # ========== SLIDE 32: Key Takeaways ==========
    slide = prs.slides.add_slide(blank_layout)
    set_slide_background(slide)
    add_title_text(slide, "Key Takeaways", 0.5)
    add_subtitle(slide, "Three pillars of modern reasoning in LLMs", 1.1)
    
    add_card(slide, "1. Reasoning Emerges from RL", "Sophisticated behaviors (self-verification, reflection, 'Aha moments') emerge through pure RL without human demonstrations.", 0.5, 2, 4, 2.2, PRIMARY)
    
    add_card(slide, "2. GRPO Makes It Practical", "50% memory reduction enables RL training at scale. Simple outcome-based rewards avoid reward hacking.", 4.7, 2, 4, 2.2, SECONDARY)
    
    add_card(slide, "3. Distillation Transfers It", "Train large model via RL, distill to smaller models. 25 point accuracy gap shows imitation easier than discovery.", 8.9, 2, 4, 2.2, ACCENT)
    
    add_body_text(slide, "Evolution: Prompting (2022) → RLHF with PRMs (2023) → Pure RL Emergence (2025)", 0.5, 4.8, 12, 0.5, font_size=16, color=PRIMARY)
    add_body_text(slide, "DeepSeek open-sourced everything: models, training methodology, 800K samples (MIT license)", 0.5, 5.5, 12, 0.5, font_size=16, color=ACCENT)
    
    # ========== SLIDE 33: Paper References ==========
    slide = prs.slides.add_slide(blank_layout)
    set_slide_background(slide)
    add_title_text(slide, "Paper References", 0.5)
    add_subtitle(slide, "Key papers for understanding DeepSeek's breakthroughs", 1.1)
    
    add_card(slide, "Core DeepSeek Papers", "• DeepSeek-R1 (2501.12948) Jan 2025\n• DeepSeek-V3 (2412.19437) Dec 2024\n• DeepSeekMath (2402.03300) Feb 2024", 0.5, 2, 4, 2.5, PRIMARY)
    
    add_card(slide, "Foundational Papers", "• Let's Verify Step by Step (OpenAI)\n• STaR: Self-Taught Reasoner\n• Chain-of-Thought (Wei et al.)\n• PPO (Schulman et al.)", 4.7, 2, 4, 2.5, SECONDARY)
    
    add_card(slide, "Related Work", "• Phi-4 (Microsoft)\n• Qwen2.5-Math\n• Test-Time Compute Scaling", 8.9, 2, 4, 2.5, ACCENT)
    
    add_body_text(slide, "Official: github.com/deepseek-ai/DeepSeek-R1  |  huggingface.co/deepseek-ai  |  api-docs.deepseek.com", 0.5, 5.5, 12, 0.5, font_size=14, color=TEXT_MUTED)
    
    # ========== SLIDE 34: Resources ==========
    slide = prs.slides.add_slide(blank_layout)
    set_slide_background(slide)
    add_title_text(slide, "Resources", 0.5)
    add_subtitle(slide, "Where to access models, code, and documentation", 1.1)
    
    resources = [
        ("GitHub Repository", "github.com/deepseek-ai/DeepSeek-R1"),
        ("HuggingFace Models", "huggingface.co/deepseek-ai/DeepSeek-R1"),
        ("Distilled Models", "huggingface.co/collections/deepseek-ai"),
        ("API Documentation", "api-docs.deepseek.com")
    ]
    
    for i, (title, url) in enumerate(resources):
        add_card(slide, title, url, 0.5 + (i % 2) * 6.2, 2 + (i // 2) * 1.8, 5.8, 1.5, [PRIMARY, SECONDARY, ACCENT, RgbColor(234, 179, 8)][i])
    
    add_body_text(slide, "Recommendation: Start with R1-Distill-Qwen-7B or 14B - runs on consumer GPUs, surprisingly capable.", 0.5, 5.5, 12, 0.6, font_size=16, color=ACCENT)
    
    # ========== SLIDE 35: Thank You ==========
    slide = prs.slides.add_slide(blank_layout)
    set_slide_background(slide)
    add_title_text(slide, "Thank You", 2, font_size=60)
    
    add_subtitle(slide, "Questions?", 3, font_size=36, color=PRIMARY)
    
    add_body_text(slide, "We've witnessed a paradigm shift: reasoning emerges from RL without human demonstration.\nThe practical implications for complex technical domains are significant.", 1, 4.5, 11, 1.2, font_size=18, color=TEXT_MUTED)
    
    add_body_text(slide, "Models are open-source. Try them. Break them. Build on them.", 2.5, 6, 8, 0.5, font_size=16, color=ACCENT)
    
    return prs

if __name__ == "__main__":
    print("Generating PowerPoint presentation...")
    prs = create_presentation()
    output_path = "/app/frontend/public/AI_Reasoning_Models_Presentation.pptx"
    prs.save(output_path)
    print(f"✓ Presentation saved to: {output_path}")
    print(f"  Total slides: 35")
