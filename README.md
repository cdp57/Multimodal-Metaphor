# Multimodal Metaphor: Using LLMs to Generate Visual Representations of Written Metaphors

## Model

To run an interactive version of the model, follow the instructions in `Multimodal_Metaphor.ipynb`

# Model Development

**Model Fine-tuning**
* `MM_FT.ipynb` (adapted from unsloth)

**Training Data Preprocessing**
* `Data_Cleaning.ipynb`

**Pinecone Preprocessing**
* `Generate_frame_descriptions.py`
* `Create_vector_store.py`

## Results

**MM vs. Dall-E 3 Comparision (Text and Image Ouputs)**
* `MM_dataset/Dall-E`

**MM vs. ([I Spy](https://github.com/tuhinjubcse/VisualMetaphors)) Comparison (Text and Image Ouputs)** 
* `MM_dataset2/ISpy`

## See the Analysis folder for

**Fine-tuning model comparison**
* `MM_Validate_FT.ipynb`

**LLM Image Analysis**
* `LLM_judge.ipynb`