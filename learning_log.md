Progress:

1) Understand the purpose of the project before writing code. Ask what problem you are trying to solve, who will use the model, and what happens when it makes a mistake. This helped me understand why catching claims matters more than getting a high accuracy score.

2) Take time to understand the data. Check for missing values and look at how many videos are in each group. I learned that a group can have more total likes simply because it has more videos. Comparing likes per video gives me a better view of typical engagement.

3) Check how you create each model input. I explored common words and where words and numbers appeared in transcripts. I learned that if I use `claim_status` to create an input, I can give the model the answer by accident. This is called data leakage.

4) Give training, validation, and testing different jobs. I used training data to fit the model, validation folds to compare cutoffs, and a separate test set to measure baseline performance.

5) Look at the mistakes behind the score. A video labeled `claim` that the model predicts as `opinion` is a false negative. The confusion matrix helped me see how many claims the model missed, even when overall accuracy was high.

6) Check what happens when you change the cutoff. At 0.40, the model caught 93 more claims in validation than it did at 0.50. I learned that the same model can make different decisions when I change the score it needs to predict a claim.

7) Compare training and validation results. At the largest training size, claim recall was 92.90% on training videos and 92.94% on validation videos. The close scores showed no clear sign of overfitting on recall. Both scores were still rising as I added more training videos.

8) Look at individual mistakes to decide what to try next. I prepared a table with each missed claim's video ID, transcript, actual label, predicted label, claim score, likes, shares, comments, and account verification status. I can now review the examples and look for one pattern worth testing.

9) cerating new and linked notebooks so the ideas are flowing rather then stack in one big notebook.