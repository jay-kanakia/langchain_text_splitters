from langchain_text_splitters import CharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader

loader=PyPDFLoader('dl-curriculum.pdf')

docs=loader.load()

splitter=CharacterTextSplitter(
    chunk_size=200,
    chunk_overlap=0,
    separator=' '
)

result=splitter.split_documents(docs)
print(len(result))
print(result[0].page_content)
print('*'*100)
print(result[1].page_content)
print('*'*100)
print(result[2].page_content)
print('*'*100)
print(result[3].page_content)
print('*'*100)
print(result[4].page_content)
print('*'*100)
print(result[5].page_content)