# Demonstration of Evolutionary-Adversarial Training in music generation with Markov's Chains

>**Project Status:** Initial Research Implementation

Here is the first stage of my research project, aimed at investigating the possibilities of applying a hybrid approach combining **adversarial learning** with **evolutionary algorithms** for generating sequentially representable content. At the current stage — constituting the methodological foundation of the project — I focus on **symbolic music generation**. The current version represents a prototype concept of **evolutionary adversarial training** in a low computational complexity environment.

---

## Architecture

The project implements a paradigm in which the learning process is not based on backpropagation of error (as in GANs), but on natural selection guided by a dynamic critic.

### 1. Generator (Evolutionary Markov Chains)

In this phase, **Markov Chains** are used as the generative model. This choice is motivated by the high interpretability of model weights.

* **Genome:** State transition matrix (note pitches 0-23).
* **Optimization:** Genetic algorithm (elite selection, uniform crossover, mutation).
* **Goal:** Exploration of sequence space to maximize the probability $P(\text{real})$ — deceiving the discriminator.

### 2. Discriminator (Probabilistic Fitness Function)

The role of critic is performed by a **Logistic Regression (LR)** model.

* **Input:** Vector of 78 statistical features of a sequence.
* **Output (Fitness):** Probability $P(\text{real})$, serving as direct feedback signal for the genetic algorithm.
* **Co-evolution:** The discriminator is cyclically retrained on the best individuals of the population, preventing convergence to local optima.

---

## Dataset and Feature Space

The system operates based on the attached dataset and performs aggressive dimensionality reduction, reducing a piece to a sequence of discrete tokens.

### Dataset

The repository contains a prepared folder `midi_files`, consisting exclusively of **piano compositions**.

### Data Processing Pipeline

1. **Serialization:** Processing each instrument separately (excluding percussion) and extracting melodic sequences from each instrument.
2. **Normalization:** Transposition to C3 base and limiting the range to 2 octaves ($0-23$).
3. **Tokenization:** Conversion of note pitches to relative values (0-23 relative to C3) in time windows $N=16$. The characteristics of the dataset (limitation to a single instrument) and serialization allow simplification of the problem to merely selecting successive note pitches, enabling fast testing of the architecture.

### Feature Engineering

The discriminator evaluates sequences based on a 78-dimensional feature vector:

| Feature Group | Dimension | Description | Significance |
| :--- | :---: | :--- | :--- |
| **Pitch Histogram** | 24 | Distribution density of notes | Determines tonality and dominants. |
| **Interval Histogram** | 47 | Histogram of differences ($\Delta t$) | Metric of melody smoothness (leaps vs. steps). |
| **Global Statistics** | 4 | $\mu$, $\sigma$, Range, Uniq | Complexity and dynamics of phrase. |
| **Directionality** | 2 | Up/down movements | Ascending and descending trends. |
| **Avg Abs Interval** | 1 | Average leap | Characteristic "jumpiness" of melody. |

---

## Experiment Reproduction

The project is prepared for immediate execution (Out-of-the-Box). All research code and data are in the repository.

### Requirements

The project requires Python 3.8+ and the following libraries:

```bash
pip install pretty_midi numpy scikit-learn matplotlib
```

### Installation and Execution

1. **Clone the repository** or download project files
2. **Install dependencies** (see above)
3. **Run the notebook** `Notebook_1.ipynb` in Jupyter or JupyterLab

```bash
jupyter notebook Notebook_1.ipynb
```

Or use the Python file (if available):

```bash
python Markov_Poc.py
```

### Project Structure

```
.
├── Notebook_1.ipynb # Main notebook with implementation
├── midi_files/ # Folder with MIDI files for training
│ └── *.mid # Piano compositions
├── best_markov_matrix.npy # Saved Markov matrix (after training)
├── training_metadata.npy # Training metadata
├── fitness_history.png # Fitness evolution graph
└── generated_music.mid # Example generated music
```

