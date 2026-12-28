"""Test default binds for trigger/acknowledge question types."""

from tests.pyxform_test_case import PyxformTestCase


class TestTriggerQuestionTypeOutput(PyxformTestCase):
    def test_trigger_has_default_string_bind(self):
        """A trigger question should be bound as a string without extra bind columns."""
        self.assertPyxformXform(
            name="trigger-default-bind",
            md="""
            | survey |
            | | type    | name | label |
            | | trigger | q1   | Q1    |
            """,
            xml__xpath_match=[
                "/h:html/h:head/x:model/x:bind[@nodeset='/trigger-default-bind/q1' and @type='string']",
                "/h:html/h:body/x:trigger[@ref='/trigger-default-bind/q1']",
            ],
        )

    def test_acknowledge_retains_default_string_bind(self):
        """The documented acknowledge alias should retain its string bind."""
        self.assertPyxformXform(
            name="acknowledge-default-bind",
            md="""
            | survey |
            | | type        | name | label |
            | | acknowledge | q1   | Q1    |
            """,
            xml__xpath_match=[
                "/h:html/h:head/x:model/x:bind[@nodeset='/acknowledge-default-bind/q1' and @type='string']",
                "/h:html/h:body/x:trigger[@ref='/acknowledge-default-bind/q1']",
            ],
        )
