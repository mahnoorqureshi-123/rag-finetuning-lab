from pathlib import Path


def load_documents(docs_path):
    path = Path(docs_path)

    if not path.exists():
        raise FileNotFoundError(
            f"Documents directory not found: {docs_path}"
        )

    if not path.is_dir():
        raise NotADirectoryError(
            f"Path is not a directory: {docs_path}"
        )

    documents = []

    unsupported_files = [
        file.name
        for file in path.iterdir()
        if file.is_file() and file.suffix.lower() != ".txt"
    ]

    if unsupported_files:
        raise ValueError(
            f"Unsupported file types: {', '.join(unsupported_files)}. "
            "Only .txt files are supported."
        )

    for file in path.iterdir():
        if file.is_file() and file.suffix.lower() == ".txt":
            text = file.read_text(encoding="utf-8")
            documents.append(text)

    return documents

def chunk_text(document, chunk_size=50):
    chunks = []
    sentences = document.replace("\n", " ").split(". ")
    current_chunk = ""

    for sentence in sentences:
        sentence = sentence.strip()

        if not sentence:
            continue

        if not sentence.endswith("."):
            sentence += "."

        if current_chunk:
            current_chunk += " " + sentence
        else:
            current_chunk = sentence

        if len(current_chunk) >= chunk_size:
            chunks.append(current_chunk)
            current_chunk = ""

    if current_chunk:
        chunks.append(current_chunk)

    return chunks


def process_documents(documents):
    all_chunks = []

    for document in documents:
        all_chunks.extend(chunk_text(document))

    return all_chunks


def main():
    try:
        documents = load_documents("docs")

        if not documents:
            print("No .txt documents found in the docs directory.")
            return

        print("Total documents loaded:", len(documents))

        chunks = process_documents(documents)

        print("\nTotal chunks created:", len(chunks))

        for i, chunk in enumerate(chunks, start=1):
            print(f"\nChunk {i}:")
            print(chunk)

    except FileNotFoundError as error:
        print("Error:", error)


if __name__ == "__main__":
    main()