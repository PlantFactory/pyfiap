
import unittest
from datetime import datetime, timezone
from types import SimpleNamespace
from unittest.mock import Mock

from pyfiap.fiap import APP


class Node(SimpleNamespace):
  def __contains__(self, name):
    return hasattr(self, name)


class TestMissingValue(unittest.TestCase):

  def setUp(self):
    self.now = datetime.now(timezone.utc)
    self.point_id = "http://example.com/temperature"

  def make_value(self, value):
    return Node(value=value, _time=self.now)

  def make_point(self, values):
    return Node(_id=self.point_id, value=values)

  def make_record(self, value):
    return {
      "point_id": self.point_id,
      "value": value,
      "time": self.now
    }

  def fetch(self, body):
    app = APP.__new__(APP)
    app.soap_client = Mock()

    app.soap_client.service.query.return_value = Node(
      header=Node(OK=None, query=Node()),
      body=body
    )

    return app.fetch_latest(self.point_id)

  # Normal measurement
  def test_normal_value(self):
    point = self.make_point([self.make_value(25.0)])
    self.assertEqual(
      self.fetch(Node(point=[point])),
      [self.make_record(25.0)]
    )

  # Missing value attribute
  def test_missing_value_attribute(self):
    point = Node(_id=self.point_id)
    self.assertEqual(self.fetch(Node(point=[point])), [])

  # None instead of a value list
  def test_none_value_list(self):
    point = self.make_point(None)
    self.assertEqual(self.fetch(Node(point=[point])), [])

  # Empty value list
  def test_empty_value_list(self):
    point = self.make_point([])
    self.assertEqual(self.fetch(Node(point=[point])), [])

  # Missing measurement
  def test_missing_measurement(self):
    point = self.make_point([Node(_time=self.now)])
    self.assertEqual(self.fetch(Node(point=[point])), [])

  # None measurement
  def test_none_measurement(self):
    point = self.make_point([self.make_value(None)])
    self.assertEqual(self.fetch(Node(point=[point])), [])

  # Preserve valid zero values
  def test_zero_value(self):
    point = self.make_point([self.make_value(0)])
    self.assertEqual(
      self.fetch(Node(point=[point])),
      [self.make_record(0)]
    )

  # Preserve valid empty strings
  def test_empty_string(self):
    point = self.make_point([self.make_value("")])
    self.assertEqual(
      self.fetch(Node(point=[point])),
      [self.make_record("")]
    )

  # Missing point attribute
  def test_missing_point(self):
    self.assertEqual(self.fetch(Node()), [])

  # None point list
  def test_none_point(self):
    self.assertEqual(self.fetch(Node(point=None)), [])

  # Missing body
  def test_missing_body(self):
    self.assertEqual(self.fetch(None), [])

  # Mixed valid and missing measurements
  def test_mixed_values(self):
    point = self.make_point([
      self.make_value(25.0),
      self.make_value(None),
      self.make_value(0),
      self.make_value(26.0)
    ])

    self.assertEqual(
      self.fetch(Node(point=[point])),
      [
        self.make_record(25.0),
        self.make_record(0),
        self.make_record(26.0)
      ]
    )

  # Nested point sets
  def test_nested_point_set(self):
    point = self.make_point([self.make_value(25.0)])
    child = Node(point=[point])
    parent = Node(point_set=[child], point=[])

    self.assertEqual(
      self.fetch(parent),
      [self.make_record(25.0)]
    )


if __name__ == "__main__":
  unittest.main()

