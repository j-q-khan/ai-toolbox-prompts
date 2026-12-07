# Full code: AWS AI Practitioner Study Guide (AIF-C01): All 5 Domains Explained Simply

Written from AWS's exam guide (version 1.2, checked 2026-12-07), not run for this video.

### 1. aif-c01-domain-checklist.md
```
# AWS Certified AI Practitioner (AIF-C01): the domain checklist (checked 2026-12-07)

To keep a copy: paste this into Notepad and save it with the box called Save as type set to All files, as aif-c01-domain-checklist.md. On a Mac, open TextEdit, choose Format, then Make Plain Text, before you paste and save.
Every task statement and term below is in AWS's own words, from the exam guide version 1.2 (October 29, 2026), checked 2026-12-07. AWS publishes guide updates about a month before they reach the exam, so check the version first: https://docs.aws.amazon.com/aws-certification/latest/ai-practitioner-01/aif-01-revisions.html
Not affiliated with Amazon Web Services or Pearson VUE. This is a study list, not exam questions.

## How the exam is weighted
- 65 questions: 50 scored, 15 unscored (not identified on the exam).
- Pass: 700 on a scale of 100-1,000. "You need to pass only the overall exam."
- About how many scored questions per domain (our arithmetic, 50 x weight; AWS doesn't publish a count): Domain 1 about 10, Domain 2 about 12, Domain 3 about 14, Domain 4 about 7, Domain 5 about 7.
- Not tested (examples from AWS's list): "Developing or coding AI/ML models or algorithms"; "Performing hyperparameter tuning or model optimization"; "Conducting mathematical or statistical analysis of AI/ML models".

## Domain 1: Fundamentals of AI and ML (20% of scored content)
https://docs.aws.amazon.com/aws-certification/latest/ai-practitioner-01/ai-practitioner-01-domain1.html
- [ ] 1.1 Explain basic AI concepts and terminologies.
  Terms: AI, ML, deep learning, neural networks, computer vision, natural language processing (NLP), model, algorithm, training and inferencing, bias, fairness, fit, large language model (LLM), generative AI (GenAI), agentic AI. Inferencing: batch, real-time, asynchronous, serverless. Data: labeled and unlabeled, tabular, time-series, image, text, structured and unstructured. Learning: supervised, unsupervised, reinforcement learning.
- [ ] 1.2 Identify practical use cases for AI.
  Terms: assist human decision making, solution scalability, automation; when AI/ML is not appropriate (cost-benefit analyses, a specific outcome needed instead of a prediction); regression, classification, clustering; computer vision, NLP, speech recognition, recommendation systems, fraud detection, forecasting, knowledge bases, agentic AI. Services: Amazon SageMaker AI, Amazon Transcribe, Amazon Translate, Amazon Comprehend, Amazon Lex, Amazon Polly. Traditional ML or foundation models (regulatory concerns, explainability requirements, operational constraints).
- [ ] 1.3 Describe the AI/ML development lifecycle.
  Terms: components of an AI/ML pipeline; sources of models (open source pre-trained models, training custom models); managed API service, self-hosted API; ML operations (MLOps): experimentation, repeatable processes, scalable systems, managing technical debt, production readiness, model monitoring, model re-training; accuracy, precision, recall, F1 score; cost per user, development costs, customer feedback, return on investment (ROI). Services: Amazon Bedrock, Amazon Quick, Kiro, SageMaker AI.

## Domain 2: Fundamentals of GenAI (24% of scored content)
https://docs.aws.amazon.com/aws-certification/latest/ai-practitioner-01/ai-practitioner-01-domain2.html
- [ ] 2.1 Explain the basic concepts of generative AI (GenAI).
  Terms: tokens, chunking, embeddings, vectors, prompt engineering, transformer-based large language models, foundation models (FMs), multi-modal models, diffusion models; use cases (image, video and audio generation, summarization, AI assistants, translation, code generation, customer service agents, search, recommendation engines); the FM lifecycle (data selection, model selection, pre-training, fine-tuning, evaluation, deployment, feedback); token-based pricing; context engineering; agentic AI (multi-agent systems, Model Context Protocol (MCP), memory management, tool usage, workflow orchestration).
- [ ] 2.2 Understand the capabilities and limitations of GenAI for solving business problems.
  Terms: adaptability, responsiveness, conversational capabilities, ability to generate content; hallucinations, interpretability, inaccuracy, nondeterminism; model selection factors (model types, performance requirements, capabilities, constraints, compliance, cost, latency, model complexity); business metrics (cross-domain performance, ROI, efficiency, conversion rate, average revenue per user, accuracy, customer lifetime value).
- [ ] 2.3 Describe AWS infrastructure and technologies for building GenAI applications.
  Services: Amazon Bedrock, Amazon SageMaker AI, SageMaker JumpStart, Amazon Quick, Kiro, Strands Agents, Amazon Bedrock AgentCore. Terms: accessibility, lower barrier to entry, efficiency, cost-effectiveness, speed to market; security, compliance, responsibility, safety; cost tradeoffs (responsiveness, availability, redundancy, performance, regional coverage, token-based pricing, provision throughput, custom models).

## Domain 3: Applications of Foundation Models (28% of scored content)
https://docs.aws.amazon.com/aws-certification/latest/ai-practitioner-01/ai-practitioner-01-domain3.html
- [ ] 3.1 Describe design considerations for applications that use foundation models (FMs).
  Terms: selection criteria (cost, modality, latency, multi-lingual, model size, model complexity, customization, input/output length, prompt caching); inference parameters (temperature, input/output length); Retrieval Augmented Generation (RAG); vector databases; FM customization costs (pre-training, fine-tuning, in-context learning, RAG, model distillation); AI agents. Services: Amazon Bedrock Knowledge Bases; Amazon OpenSearch Service, Amazon Aurora, Amazon Neptune, Amazon RDS for PostgreSQL.
- [ ] 3.2 Choose effective prompt engineering techniques.
  Terms: context, instruction, negative prompts; chain-of-thought, zero-shot, single-shot, few-shot, prompt templates; response quality improvement, experimentation, guardrails, discovery, specificity and concision; exposure, poisoning, hijacking, jailbreaking. Service: Amazon Bedrock Prompt Management.
- [ ] 3.3 Describe the training and fine-tuning process for FMs.
  Terms: pre-training, fine-tuning, continuous pre-training, distillation; instruction tuning, adapting models for specific domains, transfer learning; data curation, governance, size, labeling, representativeness, reinforcement learning from human feedback (RLHF).
- [ ] 3.4 Describe methods to evaluate FM performance.
  Terms: human-in-the-loop evaluation, benchmark datasets; ROUGE, BLEU, BERTScore, LLM-as-a-judge; productivity, user engagement, task engineering; evaluating RAG, agents and workflows; task completion rate, user satisfaction, cost per interaction. Service: Amazon Bedrock Model Evaluation.

## Domain 4: Guidelines for Responsible AI (14% of scored content)
https://docs.aws.amazon.com/aws-certification/latest/ai-practitioner-01/ai-practitioner-01-domain4.html
- [ ] 4.1 Explain the development of AI systems that are responsible.
  Terms: bias, fairness, inclusivity, robustness, safety, veracity; environmental considerations, sustainability; legal risks (intellectual property infringement claims, biased model outputs, loss of customer trust, end user risk, hallucinations); dataset characteristics (inclusivity, diversity, curated data sources, balanced datasets); bias and variance (effects on demographic groups, inaccuracy, overfitting, underfitting); analyzing label quality, human audits, subgroup analysis. Service: Amazon Bedrock Guardrails.
- [ ] 4.2 Recognize the importance of transparent and explainable models.
  Terms: transparent and explainable models; open source models, data, licensing; tradeoffs between model safety and transparency (interpretability and performance); human-centered design (user-feedback mechanisms, AI decision transparency). Services: Amazon SageMaker Model Cards, Amazon Bedrock Model Evaluations.

## Domain 5: Security, Compliance, and Governance for AI Solutions (14% of scored content)
https://docs.aws.amazon.com/aws-certification/latest/ai-practitioner-01/ai-practitioner-01-domain5.html
- [ ] 5.1 Explain methods to secure AI systems.
  Terms: IAM roles, policies, and permissions; encryption; AWS shared responsibility model; data lineage, data cataloging; data quality, privacy-enhancing technologies, data access control, data integrity; prompt injection, encryption at rest and in transit, data leakage prevention, output filtering and validation, audit trail and logging, toxicity; RAG grounding, output validation, confidence scoring. Services: Amazon Macie, AWS PrivateLink, Amazon Bedrock AgentCore Identity, Policy in AgentCore, Amazon Bedrock Guardrails, Amazon SageMaker Model Cards.
- [ ] 5.2 Recognize governance and compliance regulations for AI systems.
  Terms: data lifecycles, logging, residency, monitoring, observation, retention; policies, review cadence, review strategies, the Generative AI Security Scoping Matrix, transparency standards, team training requirements. Services: AWS Config, Amazon Inspector, AWS Artifact, AWS CloudTrail, AWS Trusted Advisor.

## Free official practice
- "Official Practice Question Sets": "Free on AWS Skill Builder". https://aws.amazon.com/certification/certification-prep/
- Never use "real exam questions" or exam dumps: AWS's certification agreement forbids sharing exam content.

Sources: docs.aws.amazon.com (AIF-C01 exam guide, domains 1-5, revisions) ; aws.amazon.com (certification prep) (all checked 2026-12-07)
```
