import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv('data.csv')
pop_data = data['Length of fav movie (in mins)']

# Question 1
print('Population mean (runtime in mins): ',np.mean(pop_data))
print('Population standard deviation (runtime in mins): ',np.std(pop_data))
mu = np.mean(pop_data)
sigma = np.std(pop_data)
plt.hist(pop_data,bins=30,color='blue',edgecolor='black')
plt.axvline(mu,color='red')
plt.savefig('histogram_question1.png')

# Question 2
n = 5 # sample size as group number is 1

# Question 3
sample_data_q3 = np.random.choice(pop_data,size=n)
sample_mean_q3 = np.mean(sample_data_q3)
sample_std_q3 = np.std(sample_data_q3,ddof=1) # unbiased estimator
print('Sample mean : ',sample_mean_q3)
print('Sample standard deviation : ',sample_std_q3)

# Question 4
sample_means = []
for _ in range(100):

    sample_data = np.random.choice(pop_data,size=n)
    sample_means.append(np.mean(sample_data))

sample_means = np.array(sample_means)
x_bar_avg = np.mean(sample_means)
print('Mean of sample means : ',x_bar_avg)
print('Standard error of sample means: ',np.std(sample_means))

mean_errors = sample_means - mu
print(mean_errors.mean())



