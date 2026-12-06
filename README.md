# TikTok_Status

Classify TikTok videos as claims or opinions using machine learning.

This project builds a machine learning model that classifies reported TikTok videos as claims or opinions. The goal is to help moderators decide which reports to review first. Missing a claim is the more costly error because the video may be overlooked. Flagging an opinion as a claim adds work for a human reviewer.

Progress:

1) I defined the goal and chose `claim` as the positive class. I chose claim recall as the main metric because it tells me how many claims the model catches.

2) I explored 19,084 labeled videos in Jupyter Notebook. I checked for missing values and compared engagement, account verification, and transcript patterns.

3) I trained a logistic regression model using likes, shares, comments, and account verification status. I used 80% of the data for training and 20% for testing.

4) At the 0.50 cutoff, the model reached 95.94% accuracy, 91.94% claim recall, and 100% claim precision on the test set. It missed 155 claims.

5) In five validation folds, lowering the cutoff to 0.40 reduced missed claims from 636 to 543. The model flagged zero opinions at either cutoff in these folds.

6) I built a learning curve and prepared a table of missed claims with their video IDs, transcripts, model scores, and engagement details. My next step is to read some of these transcripts and look for patterns in the mistakes.