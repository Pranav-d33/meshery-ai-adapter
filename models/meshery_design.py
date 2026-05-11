from typing import Any, Dict, List, Optional

from pydantic import BaseModel, ConfigDict, Field


class ComponentRef(BaseModel):
    model_config = ConfigDict(extra="allow")

    kind: str
    version: str
    schema: Optional[str] = ""


class ModelRegistrant(BaseModel):
    model_config = ConfigDict(extra="allow")

    kind: str


class ModelVersion(BaseModel):
    model_config = ConfigDict(extra="allow")

    version: str


class ModelReference(BaseModel):
    model_config = ConfigDict(extra="allow")

    version: str
    name: str
    displayName: str
    id: str
    registrant: ModelRegistrant
    model: ModelVersion


class ComponentMetadata(BaseModel):
    model_config = ConfigDict(extra="allow")

    configurationUISchema: Optional[str] = ""
    genealogy: Optional[str] = ""
    instanceDetails: Optional[Dict[str, Any]] = None
    isAnnotation: Optional[bool] = None
    isNamespaced: Optional[bool] = None
    published: Optional[bool] = None


class ComponentDefinition(BaseModel):
    model_config = ConfigDict(extra="allow")

    id: str
    schemaVersion: str
    version: str
    displayName: str
    description: Optional[str] = ""
    format: Optional[str] = ""
    modelReference: ModelReference
    styles: Optional[Dict[str, Any]] = None
    capabilities: Optional[List[Any]] = None
    status: Optional[str] = None
    metadata: ComponentMetadata
    configuration: Optional[Dict[str, Any]] = None
    component: ComponentRef


class RelationshipDefinition(BaseModel):
    model_config = ConfigDict(extra="allow")

    id: str
    evaluationQuery: Optional[str] = ""
    kind: str
    metadata: Optional[Dict[str, Any]] = None
    model: Optional[ModelReference] = None
    schemaVersion: Optional[str] = None
    selectors: Optional[List[Dict[str, Any]]] = None
    subType: Optional[str] = None
    status: Optional[str] = None
    type: Optional[str] = None
    version: Optional[str] = None


class DesignFile(BaseModel):
    model_config = ConfigDict(extra="allow")

    id: str
    name: str
    schemaVersion: str
    version: str
    metadata: Optional[Dict[str, Any]] = None
    components: List[ComponentDefinition] = Field(default_factory=list)
    relationships: List[RelationshipDefinition] = Field(default_factory=list)


class DesignEnvelope(BaseModel):
    model_config = ConfigDict(extra="allow")

    designFile: DesignFile
