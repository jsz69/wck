from pydantic import BaseModel, Field


class Citation(BaseModel):
    source_type: str
    source_snapshot_id: str
    field_names: list[str]


class ReportSection(BaseModel):
    title: str
    body: str
    citations: list[Citation] = Field(default_factory=list)


class ReportArtifact(BaseModel):
    artifact_id: str
    report_type: str
    sections: list[ReportSection]
    word_uri: str
    pdf_uri: str
