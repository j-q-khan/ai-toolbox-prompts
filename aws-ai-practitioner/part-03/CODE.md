# Full code: AWS AI Practitioner Exam Questions (AIF-C01): 15 Original Practice Questions

Written from AWS's exam guide (version 1.2, checked 2026-12-07) and AWS's service pages, not run for this video.

### 1. aif-c01-15-practice-questions.md
```
# AWS Certified AI Practitioner (AIF-C01): 15 original practice questions (checked 2026-12-07)

To keep a copy: paste this into Notepad and save it with the box called Save as type set to All files, as aif-c01-15-practice-questions.md. On a Mac, open TextEdit, choose Format, then Make Plain Text, before you paste and save.
Every question below is ours. Each was written from one task statement in AWS's exam guide (version 1.2, October 29, 2026, checked 2026-12-07) and checked against AWS's own service pages. None is taken or adapted from the exam, from exam dumps or from any other question list. AWS's certification agreement forbids sharing real exam content, so never use a site that claims to have it.
Not affiliated with Amazon Web Services or Pearson VUE. Working through these doesn't mean you'll pass; AWS's own free practice is the Official Practice Question Set on AWS Skill Builder: https://aws.amazon.com/certification/certification-prep/

The exam has two kinds of question (exam guide): multiple choice, with "one correct response and three incorrect responses (distractors)", and multiple response, with "two or more correct responses out of five or more response options". Unanswered questions are scored as incorrect, and there is no penalty for guessing.
The 15 are spread across the five domains roughly by their weight: Domain 1 (20%) 3, Domain 2 (24%) 4, Domain 3 (28%) 4, Domain 4 (14%) 2, Domain 5 (14%) 2.

## Domain 1: Fundamentals of AI and ML

### Question 1 (Task 1.2) - Original practice question, not from the exam
A support team has hours of saved phone calls and wants them turned into written text, without building any model. Which service fits?
- A. Amazon Polly
- B. Amazon Transcribe
- C. Amazon Translate
- D. Amazon Comprehend

Answer: B. Amazon Transcribe converts speech to text.
Why the others are wrong: A does the reverse, turning text into speech. C translates text from one language to another. D finds insights in text that's already written; it doesn't turn audio into text.

### Question 2 (Task 1.1) - Original practice question, not from the exam
A bank has thousands of past loan applications, each one marked "repaid" or "not repaid". It wants a model that predicts that label for new applications. Which kind of machine learning fits?
- A. Reinforcement learning
- B. Unsupervised learning
- C. Supervised learning
- D. Batch inference

Answer: C. Every example comes with the right answer (a label), which is supervised learning.
Why the others are wrong: A learns from rewards for actions, not from labeled examples. B works on unlabeled data and finds groups by itself. D is a way of running a model that's already trained, not a way of learning.

### Question 3 (Task 1.1) - Original practice question, not from the exam
An insurance company wants a model to score the whole day's claims once each night. Nobody needs the results until the next morning. Which way of running the model fits best?
- A. Real-time inference
- B. Fine-tuning
- C. Reinforcement learning
- D. Batch inference

Answer: D. Batch inference handles a large set of requests together, when nobody is waiting on each answer.
Why the others are wrong: A is for an answer straight away, one request at a time, which this job doesn't need. B changes a model by training it further; it doesn't run it. C is a way of learning, not a way of running a model.

## Domain 2: Fundamentals of GenAI

### Question 4 (Task 2.1) - Original practice question, not from the exam
A team notices that its bill for a text model on Amazon Bedrock goes up when people send longer messages and get longer answers. What is the price most likely based on?
- A. A fixed monthly fee for each user
- B. The number of tokens in the messages and the answers
- C. How long the model was originally trained
- D. The number of languages the model knows

Answer: B. Text models are priced per token, which is a small chunk of text, so longer messages and answers cost more.
Why the others are wrong: A doesn't change with message length. C and D are fixed facts about the model, so they can't explain a bill that grows with longer messages.

### Question 5 (Task 2.1) - Original practice question, not from the exam
A company wants a search tool that finds documents with a similar meaning even when they use different words. What does it need to turn each piece of text into?
- A. Hallucinations
- B. A temperature setting
- C. A benchmark dataset
- D. Embeddings

Answer: D. Embeddings turn text into lists of numbers, so text with a similar meaning ends up close together.
Why the others are wrong: A is a weakness (a model stating something false with confidence), not a format. B controls how much a model's answers vary. C is a standard set of test questions for checking a model.

### Question 6 (Task 2.2) - Original practice question, not from the exam
A company wants its new chat assistant to answer customers' billing questions by itself. Which two risks should it plan for? (Choose two.)
- A. It only works with spreadsheets
- B. Hallucinations
- C. It can't write text
- D. Nondeterminism
- E. It has to be retrained for every question

Answer: B and D. A hallucination is when a model states something false with total confidence. Nondeterminism means the same question can get a different answer each time. Both matter when a billing rule has one right answer.
Why the others are wrong: A and C are false, because these models handle all kinds of text and writing is what they do. E is false: a model isn't retrained for each question it gets.

### Question 7 (Task 2.3) - Original practice question, not from the exam
A small company wants to build a chat assistant on foundation models, without running any servers or training its own model. Which service fits best?
- A. Amazon Transcribe
- B. Amazon Polly
- C. Amazon Bedrock
- D. Amazon Comprehend

Answer: C. Amazon Bedrock gives access to hundreds of foundation models from leading AI companies in one place, and it's serverless, so there's no infrastructure to manage.
Why the others are wrong: A turns speech into text, B turns text into speech, and D finds insights in text. Each does one fixed job; none offers a choice of foundation models to build on.

## Domain 3: Applications of Foundation Models

### Question 8 (Task 3.1) - Original practice question, not from the exam
A company wants its assistant to answer from its own policy documents, which change every month, for the lowest cost. What should it use?
- A. Build a new foundation model from scratch
- B. Fine-tune a model again every month
- C. Raise the temperature
- D. Amazon Bedrock Knowledge Bases

Answer: D. Knowledge Bases does Retrieval Augmented Generation (RAG): the model looks things up in your documents before it answers. AWS calls RAG "a more cost-effective approach to introducing new data to the LLM" than retraining.
Why the others are wrong: A and B both mean training a model yourself, and AWS says the costs of retraining foundation models for your own information "are high"; the model would also be out of date when the documents change next month. C only changes how much the answers vary, not what the model knows.

### Question 9 (Task 3.2) - Original practice question, not from the exam
You put three example customer reviews, each with its correct label, into your prompt, then add a new review for the model to label. What is this technique called?
- A. Zero-shot prompting
- B. Few-shot prompting
- C. Fine-tuning
- D. Chain-of-thought prompting

Answer: B. You gave the model a few labeled examples in the prompt.
Why the others are wrong: A gives no examples at all. C trains the model further and changes the model itself; a prompt doesn't. D asks the model to give step-by-step reasoning; it isn't about examples.

### Question 10 (Task 3.3) - Original practice question, not from the exam
A company has several thousand labeled examples of its past approved support replies. It wants a foundation model to keep writing replies in that style by adjusting the model itself, rather than looking up documents each time it answers. Which approach fits?
- A. Retrieval Augmented Generation with Amazon Bedrock Knowledge Bases
- B. Fine-tuning
- C. Lowering the temperature
- D. Zero-shot prompting

Answer: B. Fine-tuning trains the model further on labeled examples, and the model's parameters are adjusted in the process.
Why the others are wrong: A looks up documents at answer time and leaves the model unchanged, which the company doesn't want here. C only makes answers more predictable. D gives the model no examples and changes nothing about it.

### Question 11 (Task 3.4) - Original practice question, not from the exam
Before launch, a team wants to check how good a foundation model's summaries are. Which two are ways to evaluate a model's performance? (Choose two.)
- A. Score its answers against a benchmark dataset
- B. Raise the temperature
- C. Encrypt the training data
- D. Turn on AWS CloudTrail
- E. Have people review a sample of its answers

Answer: A and E. A benchmark dataset is a standard set of test questions, and human review means people score the answers; Amazon Bedrock Model Evaluation offers both automatic and human evaluations.
Why the others are wrong: B changes how much the answers vary; it doesn't measure them. C protects data. D keeps track of user activity in an account. None of them tells you how good the summaries are.

## Domain 4: Guidelines for Responsible AI

### Question 12 (Task 4.1) - Original practice question, not from the exam
A company's chat assistant has to block harmful text and hide customers' phone numbers in its answers. Which AWS feature is built for this?
- A. AWS CloudTrail
- B. Amazon Transcribe
- C. Amazon Bedrock Guardrails
- D. Amazon Polly

Answer: C. Guardrails provides configurable safeguards that filter harmful text and image content and redact sensitive information.
Why the others are wrong: A keeps track of user activity in an account. B turns speech into text, and D turns text into speech; neither filters what a model says.

### Question 13 (Task 4.2) - Original practice question, not from the exam
An auditor asks a team for one place that documents a model's intended use and its risk rating. Which AWS feature is made for this?
- A. Amazon SageMaker Model Cards
- B. AWS CloudTrail
- C. Amazon Transcribe
- D. Amazon Bedrock Knowledge Bases

Answer: A. Model Cards document critical details about a machine learning model in a single place, including its intended uses and risk ratings.
Why the others are wrong: B keeps track of user activity, not a model's purpose or risks. C turns speech into text. D gives a model information from your documents when it answers.

## Domain 5: Security, Compliance, and Governance for AI Solutions

### Question 14 (Task 5.1) - Original practice question, not from the exam
Under the AWS shared responsibility model, which two jobs belong to you, the customer? (Choose two.)
- A. Guarding the buildings
- B. Maintaining the server hardware
- C. Deciding who in your company can reach your data
- D. Choosing whether to encrypt your data
- E. Running the network between Amazon's data centers

Answer: C and D. AWS says customers are responsible "for managing their data (including encryption options), classifying their assets, and using IAM tools to apply the appropriate permissions."
Why the others are wrong: AWS protects the infrastructure, which it says "is composed of the hardware, software, networking, and facilities that run AWS Cloud services", so A, B and E are AWS's job.

### Question 15 (Task 5.2) - Original practice question, not from the exam
An auditor wants to know which user called a model in the company's AWS account last Tuesday. Which service keeps that history of user activity?
- A. Amazon Bedrock Guardrails
- B. Amazon Polly
- C. Amazon SageMaker Model Cards
- D. AWS CloudTrail

Answer: D. CloudTrail tracks user activity and API usage in your AWS account.
Why the others are wrong: A filters what a model says. B turns text into speech. C documents a model's details, not who used it.

## Exam-day rules, from AWS's own pages
- "Unanswered questions are scored as incorrect; there is no penalty for guessing." (exam guide)
- "Select the Flag for Review button in the upper-right portion of the screen to flag a question for later review." At the end, "a review screen will appear to present you with the opportunity to review all, incomplete, or flagged questions." (AWS, during testing)
- "If you fail an exam, you must wait 14 calendar days before you are eligible to retake the exam. There is no limit on exam attempts. However, you must pay the full registration fee for each exam attempt." (AWS, after testing)

Sources (all checked 2026-12-07):
- AIF-C01 exam guide and domain pages 1-5: https://docs.aws.amazon.com/aws-certification/latest/ai-practitioner-01/ai-practitioner-01.html
- During testing: https://aws.amazon.com/certification/policies/during-testing/
- After testing: https://aws.amazon.com/certification/policies/after-testing/
- Certification prep (free Official Practice Question Sets): https://aws.amazon.com/certification/certification-prep/
- Service pages: aws.amazon.com/transcribe, /polly, /translate, /comprehend, /bedrock, /bedrock/faqs, /bedrock/pricing, /bedrock/knowledge-bases, /bedrock/guardrails, /bedrock/evaluations, /cloudtrail, /compliance/shared-responsibility-model, /what-is/retrieval-augmented-generation, /what-is/embeddings-in-machine-learning, /compare/the-difference-between-machine-learning-supervised-and-unsupervised; docs.aws.amazon.com: Bedrock custom models, Bedrock prompt design, SageMaker batch transform, SageMaker prompt engineering, SageMaker Model Cards.
```
