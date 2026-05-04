# Multimodal AI

Multimodal AI refers to systems that process and integrate **multiple data modalities** (text, images, audio, video) simultaneously. Vision-Language Models (VLMs) are the most prominent subtype, combining image and text understanding.

## How Vision-Language Models Work

Core components of a VLM:

1. **Image encoder** – converts images to vector representations (e.g., ViT - Vision Transformer)
2. **Text encoder** – converts text to vector representations (e.g., BERT-based)
3. **Multimodal fusion layer** – integrates both vector spaces
4. **Decoder** – generates output text from the fused representation

### Training Approaches

- **Contrastive learning** – learns from image-text pairs; related pairs are mapped close together, unrelated pairs far apart (e.g., CLIP)
- **Fine-tuning** – additional training for domain-specific tasks (e.g., medical imaging)

### Notable Architectures

| Model | Developer | Notes |
|-------|-----------|-------|
| CLIP | OpenAI | Image-text similarity learning |
| Flamingo | DeepMind | Conversational image understanding |
| Gemini | Google | Multimodal-native design |
| GPT-5 | OpenAI | Vision added to GPT series |

---

## Major Cloud Services

### Google Cloud – Vertex AI

- Models: Gemini 2.5 Pro / Flash
- Strengths: long context window, video analysis (frame-by-frame tracking), document/PDF structure understanding
- Best for: integration with Google ecosystem (BigQuery, Cloud Storage)

### AWS – Amazon Bedrock

- Models: Claude 4.5 Sonnet / Opus 4.1
- Strengths: chart/graph/handwriting analysis, security-focused (inputs not used for training)
- Best for: AWS ecosystem (S3, Lambda, SageMaker)

### Microsoft Azure – Azure OpenAI Service

- Models: GPT-5
- Strengths: mature ecosystem, OCR + semantic understanding, UI image → code generation
- Best for: existing Azure environments, Microsoft 365 integration (SharePoint, Teams)

### Other Notable Options

- **Anthropic Claude (direct API)** – often earliest access to new Claude versions
- **OpenAI API (direct)** – largest developer ecosystem
- **LLaVA** – open-source, self-hostable
- **Qwen-VL** (Alibaba) – strong multilingual support, especially Chinese
- **Gemma 3 Vision** (Google) – 128K context, multilingual
- **LLaMA 3.2 Vision** (Meta) – strong OCR, 11B–90B model sizes
- **DeepSeek-VL** (DeepSeek) – scientific reasoning, lightweight to large variants

### Selection Criteria

- **Existing infrastructure** – align with your current cloud provider
- **Budget** – use free tiers for PoC; plan for pay-as-you-go in production
- **Language needs** – verify Japanese/non-English accuracy if required

---

## Business Applications

| Industry | Use Case |
|----------|----------|
| E-commerce | Auto-generate product descriptions from images; visual search |
| Manufacturing | Defect detection; equipment inspection reports |
| Healthcare | Radiology image annotation support; medication identification |
| Real estate | Property listing copy from photos; construction progress tracking |
| Insurance/Finance | Vehicle damage assessment; ID document verification |
| Education | Handwritten answer grading; art critique generation |
| Food service | Recipe inference from dish photos; inventory management |
| Logistics | Package damage detection before/after delivery |
| Media | Video scene tagging; thumbnail selection |
| Agriculture | Crop disease diagnosis from leaf photos |

---

## Known Pitfalls

### Hallucination
- Models may assert the presence of objects not in the image
- Mitigation: instruct the model to say "I don't know" when uncertain; run multiple passes and check consistency

### Accuracy Overconfidence
- VLMs produce plausible-sounding but potentially incorrect outputs, especially in specialist domains
- Mitigation: always require human review for consequential decisions; fine-tune on domain data

### Data Privacy
- Sending confidential images (faces, proprietary documents) to cloud APIs carries risk
- Mitigation: verify data retention policies per service; use anonymization/masking; consider on-premises or VPC deployment for sensitive data
- **Note**: major cloud providers generally do not use API inputs for model training, but verify per-feature storage behavior

### Multilingual and Cultural Bias
- Training data is predominantly Western; Japanese and other non-English nuances may be poorly handled
- Mitigation: conduct thorough Japanese-language accuracy testing; fine-tune with locale-specific examples

---

## Related Pages

- [[vision-language-models]]
- [[vision-language-models]]
- [[vlm-cloud-services-comparison]]
- [[prompt-engineering]]