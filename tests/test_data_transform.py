"""Comprehensive tests for data_transform module (previously 16% coverage)."""

import pytest

from src.utils.data_transform import (
    chunk,
    deep_merge,
    flatten,
    group_by,
    invert_dict,
    partition,
    pluck,
    unique,
    zip_dict,
)


class TestFlatten:
    def test_already_flat(self):
        assert flatten([1, 2, 3]) == [1, 2, 3]

    def test_one_level(self):
        assert flatten([[1, 2], [3, 4]]) == [1, 2, 3, 4]

    def test_deeply_nested(self):
        assert flatten([1, [2, [3, [4]]]]) == [1, 2, 3, 4]

    def test_empty(self):
        assert flatten([]) == []

    def test_mixed_types(self):
        assert flatten([1, "a", [2, "b"]]) == [1, "a", 2, "b"]

    def test_empty_sublists(self):
        assert flatten([[], [1], [], [2]]) == [1, 2]


class TestChunk:
    def test_even_split(self):
        assert chunk([1, 2, 3, 4], 2) == [[1, 2], [3, 4]]

    def test_uneven_split(self):
        assert chunk([1, 2, 3, 4, 5], 2) == [[1, 2], [3, 4], [5]]

    def test_size_larger_than_list(self):
        assert chunk([1, 2], 5) == [[1, 2]]

    def test_size_one(self):
        assert chunk([1, 2, 3], 1) == [[1], [2], [3]]

    def test_empty_list(self):
        assert chunk([], 3) == []

    def test_invalid_size_zero(self):
        with pytest.raises(ValueError):
            chunk([1, 2, 3], 0)

    def test_invalid_size_negative(self):
        with pytest.raises(ValueError):
            chunk([1, 2, 3], -1)

    def test_invalid_size_type(self):
        with pytest.raises(ValueError):
            chunk([1, 2, 3], "two")


class TestUnique:
    def test_with_duplicates(self):
        assert unique([1, 2, 2, 3, 1]) == [1, 2, 3]

    def test_no_duplicates(self):
        assert unique([1, 2, 3]) == [1, 2, 3]

    def test_all_same(self):
        assert unique([1, 1, 1]) == [1]

    def test_empty(self):
        assert unique([]) == []

    def test_preserves_order(self):
        assert unique([3, 1, 2, 1, 3]) == [3, 1, 2]

    def test_strings(self):
        assert unique(["a", "b", "a"]) == ["a", "b"]


class TestGroupBy:
    def test_by_length(self):
        result = group_by(["hi", "hey", "ho", "bye"], len)
        assert result == {2: ["hi", "ho"], 3: ["hey", "bye"]}

    def test_by_parity(self):
        result = group_by([1, 2, 3, 4, 5], lambda x: x % 2)
        assert result == {1: [1, 3, 5], 0: [2, 4]}

    def test_empty(self):
        assert group_by([], str) == {}

    def test_single_group(self):
        result = group_by([2, 4, 6], lambda x: "even")
        assert result == {"even": [2, 4, 6]}


class TestZipDict:
    def test_basic(self):
        assert zip_dict(["a", "b"], [1, 2]) == {"a": 1, "b": 2}

    def test_empty(self):
        assert zip_dict([], []) == {}

    def test_mismatched_lengths(self):
        with pytest.raises(ValueError):
            zip_dict(["a", "b"], [1])


class TestInvertDict:
    def test_basic(self):
        assert invert_dict({"a": 1, "b": 2}) == {1: "a", 2: "b"}

    def test_empty(self):
        assert invert_dict({}) == {}

    def test_duplicate_values_raises(self):
        with pytest.raises(ValueError):
            invert_dict({"a": 1, "b": 1})

    def test_type_error(self):
        with pytest.raises(TypeError):
            invert_dict("not a dict")


class TestDeepMerge:
    def test_flat_merge(self):
        assert deep_merge({"a": 1}, {"b": 2}) == {"a": 1, "b": 2}

    def test_override(self):
        assert deep_merge({"a": 1}, {"a": 2}) == {"a": 2}

    def test_nested_merge(self):
        d1 = {"a": {"x": 1, "y": 2}}
        d2 = {"a": {"y": 3, "z": 4}}
        result = deep_merge(d1, d2)
        assert result == {"a": {"x": 1, "y": 3, "z": 4}}

    def test_nested_override_with_non_dict(self):
        d1 = {"a": {"x": 1}}
        d2 = {"a": "replaced"}
        assert deep_merge(d1, d2) == {"a": "replaced"}

    def test_empty_dicts(self):
        assert deep_merge({}, {}) == {}

    def test_type_error(self):
        with pytest.raises(TypeError):
            deep_merge("not", "dicts")


class TestPluck:
    def test_basic(self):
        data = [{"name": "Alice", "age": 30}, {"name": "Bob", "age": 25}]
        assert pluck(data, "name") == ["Alice", "Bob"]

    def test_missing_key(self):
        data = [{"name": "Alice"}, {"age": 25}]
        assert pluck(data, "name") == ["Alice", None]

    def test_empty_list(self):
        assert pluck([], "key") == []


class TestPartition:
    def test_even_odd(self):
        evens, odds = partition([1, 2, 3, 4, 5], lambda x: x % 2 == 0)
        assert evens == [2, 4]
        assert odds == [1, 3, 5]

    def test_all_true(self):
        trues, falses = partition([2, 4, 6], lambda x: x % 2 == 0)
        assert trues == [2, 4, 6]
        assert falses == []

    def test_all_false(self):
        trues, falses = partition([1, 3, 5], lambda x: x % 2 == 0)
        assert trues == []
        assert falses == [1, 3, 5]

    def test_empty(self):
        trues, falses = partition([], lambda x: True)
        assert trues == []
        assert falses == []
