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
    assert len(chunks) == 99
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



def test_unsupported_file_type(tmp_path):
    unsupported_file = tmp_path / "document.pdf"
    unsupported_file.write_text("Sample PDF content")

    with pytest.raises(ValueError, match="Unsupported file types"):
        load_documents(tmp_path)


def test_supported_txt_file(tmp_path):
    text_file = tmp_path / "document.txt"
    text_file.write_text("Hello RAG project")

    documents = load_documents(tmp_path)

    assert len(documents) == 1
    assert documents[0] == "Hello RAG project"


def test_multiple_unsupported_files(tmp_path):
    (tmp_path / "document.pdf").write_text("PDF content")
    (tmp_path / "image.jpg").write_text("Image content")

    with pytest.raises(ValueError, match="Unsupported file types"):
        load_documents(tmp_path)






def test_uppercase_txt_file(tmp_path):
    text_file = tmp_path / "DOCUMENT.TXT"
    text_file.write_text("Uppercase TXT content")

    documents = load_documents(tmp_path)

    assert len(documents) == 1
    assert documents[0] == "Uppercase TXT content"



def test_path_is_file(tmp_path):
    file_path = tmp_path / "document.txt"
    file_path.write_text("This is a file.")

    with pytest.raises(NotADirectoryError):
        load_documents(file_path)


