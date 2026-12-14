# Bayesian-network

This submission implements a Naïve Bayes classifier in Python to estimate full posterior probabilities across ten Shakespeare plays for a given input line of text, using log-probabilities and the log-sum-exp trick to avoid numerical underflow. It builds on the word-cleaning and bag-of-words pipeline from earlier stages of the lab.

#Steps

Text Cleaning (clean_text): Converts text to lowercase, strips non-alphabetical characters, removes extra whitespace, and trims trailing spaces.  

Bag-of-Words Model (wordbag & build_wordbag): Reads each play's text file with UTF-8 encoding, counts word frequencies and total words per play, and builds the combined vocabulary across all ten plays.  
Laplace-Smoothed Log-Posterior & Log-Sum-Exp: Computes log-likelihoods with Laplace smoothing and a uniform prior, then normalizes across all plays before exponentiating to get percentages.  
