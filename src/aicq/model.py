import datetime
from enum import Enum, StrEnum

from pydantic import AfterValidator, BaseModel, Field, RootModel, ValidationError, confloat, constr,field_validator,StringConstraints
from typing import Annotated, Any,List,Literal,Union
from uuid import UUID
from jsonschema import validate
from jsonschema import Draft202012Validator



latest_meta_schema = Draft202012Validator.META_SCHEMA
meta_validator = Draft202012Validator(latest_meta_schema)

def assert_valid_schema(value):
    meta_validator.check_schema(value)
    for name,info in value['properties'].items():
        if 'enum' in info:
            enum_vals = info['enum']
            if len(enum_vals)==0:
                raise ValueError(f"enum '{name}' has no enum_values")
        if info.get('type')=='array':
            enum_vals=info['items']['enum']
            if len(enum_vals)==0:
                raise ValueError(f"multi-enum '{name}' has no enum_values")
        if info.get('type') in {'string',"integer","number","boolean"}:    
            if 'enum' in info:
                raise ValueError(f"'{name}' cannot have enum_values")
            
            
            
        
    return value
    

class DOI(RootModel[Annotated[str, Field(pattern=r"^10.*$")]]):
    root: Annotated[str, Field(pattern=r"^10.*$")] = Field(..., examples=["10.2903/j.efsa.2026.10049"])
    """
    Digital Object Identifier
    """

    


class IRRDataExtractionItem(BaseModel):
    variable_name: str 
    all_values: list[Any] 
    models: list[str]
    unalike_score: Annotated[float, Field(ge=0.0, le=1.1)] | None = None
    """
    Used if the variable is type 'categorical' or 'binary'. see R function ragree::unalike
    """
    string_distance: Any | None = None
    """
    Used if the variable is type 'text'. Uses 'edit distance' to calculate  text similarity metrices and then aggregate via xxxx into a single value
    """
    embedding_distance: Annotated[float, Field(ge=0.0, le=1.1)] | None = None
    """
    Used if the variable is type 'text', Uses sentence-transformer to calculate embeddings and pair-wise cosine distance as text similarity metric and then aggregate via mean to a single value
    """
    normalized_coefficient_of_variation: float | None = None
    """
    Used if the variable is type 'number'
    """
    string_irr_strength: Annotated[float, Field(ge=0.0, le=1.1)] | None = None
    """
    Used if the variable is type 'string'. Contains the LLM agreement scale (0.0-1.0).
    """
    string_irr_justification:  str | None = None
    """
    Used if the variable is type 'string'. Contains the LLM justification of agreement/disagreement.
    """
    consensus_result: str | None = None
    """
    Used if the variable is type 'string'. Contains the dominating/merged result
    produced by the judge LLM from the multiple LLM extractions.
    """


class IRRDataExtraction(RootModel[list[IRRDataExtractionItem]]):
    root: list[IRRDataExtractionItem] = Field(
        ..., examples=[{"variable_name": "is_primary?", "unalike_score": 0.5}]
    )


class PromptTemplate(RootModel[str]):
    
    @field_validator('root', mode='after')  
    @classmethod
    def has_placeholders(cls, value: str) -> str:
            if "${schema}" not in value or "${content}" not in value:
                raise ValueError("${schema} and/or ${content} are missing from prompt template")
            else:
                return value

    
    root: str = Field(
        ...,
        examples=[
            "extract data from the following text:\n---------------------------------------------\n${content}"
        ],
    )
    """
    The overall template of the prompt must contain 2 placeholders. ${schema} and ${content} which will be replaced at runtime.
    """

class StructuredOutputSchema(BaseModel):
    """
    JSON schema defining the shape of the data to extract
    """

    json_schema:   Annotated[dict[str, Any], AfterValidator(assert_valid_schema)] 
    
    




class ExtractedValue(BaseModel):
    variable_name: str
    variable_value: Any
    
class ExtractedValues(RootModel[list[ExtractedValue]]):
    root: list[ExtractedValue]



class DataExtractionResultMultiple(BaseModel):
    model_id: str
    doi: DOI
    extracted_values_array: list[ExtractedValues]
    files: list[str]


class DataExtractionResult(BaseModel):
    model_id: str
    doi: DOI
    extracted_values: ExtractedValues
    files: list[str]




class BibliographicReference(BaseModel):
    TY: str | None = None
    AU: str | None = None
    PY: int | None = None
    DA: str | None = None
    TI: str | None = None
    T2: str | None = None
    SP: int | None = None
    EP: int | None = None
    VL: int | None = None


class BibliographicReferenceList(RootModel[list[BibliographicReference]]):
    root: list[BibliographicReference]


class TitleAbstract(BaseModel):
    """
    Holds the title and abstract of a scientific paper
    """

    title: str
    abstract: str






class ValidationDataExtractionItem(BaseModel):
    variable_name: str | None = None
    agreement_with_ground_truth: Annotated[float, Field(ge=0.0, le=1.0)] | None = None
    """
    Some form of scoring, able to compare single ground trueth and multiple LLM extractions/predictions. Need to work for categorical/binary variables, but also for text variables and produce a single score. Maybe this needs first an 'agreement' (using mayority vote ??. 'LLM as judge to summarize for text' ?) calculation for the multiple LLMs before comparing with single ground trueth
    """


class ValidationDataExtraction(RootModel[list[ValidationDataExtractionItem]]):
    root: list[ValidationDataExtractionItem]


class ValidationScreeningItem(BaseModel):
    variable_name: str | None = None
    agreement_with_ground_truth: Annotated[float, Field(ge=0.0, le=1.0)] | None = None
    """
    Some form of scoring, able to compare single ground trueth and multiple LLM extractions/predictions. Need to work for 'boolean' variables.  Maybe this needs first an 'agreement' (using mayority vote ??. ) calculation for the multiple LLMs before comparing with single ground trueth
    """


