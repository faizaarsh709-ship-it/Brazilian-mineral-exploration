# Brazilian Mineral Resource Exploration Using Geospatial Analysis and Machine Learning

## Project Overview

This research project explores the relationship between mineral occurrence records and geological characteristics across the state of Minas Gerais, Brazil.

The study integrates mineral occurrence data, geological information, and municipal boundaries to investigate patterns associated with gold occurrences. Geospatial analysis and preliminary machine learning techniques are used to explore the potential of data-driven approaches in mineral resource exploration.

## Objectives

- Analyze gold and iron occurrence records across Minas Gerais.
- Integrate geological and mineral occurrence datasets at the municipal level.
- Explore geological characteristics associated with recorded gold occurrences.
- Apply machine learning for preliminary gold occurrence classification.
- Evaluate model performance using spatial cross-validation.

## Data Sources

- **Brazilian Geological Survey (SGB):** Mineral occurrence and geological information.
- **geobr:** Municipal boundary dat~~~~a for Brazil.

## Methodology

1. Data collection and exploration.
2. Geospatial processing and municipal-level aggregation.
3. Integration of mineral and geological datasets.
4. Exploratory data analysis.
5. Machine learning classification.
6. Spatial cross-validation and model evaluation.

## Preliminary Results

The integrated dataset contains 853 municipalities.

Spatial cross-validation produced the following preliminary average results:

- Balanced Accuracy: 0.727
- Precision: 0.299
- Recall: 0.693
- F1-score: 0.407

These results indicate an initial ability to identify municipalities with recorded gold occurrences. Further testing and validation are necessary.

## Technologies

- Python
- GeoPandas
- Pandas
- Matplotlib
- Scikit-learn
- geobr
- QGIS

## Research Significance

This project demonstrates the application of geospatial data integration and introductory machine learning techniques to mineral exploration research. It provides a foundation for further investigation into data-driven mineral prospectivity analysis.

## Limitations

The analysis uses municipal-level aggregated occurrence records. Recorded occurrences do not necessarily represent confirmed deposits, and the data may contain reporting and sampling biases. The current model is exploratory and should not be interpreted as a validated mineral prospectivity map.

## Author

Mining Engineering Master's Student  
Federal University of Ouro Preto (UFOP), Brazil

## Project Map

![Gold Occurrence Distribution in Minas Gerais](maps/Gold_Occurrence_Distribution_Minas_Gerais.img.png)

## Geological Map with Gold Occurrences

![Geological Map of Minas Gerais with Gold Occurrences](maps/Geological%20Map%20of%20Minas%20Gerais%20with%20Gold%20Occurance.png)
