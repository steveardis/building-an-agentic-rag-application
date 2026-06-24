import os
import pytest
from dotenv import load_dotenv
from qdrant_client import QdrantClient
from qdrant_client.models import CollectionsResponse

load_dotenv()


@pytest.fixture(scope="module")
def qdrant_client():
    url = os.environ["QDRANT_URL"]
    api_key = os.environ["QDRANT_API_KEY"]
    return QdrantClient(url=url, api_key=api_key)


def test_get_collections_succeeds(qdrant_client):
    result = qdrant_client.get_collections()
    assert isinstance(result, CollectionsResponse)
