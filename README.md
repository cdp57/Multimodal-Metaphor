# Multimodal Metaphor: Using LLMs to Generate Visualizations of Linguistic Metaphors

# Model

To run an interactive version of the model, follow the instructions in `Multimodal_Metaphor.ipynb`

## Model Development

**Model Fine-tuning**
* `MM_FT.ipynb` (adapted from unsloth)

**Training Data Preprocessing**
* `Data_Cleaning.ipynb`

**Pinecone Preprocessing**
* `Generate_frame_descriptions.py`
* `Create_vector_store.py`

## Results

**MM vs. [I Spy](https://github.com/tuhinjubcse/VisualMetaphors) (Text Outputs)** 
* `metaphor_interpretations.csv` (corresponding metaphors for generated images)
* I Spy images for model comparison are sourced from the [HAIVMet dataset](https://zenodo.org/records/8011133)

## Analysis

**Fine-tuning model comparison**
* `MM_Validate_FT.ipynb`

**Image Analysis**
* `MM_survey.pdf` (survey document)
* `Survey_analysis.ipynb`
* `LLM_judge.ipynb`

All text and image outputs are released under the CreativeCommons-Attribution-NonCommercial-ShareAlike v4.0 license (https://creativecommons.org/licenses/by-nc-sa/4.0/legalcode).