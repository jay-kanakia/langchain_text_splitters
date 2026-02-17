from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader

text = """
Space exploration has led to incredible scientific discoveries. From landing on the Moon to exploring Mars, humanity continues to push the boundaries of what’s possible beyond our planet.

These missions have not only expanded our knowledge of the universe but have also contributed to advancements in technology here on Earth. Satellite communications, GPS, and even certain medical imaging techniques trace their roots back to innovations driven by space programs.
"""

splitter=RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=0
)

result=splitter.split_text(text)

# print(len(result))
# print(result[0])
# print('*'*100)
# print(result[1])
# print('*'*100)
# print(result[2])
# print('*'*100)
# print(result[3])
# print('*'*100)
# print(result[4])
# print('*'*100)
# print(result[5])

###############################################################################
                             # Using doc loader
###############################################################################

loader=PyPDFLoader('dl-curriculum.pdf')
docs=loader.load()

split=RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=5
)

result=split.split_documents(docs)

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
print('*'*100)