# Vision-Language Models

Vision-Language Models (VLMs) are AI models that process and integrate both image and text inputs to produce text outputs. They form a core part of [[multimodal-ai]].

## How VLMs Work

**Core components:**

1. **Image encoder** – converts images into vector representations (e.g., ViT - Vision Transformer)
2. **Text encoder** – converts text into vector representations (e.g., BERT-based)
3. **Multimodal fusion layer** – integrates both vector representations
4. **Decoder** – generates response text from the fused representation

**Training approaches:**

- **Contrastive learning** – learns from large image-text pairs so that related pairs are close in embedding space and unrelated pairs are distant
- **Fine-tuning** – additional training for specific tasks (e.g., medical image diagnosis)

## Notable Architectures

| Model | Developer | Notes |
|---|---|---|
| CLIP | OpenAI | Learns image-text similarity |
| Flamingo | DeepMind | Conversational image understanding |
| GPT-5 | OpenAI | Vision capability added to GPT |
| Gemini | Google | Multimodal-native design from the start |
| LLaVA | Open source | Self-hostable |
| Qwen-VL | Alibaba | Strong multilingual (especially Chinese) |
| Gemma 3 Vision | Google | 128K context, multilingual |
| LLaMA 3.2 Vision | Meta | Strong OCR, 11B–90B models |
| DeepSeek-VL | DeepSeek | Strong scientific reasoning, range of sizes |

## Major Cloud Services

### Google Cloud – Vertex AI

- Models: Gemini 2.5 Pro / Flash
- Strengths: long context, video analysis (frame-by-frame tracking)
- Best for: integration with Google Cloud services (BigQuery, Cloud Storage)

### AWS – Amazon Bedrock

- Models: Claude 4.5 Sonnet / Opus 4.1
- Strengths: high-accuracy chart/graph/handwriting analysis; strong data security guarantees
- Best for: AWS ecosystem (S3, Lambda, SageMaker)

### Microsoft Azure – Azure OpenAI Service

- Models: GPT-5 and others
- Strengths: mature ecosystem, integration with Azure Cognitive Services (speech, translation)
- Best for: existing Azure environments, Microsoft 365 integration (SharePoint, Teams)

### Direct APIs

- **Anthropic** – direct API access, often earliest access to new Claude releases
- **OpenAI** – largest developer ecosystem, broad individual-to-enterprise adoption

## Business Use Cases

- **E-commerce / retail** – auto-generate product descriptions from photos; visual search
- **Manufacturing** – automated defect detection; equipment inspection reports
- **Healthcare** – radiology image interpretation support (diagnostic aid only, not diagnosis)
- **Real estate** – ad copy generation from property photos; construction progress tracking
- **Insurance / finance** – vehicle damage assessment; ID document verification
- **Education** – handwritten answer grading; artwork critique generation
- **Logistics** – shipment damage detection
- **Agriculture** – crop disease diagnosis from leaf photos

See [[vlm-business-use-cases]] for extended examples.

## Known Limitations and Mitigations

### Hallucination
- VLMs may assert the presence of objects not in the image
- **Mitigations:** instruct the model to say "I don't know" when uncertain; run multiple passes and check consistency; discard low-confidence results

### Accuracy Overconfidence
- Outputs sound plausible but may be incorrect, especially in specialist domains (medical, legal)
- **Mitigations:** keep humans in the decision loop; fine-tune for domain-specific cases; compare multiple models

### Data Privacy
- Sending images containing confidential or personal data to cloud APIs carries risk
- **Mitigations:** verify each provider's data retention and training-use policy; process sensitive data on-premises or within a VPC; apply anonymization/masking pre-processing
- *Note: major cloud providers generally do not use API inputs for training, but verify per-feature storage behavior*

### Multilingual / Cultural Bias
- Models are often trained on Western-centric data; non-English nuance may suffer
- **Mitigations:** validate accuracy in target language; fine-tune on local examples; provide rich context in prompts

## Service Selection Criteria

1. **Existing infrastructure** – align with your current cloud provider
2. **Budget** – use free tiers for PoC; plan for pay-as-you-go in production
3. **Security requirements** – evaluate data handling policies per provider
4. **Language needs** – validate non-English performance separately

## Related Pages

- [[multimodal-ai]]
- [[vision-language-models]]
- [[llm-overview]]
- [[vlm-business-use-cases]]
- [[vlm-cloud-services-comparison]]