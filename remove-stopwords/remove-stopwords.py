def remove_stopwords(tokens, stopwords):
    kept=[]
    for token in tokens:
        if token not in stopwords:
            kept.append(token)
    return kept
