---
canonical_link: "https://medium.com/p/4dc59c076e0f"
date_exported_from_medium: "November 10, 2025"
---



### Implementing Quantitative Risk Analysis in Python
Step 1: Import Libraries and Load Data
python
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns


# Load the dataset
data = pd.read_csv('infrastructure_project_data.csv')


# Display the first few rows
print(data.head())


```### Monte Carlo Simulation```
Monte Carlo simulation models uncertainty by generating thousands of random scenarios based on probability distributions. It calculates the NPV distribution and estimates the probability of cost overruns.

Step 1: Define Probability Distributions
```
# Define probability distributions for uncertain variables
num_simulations = 10000
discount_rate = 0.03  # 3% Discount Rate


# Construction Costs: Normally distributed with mean and standard deviation
construction_costs = np.random.normal(data['construction_costs'].mean(), 
                                      data['construction_costs'].std(), 
                                      num_simulations)


# Revenue: Triangular distribution (Min, Mode, Max)
revenue = np.random.triangular(data['revenue'].min(), 
                               data['revenue'].mean(), 
                               data['revenue'].max(), 
                               num_simulations)


# Step 2: Calculate Net Present Value (NPV)
 
# Calculate Present Value of Costs and Revenues
npv = (revenue - construction_costs) / (1 + discount_rate) ** data['year']


# Calculate NPV for each simulation
total_npv = npv.sum(axis=0)
print(f'Mean NPV: ${total_npv.mean():,.2f}')


# Step 3: Plot NPV Distribution

sns.histplot(total_npv, bins=50, color='blue', kde=True)
plt.title('NPV Distribution for Infrastructure Project')
plt.xlabel('Net Present Value (NPV)')
plt.ylabel('Frequency')
plt.savefig('npv_distribution.png')
plt.show()
