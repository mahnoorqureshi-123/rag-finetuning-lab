import pytest

from rag_app import chunk_text, load_documents, process_documents


def test_load_documents():
    documents = load_documents("docs")
    assert len(documents) == 1


def test_load_document_content():
    documents = load_documents("docs")
    assert "20 annual leave days" in documents[0]


def test_chunk_text():
    text = "Hello world. How are you?"
    chunks = chunk_text(text, chunk_size=50)
    assert len(chunks) == 1
    assert "Hello world." in chunks[0]


def test_empty_document():
    chunks = chunk_text("")
    assert chunks == []


def test_process_documents():
    documents = [
        "Employees need annual leave.",
        "Remote work requires approval."
    ]

    chunks = process_documents(documents)

    assert len(chunks) == 2








# Offline tests for document loading and text chunking.


def test_missing_directory():
    with pytest.raises(FileNotFoundError):
        load_documents("missing_folder")


def test_empty_directory(tmp_path):
    documents = load_documents(tmp_path)
    assert documents == []



