import re
from config import CHUNK_SIZE, CHUNK_OVERLAP


def split_into_sentences(text):
    """
    Split transcript into complete sentences.
    """

    text = re.sub(r"\s+", " ", text).strip()

    if not text:
        return []

    # Split after ., !, or ?
    sentences = re.split(r"(?<=[.!?])\s+", text)

    return [sentence.strip() for sentence in sentences if sentence.strip()]


def chunk_text(text):
    """
    Create sentence-aware chunks.

    - Never intentionally split a sentence.
    - Keep chunks around CHUNK_SIZE characters.
    - Preserve some complete sentences as overlap.
    """

    sentences = split_into_sentences(text)

    if not sentences:
        return []

    chunks = []
    current_sentences = []
    current_length = 0

    for sentence in sentences:

        sentence_length = len(sentence)

        # Add sentence if it fits in the current chunk.
        if (
            current_sentences
            and current_length + 1 + sentence_length > CHUNK_SIZE
        ):
            chunks.append(" ".join(current_sentences))

            # Keep complete sentences for overlap.
            overlap_sentences = []
            overlap_length = 0

            for previous_sentence in reversed(current_sentences):

                if overlap_length + len(previous_sentence) > CHUNK_OVERLAP:
                    break

                overlap_sentences.insert(0, previous_sentence)
                overlap_length += len(previous_sentence) + 1

            current_sentences = overlap_sentences
            current_length = sum(
                len(sentence) for sentence in current_sentences
            )

        current_sentences.append(sentence)
        current_length += sentence_length + 1

    # Store the final chunk.
    if current_sentences:
        chunks.append(" ".join(current_sentences))

    return chunks


if __name__ == "__main__":

    text = """
Python is a programming language. It is widely used for many different applications.
APIs allow different software applications to communicate with each other.
An API is a set of rules that allows software applications to communicate.
APIs are commonly used over the internet.
They allow applications to request and exchange information.
APIs are also used in artificial intelligence applications.
They can allow an AI system to interact with external services.
This makes applications more useful and flexible.
APIs are important in modern software development.
They connect different systems and services together.
"""

    chunks = chunk_text(text)

    for i, chunk in enumerate(chunks, start=1):
        print(f"\nChunk {i}:")
        print(chunk)
        print("-" * 60)