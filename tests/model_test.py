import unittest

from jsonschema import SchemaError
from pydantic import ValidationError

from python_aicq_common.llm import get_model_info, get_model_list
from python_aicq_common.model import (
    ConversionMethod,
    DataExtractionJobRequest,
    EFSATopic,
    EnumPromptElementType,
    NumberPromptElementType,
    PromptElement,
    PromptTemplate,
    StringPromptElementType,
    StructuredOutputSchema,
)

valid_schema = {
    "type": "object",
    "properties": {
        "population_of_dairy_cows": {
            "description": "at least one of the populations studied was dairy cows (any lactation status, any age except calves and youngstock, including heifers in the last third of gestation) ",
            "type": "boolean",
        },
        "housing_system": {
            "description": "article refers to at least one housing system or practice of keeping dairy cows",
            "type": "boolean",
        },
        "mastitis": {
            "description": "study is on mastitis and not on case studies of mastitis outbreaks ",
            "type": "boolean",
        },
        "cattle": {
            "description": "study is on cattle and not other animals such as calves, sheep, goat ",
            "type": "boolean",
        },
        "topic_housing": {
            "description": "study is on housing systems and not on breeding, feeding, fertility, udder cleanliness and other welfare indicators, milk production, mortality, description of management without associations to health ",
            "type": "boolean",
        },
        "study_design": {
            "description": "study design is observational or epidemiological studies or experimental studies",
            "type": "boolean",
        },
    },
    "required": [
        "population_of_dairy_cows",
        "housing_system",
        "mastitis",
        "cattle",
        "topic_housing",
        "study_design",
    ],
}


class MyTest(unittest.TestCase):

    def test_modelinfo(self):
        self.assertSetEqual(
            set(get_model_list("create")),
            {
                "autocat-runtime-create-1c-llm-claude-opus-4_6",
                "autocat-runtime-create-1c-llm-claude-opus-4_8",
                "autocat-runtime-create-1c-llm-claude-opus-5",
                "autocat-runtime-create-1c-llm-claude-sonnet-4_5",
                "autocat-runtime-create-1c-llm-claude-sonnet-4_6",
                "autocat-runtime-create-1c-llm-gpt4o",
                "autocat-runtime-create-1c-llm-gpt4o-mini",
                "autocat-runtime-create-1c-llm-gpt5",
                "autocat-runtime-create-1c-llm-gpt5_1",
                "autocat-runtime-create-1c-llm-gpt5_4",
                "autocat-runtime-create-1c-llm-gpt5_5",
                "autocat-runtime-create-1c-llm-gpt5_6-luna",
                "autocat-runtime-create-1c-llm-gpt5_6-sol",
                "autocat-runtime-create-1c-llm-gpt5_6-terra",
                "autocat-runtime-create-1c-llm-gpt5-mini",
                "autocat-runtime-create-1c-llm-gpt5-nano",
            },
        )

        self.assertSetEqual(
            {get_model_info(m)["limits"]["max_tokens"] for m in get_model_list("create")},
            {128000, 64000, 16384},
        )
        self.assertEqual(
            len(
                [
                    get_model_info(m)["benchmarks"]["benchlm"]["overall"]
                    for m in get_model_list("create")
                ]
            ),
            16,
        )

        self.assertSetEqual(
            {get_model_info(m)["oca"][0] for m in get_model_list("create")},
            {"azure", "anthropic"},
        )

    def test_invalid(self):
        with self.assertRaises(Exception):  # noqa: B017
            get_model_info("hallo")

    def test_output_schema_invalid(self):
        with self.assertRaises(SchemaError):
            StructuredOutputSchema(json_schema={"type": "invalid"})

    def test_output_valid(self):
        StructuredOutputSchema(json_schema=valid_schema)
        StructuredOutputSchema(json_schema={"properties": {"a_thing": {}}})

    def test_correct_enum(self):
        StructuredOutputSchema(
            json_schema={
                "type": "object",
                "properties": {"housing_system": {"description": "d", "enum": [1, 2, 3]}},
                "required": ["housing_system"],
            }
        )

    def test_incorrect_enum(self):
        with self.assertRaises(ValidationError):
            StructuredOutputSchema(
                json_schema={
                    "type": "object",
                    "properties": {
                        "housing_system": {
                            "description": "d",
                            "enum": [],
                        }
                    },
                    "required": ["housing_system"],
                }
            )

    def test_correct_multi_enum(self):
        StructuredOutputSchema(
            json_schema={
                "type": "object",
                "properties": {
                    "housing_system": {
                        "description": "d",
                        "type": "array",
                        "items": {
                            "type": "string",
                            "enum": ["foo", "bar"],
                        },
                    }
                },
                "required": ["housing_system"],
            }
        )

    def test_incorrect_multi_enum(self):
        with self.assertRaises(ValidationError):
            StructuredOutputSchema(
                json_schema={
                    "type": "object",
                    "properties": {
                        "housing_system": {
                            "description": "d",
                            "type": "array",
                            "items": {
                                "type": "string",
                                "enum": [],
                            },
                        }
                    },
                    "required": ["housing_system"],
                }
            )

    def test_incorrect_string_with_enum(self):
        with self.assertRaises(ValidationError):
            StructuredOutputSchema(
                json_schema={
                    "type": "object",
                    "properties": {
                        "housing_system": {"description": "d", "type": "string", "enum": ["a", "b"]}
                    },
                    "required": ["housing_system"],
                }
            )

    def test_snippet_type(self):
        PromptElement(
            name="species",
            efsa_topic=EFSATopic.AHAW,
            tags=set(),
            description="which species is the study about ?",
            element_type=StringPromptElementType(),
        ),
        PromptElement(
            name="species",
            efsa_topic=EFSATopic.AHAW,
            tags={"test"},
            description="which species is the study about ?",
            element_type=EnumPromptElementType(options=["a", "b"]),
        ),
        PromptElement(
            name="num_animals",
            tags={"a", "b"},
            efsa_topic=EFSATopic.AHAW,
            description="how many animals were studied",
            element_type=NumberPromptElementType(),
        )

    def test_job_request(self):
        DataExtractionJobRequest(
            prompt="test prompt  ${schema} and ${content} placeholders, replaced at runtime.",
            screening_schema=StructuredOutputSchema(json_schema=valid_schema),
            models=["gpt-5"],
            conversion_method=ConversionMethod.to_image,
        )

    def test_invalid_prompt_template(self):
        with self.assertRaises(ValidationError):
            PromptTemplate("should fail")
