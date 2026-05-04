# Vision-Language Model Cloud Services Comparison

Cloud service options for deploying [[vision-language-models]] in production environments.

## Google Cloud - Vertex AI

**Models**: Gemini 2.5 Pro / Flash

- Natively multimodal architecture from the ground up
- Long context window support
- Strong video analysis (frame-by-frame tracking)
- Best for: Google ecosystem integration (BigQuery, Cloud Storage)

## AWS - Amazon Bedrock

**Models**: Claude 4.5 Sonnet / Opus 4.1

- High accuracy on charts, graphs, and handwritten notes
- Security-focused: API inputs not used for model training
- Strong for complex table/figure data extraction
- Best for: AWS ecosystem (S3, Lambda, SageMaker)

## Microsoft Azure - Azure OpenAI Service

**Models**: GPT-5 and others

- Most mature ecosystem with extensive documented use cases
- Integration with Azure Cognitive Services (speech, translation)
- Strong general object recognition and OCR + semantic understanding
- Best for: Existing Azure environments, Microsoft 365 integration (SharePoint, Teams)

## Other Notable Services

| Service | Provider | Notes |
|---|---|---|
| Claude API | Anthropic (direct) | Early/simultaneous model access; developer and console options |
| OpenAI API | OpenAI (direct) | Largest developer ecosystem; individual to enterprise |
| LLaVA | Open source | Self-hostable |
| Qwen-VL | Alibaba | Enhanced multilingual support, especially Chinese |
| Gemma 3 Vision | Google | 128K context, multilingual |
| LLaMA 3.2 Vision | Meta | Strong OCR; 11B–90B model sizes |
| DeepSeek-VL | DeepSeek | Strong scientific reasoning; lightweight to large variants |
| CogVLM | Tsinghua University | Research-origin open source |

## Service Selection Criteria

1. **Existing infrastructure**: Align with current cloud provider where possible
2. **Budget**: Use free tiers for PoC; plan for pay-as-you-go in production
3. **Data sensitivity**: Check each provider's data retention and training policies
4. **Language needs**: Verify Japanese/multilingual accuracy if required

## Key Caveats

- All major cloud providers state API inputs are not used for training, but per-feature data handling (e.g., tenant-level storage) varies — always verify the specific policy
- Image analysis is billed on a consumption basis across all services

## Related Pages

- [[vision-language-models]] — architecture and how VLMs work
- [[vlm-business-use-cases]] — industry applications
- [[vlm-implementation-pitfalls]] — hallucination, privacy, bias considerations