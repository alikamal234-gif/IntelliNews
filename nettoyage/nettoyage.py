
def nettoyage(train, test):

    train = train.copy()
    test = test.copy()

    train["text"] = train["text"].str.lower()
    test["text"] = test["text"].str.lower()

    train = train.drop_duplicates(subset=["text"])
    test = test.drop_duplicates(subset=["text"])

    return train, test