---

## Training Parameters

Main parameters of the `adversarial_training_loop()` function:

| Parameter | Default Value | Description |
|-----------|----------------|---------|
| `target_avg_fitness` | 0.5 | Target average fitness to achieve |
| `max_generations` | 500 | Maximum number of generations |
| `population_size` | 30 | Size of Markov matrix population |
| `sequences_per_eval` | 100 | Number of sequences generated for evaluation |
| `retrain_every` | 10 | Frequency of discriminator retraining |
| `patience` | 50 | Number of generations without improvement before stopping |
| `min_improvement` | 0.001 | Minimum fitness improvement considered progress |
| `enable_discriminator_retraining` | True | Whether to enable co-evolution |

---

## Training Results

Upon completion of training, the following files are generated:

- **`best_markov_matrix.npy`** - best Markov transition matrix (can be used to generate new music)
- **`training_metadata.npy`** - training metadata (fitness, number of generations, etc.)
- **`fitness_history.png`** - graph of fitness evolution over time
- **`generated_chopin_style.mid`** - example generated music

## 🔬 Mechanism of Operation

### 1. Initialization

- Loading real sequences from MIDI files
- Creating random sequences as negative examples
- Training the initial classifier

### 2. Generator Evolution

- Population of Markov matrices evolves through:
- **Selection**: choosing the best matrices (elite)
- **Crossover**: uniform crossover between parents
- **Mutation**: random changes in matrices

### 3. Co-Evolution

- Every N generations the discriminator is retrained on:
- Real sequences
- Evolved sequences from the best generator
- Random sequences (to avoid forgetting basics)

### 4. Training Termination

Training ends when:
- Target fitness is reached (`target_avg_fitness`)
- Plateau detected (no improvement for `patience` generations)
- Maximum number of generations reached (`max_generations`)

---

## Results Interpretation

### Fitness Score

- **Fitness = P(real)** - probability that a sequence is real
- Value 0.5 means the discriminator cannot distinguish generated sequence from real
- Higher fitness = better quality of generated sequences

### Fitness Graph

The graph shows:
- **Best Fitness** - best fitness in each generation
- **Average Fitness** - average population fitness (key metric)
- **Regression line** - trend of changes
- **Target line** - target fitness line (0.5)

---

## Troubleshooting

### Problem: No MIDI files found

```
ERROR: No MIDI files found!
```

**Solution**: Make sure the `midi_files/` folder exists and contains `.mid` files

### Problem: Low fitness

**Possible causes**:
- Too little training data
- Too aggressive mutation parameters
- Discriminator too strong

**Solution**:
- Increase `sequences_per_eval`
- Decrease `mutation_rate` or `mutation_strength`
- Increase `retrain_every` (rarer discriminator retraining)

### Problem: Training too long

**Solution**:
- Decrease `max_generations`
- Decrease `patience` (faster plateau detection)
- Increase `min_improvement` (less sensitive to small changes)

---

## Technical Notes

- Sequences are normalized to range 0-23 (2 octaves relative to C3)
- Sequence length: 16 notes
- Markov matrix: 24x24 (24 possible note pitches)
- Each note in MIDI has duration of 0.5 seconds
- Default tempo: 120 BPM

## General Notes

Due to not taking rhythm into account and limitation to monophony, generated sequences **will not be realistic**. The project aims to **demonstrate the idea of evolutionary-adversarial training**, not to create a high-quality music generator.

## 📄 License

This project is provided under the **MIT License**. This means you can freely use, modify, and distribute it, both for commercial and non-commercial purposes, provided you retain information about the author. I encourage the use of this code for educational purposes and as a basis for further experiments with evolutionary algorithms.

## 👤 Author

**Michał Kocher**


Do you have questions or suggestions? Contact me:
- LinkedIn: www.linkedin.com/in/michał-kocher-83a148307
- GitHub: https://github.com/michal-kocher
- Email: michal.kocher.research@gmail.com