class ValidationScreening(RootModel[list[ValidationScreeningItem]]):
    root: list[ValidationScreeningItem]


class ScreeningAgreement(RootModel[Annotated[float, Field(ge=0.0, le=1.0)]]):
    root: Annotated[float, Field(ge=0.0, le=1.0)]
    """
    Aggrement mong different LLMs regaring a screening variable prediction
    """


class FleissKappa(RootModel[Annotated[float, Field(ge=0.0, le=1.0)]]):
    root: Annotated[float, Field(ge=0.0, le=1.0)]


class ScreeningDecisionItem(BaseModel):
    screening_criteria: str
    screening_criteria_decision: bool


class ScreeningDecision(RootModel[list[ScreeningDecisionItem]]):
    root: list[ScreeningDecisionItem] = Field(
        ...,
        examples=[
            {"screening_criteria": "is_primary", "screening_criteria_decision": True}
        ],
    )








class ScreeningResult(BaseModel):
    model_id: str
    doi: DOI | None = None
    title_abstract: TitleAbstract
    screening_decision: ScreeningDecision


class IRRScreeningItem(BaseModel):
    variable_name: str
    screening_agreement: ScreeningAgreement


class IRRScreening(RootModel[list[IRRScreeningItem]]):
    root: list[IRRScreeningItem]


class Validation(BaseModel):
    model_id: str | None = None
    prompt_template: PromptTemplate | None = None
    documents: BibliographicReferenceList | None = None
    score: float | None = None


class VariableExtractionPrompt(BaseModel):
    id: UUID | None = None
    variable_name: str | None = None
    schema_: StructuredOutputSchema | None = Field(None, alias="schema")
    instruction: str | None = None
    validations: list[Validation] | None = None
    """
    The past validations of this extraction prompt, if any
    """


class ConversionMethod(str, Enum):
    to_text = 'to_text'
    to_image = 'to_image'
    to_markdown = 'to_markdown'


class DataExtractionJobRequest(BaseModel):

    @field_validator('prompt', mode='after')  
    @classmethod
    def has_placeholders(cls, value: str) -> str:
            if "${schema}" not in value or "${content}" not in value:
                raise ValueError("${schema} and/or ${content} are missing from prompt template")
            else:
                return value
    
    prompt: str = Field(
        description="Prompt template with ${schema} and ${content} placeholders, replaced at runtime.",
        examples=[
            "extract data from the following text:\n---------------------------------------------\n${content}"
        ],
    )

    screening_schema: StructuredOutputSchema = Field(
        description="JSON schema specifying which data to extract from documents.",
    )
    models: List[str] = Field(
        description="List of LLM model identifiers to use. Each model independently extracts data.",
    )
    


class AicqJob(BaseModel):
    request: DataExtractionJobRequest
    title: Annotated[str, StringConstraints(ascii_only=True)]




class PromptElementType(BaseModel):
     type: str 


class StringPromptElementType(PromptElementType):
     type: Literal["string"] = "string"  


class IntegerPromptElementType(BaseModel):
    type: Literal["integer"] = "integer"


class NumberPromptElementType(BaseModel):
    type: Literal["number"] = "number"


class BooleanPromptElementType(BaseModel):
    type: Literal["boolean"] = "boolean"


class EnumPromptElementType(BaseModel):
    type: Literal["enum"] = "enum"
    options: List[str]


class MultiEnumPromptElementType(BaseModel):
    type: Literal["multi_enum"] = "multi_enum"
    options: List[str]

class EFSAPanel(StrEnum):
    AHAW = "AHAW",
    BIOHAZ = "BIOHAZ",
    CONTAM = "CONTAM",
    FEEDAP = "FEEDAP",
    FAF = "FAF",
    FCM = "FCM",
    FEZ = "FEZ",
    GMO = "GMO",
    NDA = "NDA",
    PLH = "PLH",
    PPR = "PPR",
    OTHER = "OTHER"

# class EFSATopic(StrEnum):
#     AHAW = "Animal Health and Welfare, Biological Hazards",
#     CONTAM = "Chemical contaminants in food and feed",
#     ADDITIVES = "Feed additives",
#     FCM = "Food contact materials",
#     FI = "Food ingredients",
#     GMO = "GMO",
#     NUTRITION = "Nutrition and novel foods",
#     PESTICIDES = "Pesticides",
#     PLANTHEALTH = "Plant health",





 


 


class PromptElement(BaseModel):
    relevant_panel: EFSAPanel
    #efsa_topic: EFSATopic
    name: str
    description: str
    tags: set[str]
    element_type: Annotated[
        Union[
            StringPromptElementType,
            IntegerPromptElementType,
            NumberPromptElementType,
            BooleanPromptElementType,
            EnumPromptElementType,
            MultiEnumPromptElementType,
        ],
        Field(discriminator="type"),
    ]




class ExtractionPromptUsage(BaseModel):
   user: str
   unit: str
   used_llms: List[str]
   date_of_usage: datetime.date
   snippet: PromptElement
   comment: str
   
class FailedFileInfo(BaseModel):
    files: list[str]
    error_msg: str
    model_id: str
    deployment_name: str 
    deployment_env: str 
    host: str
    model: str
   
class DataExtractionJobResult(BaseModel):
   data_extraction_results: list[DataExtractionResult]    
   data_extraction_irrs: list[IRRDataExtraction]    
   failed_files: list[FailedFileInfo]
   user_email: str
   collection_id: UUID | None
   
   
class ScreeningJobResult(BaseModel):
   screening_results: list[ScreeningResult] 
   screening_irrs: IRRScreening
   user_email: str
   
    
   