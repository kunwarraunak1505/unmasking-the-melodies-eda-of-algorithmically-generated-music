# Unmasking the Melodies: EDA of Algorithmically Generated Music

**Overview:**

This project performs an Exploratory Data Analysis (EDA) on a novel dataset of algorithmically generated music.  The goal is to uncover hidden patterns and correlations between various compositional parameters (e.g., tempo, key, rhythm complexity) and subjective aesthetic qualities (e.g., perceived pleasantness, energy level).  The analysis utilizes data visualization techniques to provide insights into the characteristics of the generated music and the relationships between its underlying parameters and perceived aesthetic appeal.

**How to Run:**

This project requires Python 3.x.  To run the analysis, first install the necessary dependencies listed in `requirements.txt` using pip:

```bash
pip install -r requirements.txt
```

Once the dependencies are installed, navigate to the project directory and run the main script:

```bash
python main.py
```

This will generate the EDA visualizations and output them to the specified location (detailed within the code).  Note that the dataset is assumed to be located in the `data` directory.  Adapt file paths as needed if your data is stored elsewhere.

**Example Output:**

The analysis will produce a series of visualizations, including but not limited to:

* Histograms and box plots illustrating the distribution of compositional parameters.
* Scatter plots showing correlations between different parameters.
* Heatmaps representing the correlation matrix between all parameters.
* Interactive plots (if applicable) allowing for deeper exploration of the data.

These visualizations will provide a comprehensive overview of the dataset and highlight key findings regarding the relationships between compositional parameters and perceived aesthetic qualities.  The specific visualizations generated may vary depending on the data and the analysis performed.  Consult the code for details on the specific visualizations produced.