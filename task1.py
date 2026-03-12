class FlatIterator:

    def __init__(self, list_of_list):
        self.list_of_lists = list_of_list

    def __iter__(self):
        self.cursor = 0
        self.inner_cursor = 0
        return self

    def __next__(self):
        while len(self.list_of_lists) > self.cursor:
            if len(self.list_of_lists[self.cursor]) > self.inner_cursor:
                item = self.list_of_lists[self.cursor][self.inner_cursor]
                self.inner_cursor += 1
                return item
            self.cursor += 1
            self.inner_cursor = 0
        raise StopIteration


#
def test_1():

    list_of_lists_1 = [
        ['a', 'b', 'c'],
        ['d', 'e', 'f', 'h', False],
        [1, 2, None]
    ]

    for flat_iterator_item, check_item in zip(
            FlatIterator(list_of_lists_1),
            ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None]
    ):

        assert flat_iterator_item == check_item

    assert list(FlatIterator(list_of_lists_1)) == ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None]


if __name__ == '__main__':
    test_1()