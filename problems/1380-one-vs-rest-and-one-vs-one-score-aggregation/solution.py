import numpy as np

def ovr_predict(scores):
    """
    scores: (n_samples, n_classes) decision scores, one column per one-vs-rest classifier.
    Returns: (n_samples,) int array of predicted classes.
    """
    index = np.argmax(scores, axis=1)
    return index

def ovo_predict(pair_scores, n_classes):
    """
    pair_scores: (n_samples, n_pairs) decision scores, one column per pair (i, j), i < j,
                 in lexicographic order. Positive votes for j, otherwise for i.
    Returns: (n_samples,) int array of predicted classes (ties -> smallest index).
    """
    # Your code here
    pairs = [(i, j) for i in range(n_classes)
                    for j in range(i + 1, n_classes)]

    preds = []

    for scores in pair_scores:
        votes = [0] * n_classes

        for (i, j), score in zip(pairs, scores):
            if score > 0:
                votes[j] += 1
            else:
                votes[i] += 1

        preds.append(np.argmax(votes))

    return np.array(preds)