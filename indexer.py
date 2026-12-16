import os

def load_documents(folder_path):
    documents = []

    for filename in os.listdir(folder_path):
        if filename.endswith(".txt"):
            file_path = os.path.join(folder_path, filename)

            with open(file_path, "r", encoding="utf-8") as file:
                content = file.read()

            documents.append({
                "filename": filename,
                "content": content
            })

    return documents
def create_inverted_index(documents):

    index = {}

    for i in documents:

        words = i["content"].lower().split()

        for j in words:

            if j not in index:
                index[j] = []

            index[j].append(i["filename"])
      
    return index
