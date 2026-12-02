def nettoyage(train , test):
    train_copy = train.str.lower()
    test_copy = test.str.lower()

    train_copy = train_copy.drop_duplicates()
    test_copy = test_copy.drop_duplicates()

    return train_copy , test_copy