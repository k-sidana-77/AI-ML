from langchain_text_splitters import CharacterTextSplitter

with open("sample.txt") as f:
    text=f.read()

splitter=CharacterTextSplitter(
    chunk_size=5,
    chunk_overlap=0
)
chunks=splitter.split_text(text)

for i,chunk in enumerate(chunks):
    print(f"Chunk {i+1} (lenght={len(chunk)}): {chunk}")
