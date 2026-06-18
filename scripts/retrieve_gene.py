import requests
import pandas as pd

gene = "BRCA1"

url = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi"

params = {
    "db": "gene",
    "term": gene,
    "retmode": "json"
}

response = requests.get(url, params=params)

data = response.json()

gene_ids = data["esearchresult"]["idlist"]

df = pd.DataFrame({
    "gene": [gene],
    "gene_id": [gene_ids[0]]
})

df.to_csv("../results/gene_info.csv", index=False)

print("File saved successfully")
