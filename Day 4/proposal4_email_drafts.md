# Proposal 4 - Personalised Email Drafts

## 1. Problem
Sales team sends 100 follow-up emails per day to leads / customers. Every email is manually typed - "Hi Rajesh, following up on your demo..." Personalisation is low because team is in hurry, many emails are copy-paste generic, customers feel they are not valued. Senior sales person writes good emails but takes 5 mins per email. Junior team writes fast but poor quality. Company wants personalised, on-brand emails at scale without increasing team size.

## 2. Recommended Approach
**LLM Generation + Structured Prompt + CRM Data + Human-in-the-Loop Approval.**

Flow: CRM gives customer data -> Structured Prompt is built -> LLM generates draft -> Sales person reviews/edits -> Click Send.

Example Structured Prompt: