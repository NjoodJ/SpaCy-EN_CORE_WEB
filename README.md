<p align="center"><img src="assets/banner.png" width="100%"></p>

# spaCy English Pipelines — en_core_web

Running spaCy's pre-trained English pipeline for tokenization, named entity recognition, part-of-speech tagging, dependency parsing, lemmatization and sentence segmentation, from a notebook or the command line.

---

## Overview

![image](https://github.com/NjoodJ/SpaCy-s-trained-pipelines-EN_CORE_WEB-/assets/93571826/b52e6585-5f3f-4c6b-817c-9dd7454bc4af)

The en_core_web model is a pre-trained English language model provided by spaCy. It is designed to be a compact and efficient model while still delivering reasonably accurate results for common natural language processing (NLP) tasks. The model incorporates several linguistic features, including tokenization, part-of-speech tagging, dependency parsing, named entity recognition, and lemmatization. The medium and large versions also include pre-trained word vectors that capture semantic relationships between words; the small version does not. While the en_core_web model may not offer the same level of comprehensiveness as larger models, it is suitable for a wide range of NLP applications in English and serves as a practical choice for basic linguistic analysis and entity recognition tasks.

## Model sizes  

|  Type             |  Size             | 
|-------------------|-------------------|
|   en_core_web_sm  |   (Small) 12 MB   |
|   en_core_web_md  |   (Medium) 40 MB  |
|  en_core_web_lg   | (Large) 560 MB    |

## Tasks

|  Task                         |  Description                            | 
|-------------------------------|-----------------------------------------|
| Tokenization                  |   Segment text into tokens              |
|Named Entity Recognition       | Detect and label named entities    	    |
|Part-of-speech (POS) Tagging   | Assign part-of-speech tags              |
|Dependency Parsing             | Assign dependency labels                |
|Lemmatization                  |  Assign base forms                      |
|Sentence segmentation          | Split text into sentences               |


### 1-Tokenization
The input text is divided into individual tokens, which can be words, punctuation marks, or other meaningful units. This step ensures that the text is properly segmented for further analysis.
 ![image](https://github.com/NjoodJ/SpaCy-s-trained-pipelines-EN_CORE_WEB-/assets/93571826/b4079c26-aa6e-4ca8-8697-946cc89cd973)

 ### 2-Named Entity Recognition
Named Entity Recognition identifies and classifies named entities in text, such as names of persons, organizations, locations, dates, and more. It can be useful for information extraction, entity linking, and other applications.
![image](https://github.com/NjoodJ/SpaCy-s-trained-pipelines-EN_CORE_WEB-/assets/93571826/8e756c04-ced6-449a-af4b-296ffcc8da9b)


### 3-Part-of-speech (POS) Tagging
Each token is assigned a grammatical label or tag, such as noun, verb, adjective, etc. This step helps in understanding the role and function of each word in the sentence.
![image](https://github.com/NjoodJ/SpaCy-s-trained-pipelines-EN_CORE_WEB-/assets/93571826/0234ca0f-5699-4a49-8dc7-5fd86cb70512)

### 4-Dependency Parsing
The model analyzes the syntactic structure of the sentence and assigns dependency labels to each token. These labels describe the grammatical relationships between words, such as subject, object, modifier, etc., forming a dependency tree representation.
![image](https://github.com/NjoodJ/SpaCy-s-trained-pipelines-EN_CORE_WEB-/assets/93571826/110e3242-1ba1-4463-b6e1-da40b204e290)

### 5-Lemmatization
The model determines the base or dictionary form (lemma) of each word, considering different grammatical variations. This process helps in reducing words to their root form, facilitating tasks like word matching and analysis.
![image](https://github.com/NjoodJ/SpaCy-s-trained-pipelines-EN_CORE_WEB-/assets/93571826/cc666cc4-a976-41a7-b8e0-7066e84e6404)

### 6-Sentence segmentation
The text is split into sentences using the dependency parse: a new sentence starts where the parser finds a new root. `doc.sents` returns each sentence as its own span, ready for per-sentence processing such as classification or translation.
![image](https://github.com/NjoodJ/SpaCy-s-trained-pipelines-EN_CORE_WEB-/assets/93571826/157e58be-43c7-499d-a504-40595429e0f8)

---

## Pipeline

```mermaid
flowchart LR
    A[English text] --> T[tokenizer]
    T --> P[tagger · POS]
    P --> D[parser · dependencies<br/>sentence boundaries]
    D --> L[lemmatizer]
    L --> N[NER]
    N --> O[(tokens.csv · entities.csv<br/>displaCy HTML)]
    style D fill:#6a3fb5,color:#fff
```

---

## Project Structure

```
SpaCy-EN_CORE_WEB/
│
├── spacy_pipeline.py
├── en_core_web_sm.ipynb
├── requirements.txt
└── README.md
```

---

## Installation & Running

```bash
conda create -n spacy-en python=3.11 -y
conda activate spacy-en

pip install -r requirements.txt
python -m spacy download en_core_web_sm

python spacy_pipeline.py
```

---

## CLI Runner

```bash
python spacy_pipeline.py

python spacy_pipeline.py "Riyadh will host Expo 2030, the Saudi government announced in November 2023."

python spacy_pipeline.py "..." --model en_core_web_lg
```

The script prints sentences, a token table (lemma, POS, tag, dependency, head, stopword flag) and named entities with their meaning, and saves `tokens.csv`, `entities.csv`, and displaCy visualizations `entities.html` and `dependencies.html` to `output/`.

---

## Conclusion
Depending on your specific use case, you can leverage the model's pre-trained linguistic features to efficiently perform a wide range of NLP tasks, like Information Extraction, Text Classification, Chatbot Development, Text Analytics, Visualization, etc.

---

## Reference
1.	https://spacy.io/usage/models
2.	https://spacy.io/models/en#en_core_web_sm
3.	https://blog.logrocket.com/guide-natural-language-processing-python-spacy/#spacy




