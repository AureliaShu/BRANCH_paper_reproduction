# Probabilistic Reasoning with LLMs for Privacy Risk Estimation

## 1. Paper Overview

**Problem:** The paper uses BRANCH framework to estimate the privacy risk of user input by computing the joint probabilities of personal attributes.

- input: user prompt  
- output: k-value, representing the number of people that have the attributes in the input  

**Challenge:** Chain-of-Thoughts reasoning has high errors

- Conditional Dependency Error: may treat two dependent attributes as independent  
  Example: autism will increase the probability of social anxiety  

- Personally Identifiable Information Error: may fail to recognize some attributes are very rare or unique  
  Example: Company’s name, phone number, email address, etc.  

**Main Contribution:**

- Providing a probabilistic based measurement of privacy risk  
- Using a Bayesian network to decompose joint probability, which captures dependencies between correlated attributes and accurately estimates the privacy risk of unique attributes  
- Introducing a dataset of Reddit posts and conversations from ShareGPT to assess the performance of BRANCH  
- Showing that BRANCH is more accurate and effective than Chain-of-Thoughts over complex attributes  

---

## 2. Method Understanding

User input  
↓  
Personal Disclosure Detection Model  
    Extract personal information from the input  
↓  
Bayesian Network  
    Analyze the relation and causation between attributes. P(Xi|{Xparent})  
↓  
Query Generation and Breakdown  
    Convert probability expressions into text query for LLMs  
↓  
LLMs Estimation  
    Get the probability for different attributes: P1, P2, ...  
↓  
Probability Recombination  
    Getting the k value (privacy risk)

