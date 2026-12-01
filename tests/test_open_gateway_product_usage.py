import pytest
from tmforum import (
    BaseCRUDMixin,
    Context,
    ExportJob,
    JobStateType,
    OpenGatewayExportJob,
)

JOB_ID = "8e8ce309-835a-4f4d-8ca2-0b33467e8fac"


@pytest.fixture
def open_gateway_export_job_dict():
    return {
        "@type": "OpenGatewayExportJob",
        "id": JOB_ID,
        "href": (
            "https://mycsp.com/tmf-api/openGatewayProductUsage/v5/exportJob/"
            f"{JOB_ID}"
        ),
        "path": "/productUsage",
        "query": (
            "status=rated,notRated"
            "&completionDate.gte=2025-02-07T00:00:00.000Z"
            "&completionDate.lt=2025-02-08T00:00:00.000Z"
        ),
        "creationDate": "2025-02-08T00:01:00Z",
        "completionDate": "2025-02-08T00:02:35Z",
        "contentType": "application/gzip",
        "url": (
            "sftp://mycsp.com/openGateway/openGatewayProductUsage/"
            "CINOP001CP00120250207T000000.000Z-20250208T000000.000Z.zip"
        ),
        "signature": "eyJhbGciOiJSUzI1NiJ9..B_YtCrSnlsEiqRAcwO1-S0YHp486I8I4te9D",
        "status": "Succeeded",
    }


def test_open_gateway_export_job_from_dict(open_gateway_export_job_dict):
    job = OpenGatewayExportJob.from_dict(open_gateway_export_job_dict)

    assert isinstance(job, OpenGatewayExportJob)
    assert isinstance(job, ExportJob)
    assert isinstance(job, BaseCRUDMixin)
    assert job.id == JOB_ID
    assert job.path == "/productUsage"
    assert job.contentType == "application/gzip"
    assert job.creationDate == "2025-02-08T00:01:00Z"
    assert job.completionDate == "2025-02-08T00:02:35Z"
    assert job.url.startswith("sftp://")
    assert job.signature.startswith("eyJhbGciOiJSUzI1NiJ9")
    assert job.status is JobStateType.SUCCEEDED
    assert job.errorLog is None


def test_export_job_from_dict_resolves_open_gateway_subclass(
    open_gateway_export_job_dict,
):
    job = ExportJob.from_dict(open_gateway_export_job_dict)

    assert type(job) is OpenGatewayExportJob
    assert job.signature == open_gateway_export_job_dict["signature"]


def test_open_gateway_export_job_resource_path():
    context = Context(api_base_url="https://mycsp.com/tmf-api")

    assert (
        OpenGatewayExportJob.get_resource_path(context)
        == "https://mycsp.com/tmf-api/openGatewayProductUsage/v5/exportJob"
    )
    assert (
        ExportJob.get_resource_path(context)
        == "https://mycsp.com/tmf-api/resourceCatalog/v5/exportJob"
    )


def test_open_gateway_export_job_round_trip(open_gateway_export_job_dict):
    job = OpenGatewayExportJob.from_dict(open_gateway_export_job_dict)
    out = job.to_dict()

    for key, value in open_gateway_export_job_dict.items():
        assert out[key] == value, key
    assert "errorLog" not in out
